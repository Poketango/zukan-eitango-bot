"""イントネーションの聞き比べ（2026-12-04）。同じ台本の行を条件ごとに合成し、条件ごとに1本の mp3 にする。
条件
  A 今まで（抑揚1.0、話速は2人とも1.3）
  B 抑揚1.15（実践者の多くが1.1前後に上げている）
  C B＋アクセント連結（郡史郎のアクセント連結モデル：前の句に意味を限定された句は山を低くする。
      「〜の」「〜な」「〜い」で終わる修飾の句のすぐ後の句、間のない句の続きは少しずつ下げ、読点・句点でもとに戻す）
  D C＋めたんの話速1.2（ゆうぷろ：めたん1.15〜1.25、ずんだもん1.2〜1.35）
"""
import io, json, os, sys, subprocess, urllib.parse, urllib.request, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
import yomi
VV = os.environ.get("VOICEVOX_URL", "http://127.0.0.1:50021"); SR = 24000
cfg = json.load(open(os.path.join(HERE, "run.json"), encoding="utf-8"))
L = json.load(open(os.path.join(ROOT, "saikutsu", "long", "%03d" % cfg["num"], "script.json"), encoding="utf-8"))["lines"]
SPK = {"m": 2, "z": 3}


def req(path, data=None):
    h = {"Content-Type": "application/json"} if data else {}
    return urllib.request.urlopen(urllib.request.Request(VV + path, data=data, headers=h, method="POST"), timeout=90).read()


MOD_END = ("ノ", "ナ", "イ")          # 連体の修飾で終わる句（〜の、〜な、〜い）


def connect(q, drop_mod=0.10, step=0.03):
    """アクセント連結：句頭で下げ幅を決め、句の有声の拍の音高を下げる。読点・句点（pause_mora）で戻す"""
    k = 0
    prev = None
    for p in q["accent_phrases"]:
        d = 0.0
        if prev is not None:
            last = prev["moras"][-1]["text"] if prev["moras"] else ""
            k += 1
            d = step * min(k, 4)
            if last in MOD_END: d += drop_mod
        for m in p["moras"]:
            if m["pitch"] > 0: m["pitch"] = max(0.0, m["pitch"] - d)
        prev = p
        if p.get("pause_mora"): k = 0; prev = None


def synth(ln, cond):
    text = yomi.clean(ln.get("say") or ln["t"]); spk = SPK[ln.get("w", "m")]
    yomi.prepare(VV, text)
    q = json.loads(req("/audio_query?" + urllib.parse.urlencode({"text": text, "speaker": spk})))
    kana = ln.get("kana") or yomi.autofix(q.get("kana", ""), text)
    if kana and kana != q.get("kana"):
        try: q["accent_phrases"] = json.loads(req("/accent_phrases?" + urllib.parse.urlencode({"text": kana, "speaker": spk, "is_kana": "true"})))
        except Exception: pass
    speed = 1.2 if (cond == "D" and ln.get("w", "m") == "m") else 1.3
    q.update(speedScale=speed, outputSamplingRate=SR, volumeScale=1.25, prePhonemeLength=0.05, postPhonemeLength=0.12)
    if cond in "BCD": q["intonationScale"] = 1.15
    if cond in "CD": connect(q)
    yomi.set_pauses(q, text, speed)
    with wave.open(io.BytesIO(req(f"/synthesis?speaker={spk}", json.dumps(q).encode()))) as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)


os.makedirs("out", exist_ok=True)
gap = np.zeros(int(SR * 0.35), dtype=np.int16)
for cond in cfg["conds"]:
    parts = []
    for i in cfg["lines"]:
        parts += [synth(L[i], cond), gap]
    a = np.concatenate(parts)
    with wave.open(f"out/{cond}.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"out/{cond}.wav", "-b:a", "128k", f"out/条件{cond}.mp3"], check=True)
    os.remove(f"out/{cond}.wav")
open("out/lines.txt", "w", encoding="utf-8").write("\n".join(f"{i}\t{L[i].get('w')}\t{L[i]['t']}".replace("\n", "") for i in cfg["lines"]))
print("done")
