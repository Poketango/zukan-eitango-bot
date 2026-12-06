// コモンズの素材をまとめて zip にする（Chrome のコモンズのタブで、javascript_tool に貼って使う）
// 2026-12-06 作成。53枚を await で待つと javascript_tool が45秒で打ち切られたので、
// 投げっぱなしで始めてすぐ返し、進み具合は window._zip を何度か読んで確かめる形にした。
//
// 使い方
//  1) Chrome で tabs_create_mcp → https://commons.wikimedia.org/wiki/Main_Page を開く
//  2) 下の TITLES と ZIPNAME を書き換えて、このファイルを丸ごと javascript_tool に貼る（すぐ 'started' が返る）
//  3) JSON.stringify(window._zip) を数秒〜10秒おきに読む。state が 'ready' になったら、
//     window._zipSave() を1回だけ呼ぶ（ダウンロードフォルダに ZIPNAME で入る）
//  4) device_stage_files で取り込み、終わったタブは閉じる。zip は保存し終えたら消す。
//  state: start → fetch（done/total が増える）→ build → ready（size が出る）／ error:…
//  err に名前が入ったものは取れなかった画像。1件ずつ追いかけるか、素材と出典.txt に URL を書く。
//  ファイル名はコモンズの題名（File: を外したもの）なので、thumburl の「?utm_source=…」は付かない。

const TITLES = [
  // "File:Shenzhen Stock Exchange 2014.jpg",
];
const ZIPNAME = 'saikutsuNNN_commons.zip';
const WIDTH = 1920; // これより大きい画像は縮めて取る（svg は png になる）

window._zip = {state: 'start', done: 0, total: 0, bytes: 0, err: []};
(async () => {
  try {
    const urls = [];
    for (let i = 0; i < TITLES.length; i += 20) {
      const q = TITLES.slice(i, i + 20).map(encodeURIComponent).join('|');
      const j = await (await fetch('/w/api.php?action=query&format=json&prop=imageinfo&iiprop=url&iiurlwidth=' + WIDTH + '&titles=' + q)).json();
      for (const p of Object.values(j.query.pages)) {
        const ii = p.imageinfo && p.imageinfo[0];
        if (!ii) { window._zip.err.push(p.title); continue; }
        const u = ii.thumburl || ii.url;
        let n = p.title.replace(/^File:/, '');
        if (/\.svg$/i.test(n) && ii.thumburl) n += '.png';
        urls.push([n, u]);
      }
    }
    window._zip.total = urls.length; window._zip.state = 'fetch';
    const files = [];
    for (let i = 0; i < urls.length; i += 4) { // 4本ずつ並べて取る
      await Promise.all(urls.slice(i, i + 4).map(async ([n, u]) => {
        try {
          const r = await fetch(u);
          if (!r.ok) throw new Error(r.status);
          const b = new Uint8Array(await r.arrayBuffer());
          files.push([n, b]); window._zip.bytes += b.length;
        } catch (e) { window._zip.err.push(n); }
        window._zip.done++;
      }));
    }
    window._zip.state = 'build';
    const T = new Uint32Array(256);
    for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; T[n] = c >>> 0; }
    const crc = b => { let c = 0xFFFFFFFF; for (let i = 0; i < b.length; i++) c = T[(c ^ b[i]) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; };
    const enc = new TextEncoder(); const parts = [], cen = []; let off = 0;
    for (const [n, b] of files) { // 無圧縮、名前は UTF-8（フラグ 0x800）
      const nm = enc.encode(n), c = crc(b);
      const h = new DataView(new ArrayBuffer(30));
      h.setUint32(0, 0x04034b50, true); h.setUint16(4, 20, true); h.setUint16(6, 0x800, true);
      h.setUint32(14, c, true); h.setUint32(18, b.length, true); h.setUint32(22, b.length, true); h.setUint16(26, nm.length, true);
      parts.push(h.buffer, nm, b);
      const d = new DataView(new ArrayBuffer(46));
      d.setUint32(0, 0x02014b50, true); d.setUint16(4, 20, true); d.setUint16(6, 20, true); d.setUint16(8, 0x800, true);
      d.setUint32(16, c, true); d.setUint32(20, b.length, true); d.setUint32(24, b.length, true); d.setUint16(28, nm.length, true); d.setUint32(42, off, true);
      cen.push(d.buffer, nm); off += 30 + nm.length + b.length;
    }
    const cs = cen.reduce((s, x) => s + (x.byteLength || x.length), 0);
    const e = new DataView(new ArrayBuffer(22));
    e.setUint32(0, 0x06054b50, true); e.setUint16(8, files.length, true); e.setUint16(10, files.length, true);
    e.setUint32(12, cs, true); e.setUint32(16, off, true);
    window._zipBlob = new Blob([...parts, ...cen, e.buffer], {type: 'application/zip'});
    window._zip.size = window._zipBlob.size; window._zip.state = 'ready';
  } catch (e) { window._zip.state = 'error:' + e; }
})();
window._zipSave = () => {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(window._zipBlob); a.download = ZIPNAME;
  document.body.appendChild(a); a.click(); a.remove();
  return 'saved ' + ZIPNAME + ' ' + window._zipBlob.size;
};
'started';
