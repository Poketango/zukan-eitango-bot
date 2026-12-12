import json, os
# 第033回 台本（2026-12-13 定期作業で、第022回の作業で書いた下書きを仕上げた）
# 第022回 下書き（マダツボミのとうのモデルとされる五重塔は、なぜ地震で倒れないのか？）
# 2026-12-03 定期作業で作成。ネタ帳「マダツボミの塔のモデルは世界最古級の木造建築」。
# 裏取り（2つ以上の情報源で照合したものだけを使う）：
#   ゲームの台詞：pret/pokecrystal の maps/SproutTower1F.asm（英語版の文：A BELLSPROUT over 100 feet tall… / See the pillar shaking? /
#     The flexible pillar protects the TOWER, even from earthquakes.）、Bulbapedia「Sprout Tower」、Dr. Lava。日本語版の台詞は原文を確かめられなかったので、
#     動画では「英語版の台詞」として紹介する。30メートル＝100フィート（ニコニコ大百科の日本語の説明「全長30m」とも一致）。
#   塔は3階建て：Bulbapedia、アニヲタWiki。モデルは奈良の興福寺・法隆寺などの五重塔という説：Bulbapedia、ポケモンWiki、ピクシブ百科事典（どれも推測。公式の発表はない）
#   発売前（1997年）の雑誌の画面のキキョウシティ：Bulbagarden Archives「1997 GS Violet City」（Early screenshot from pre-release coverage）
#   アニメ「だいピンチ！マダツボミのとう！」2000年1月13日：Bulbapedia EP130、アニメの画像
#   マダツボミの図鑑（ルビー・サファイア）：pokemondb、pokedex.wiki
#   五重塔は地震で倒れた記録がほとんどない：建築研究所 年報 平成18年度（「建築構造界における謎」）、千葉ほか 2007 日本建築学会構造系論文集、GBRC 2017、政府広報 2011
#   東寺の五重塔 約55メートル、木造で日本一高い：国交省の多言語解説、ウィキペディア
#   四天王寺の五重塔は1934年の室戸台風で倒れた：日本遺産ポータル、ウィキペディア、コモンズの写真（1934年）
#   心柱は屋根の重さを支えていない：斑鳩町観光協会の資料（鳥住のコラム）、志村史夫（現代ビジネス）
#   法隆寺の心柱 594年に切られた木（年輪351層、光谷拓実 2001 奈文研紀要）、日本遺産ポータル
#   昭和の解体修理 1941〜1952年、心柱の根元は腐って空洞、今は砂を詰めてある：光谷、日本遺産ポータル
#   1926年に心礎から舎利の容器：ウィキペディア「法隆寺」、志村
#   説がいくつもあり決めがたい：岡山県立図書館のレファレンス回答（国会図書館レファレンス協同データベース）、上田篤 編『五重塔はなぜ倒れないか』（新潮選書 1996）
#   2004年12月の5分の1の模型の実験（防災科学技術研究所、宮大工の宮崎正弘さん、高さ約6m、2888ガルでも倒れない）：千葉ほか 2007、木の建築フォーラム
#   日光東照宮の五重塔（1818年の再建）、心柱は鎖で吊られ約10センチ浮く、理由は木の縮み（雨漏り）への対策：日経（wood.jp）、東照宮ブログ（4travel）、志村
#   スカイツリーの心柱：直径8m、高さ375m、鉄筋コンクリート、125mまで固定、その上はオイルダンパー（96基）、地震の揺れを最大約50%減：公式PDF、日建設計 小西厚夫氏の資料、政府広報、東京都
#   名前の由来：「最新の制振システムを検討したら、結果的に五重塔によく似た構造になったので心柱と名付けた」（政府広報 2011年12月）。真似したとは言わない。
#   2011年3月11日：ゲイン塔を625m付近で引き上げ中、けが人なし、構造の被害なし（大林組、ITmedia）。3月18日に634m（ITmedia、コモンズの写真の説明）。開業2012年5月22日
# 使っていないもの：日光の心柱の公開がスカイツリー開業と同じ日だった話（1つの出典だけ）、閂作用の数値（原典を確かめられなかった）、
#   武藤清が寛永寺の五重塔に着想を得た話（1つの出典だけ）、ゲームの日本語の台詞の原文。
L = []
def S(w, face, t, img=None, **kw):
    d = {"w": w, "face": face, "t": t}
    if img: d["img"] = img
    d.update(kw); L.append(d)
def T(sub, t, sec=None, **kw):
    L.append({"type": "title", "sub": sub, "t": t, **({"sec": sec} if sec else {}), **kw})

# ゲームの画像（Bulbagarden Archives から取り込み、ドット絵は拡大してこのフォルダに置いた）
IN_HGSS = "st_in_hgss.png"       # マダツボミのとうの中（HGSS、真ん中に柱）
ST_GS = "st_gs.png"              # 塔の外観（金銀）
ST_HGSS = "st_hgss.png"          # 塔の外観（HGSS）
F1 = "st_1f.png"                 # 1階の地図（HGSS）
F2 = "st_2f.png"
F3 = "st_3f.png"
F1_GS = "st_1f_gs.png"
VIOLET = "violet_hgss.jpg"       # キキョウシティ（HGSS）
VIOLET_GS = "violet_gs.png"
JOHTO = "johto_violet.png"       # ジョウトの地図（キキョウに印）
BETA1 = "beta_violet1.png"       # 1997年の発売前の画面
BETA2 = "beta_violet2.png"
LI = "li.png"                    # 長老
ANIME = "st_anime.jpg"
ANIME_P = "st_anime_pillar.jpg"
BOX_G, BOX_S, BOX_HG, BOX_SS = "box_gold.jpg", "box_silver.jpg", "box_hg.jpg", "box_ss.jpg"
SKY_DOC = "doc_skytree.png"      # 東京スカイツリーの公式資料の断面図（心柱が赤）
DAMPER = "doc_skytree_damper.png"
# コモンズ（2026-12-03 に内蔵ブラウザで実在と中身を確かめた）
HORYU = "commons:Horyu-ji10s3200.jpg"
HORYU_P = "commons:Five-storied Pagoda - Hōryū-ji - Ikaruga, Nara, Japan - DSC07559.jpg"
HORYU_GATE = "commons:Horyu-ji46n3990.jpg"
HORYU_UP = "commons:Five-storied Pagoda - Kofukuji - Nara, Japan - DSC07535.jpg^" + HORYU_P
KOFUKU = "commons:Kofukuji five story pagoda.jpg"
TOJI = "commons:Toji - Five-storied Pagoda.JPG"
DAIGO = "commons:Five-storied Pagoda, Daigoji 20161116.jpg"
NIKKO = "commons:Five-story pagoda at Toshogu shrine, Nikko, Japan.jpg"
NIKKO2 = "commons:Gojonutu (Five Story Pagoda), Nikko Tosho-gu.jpg"
SHIN = "commons:Shinbashira.png"
SORIN = "commons:Japanese Pagoda Sōrin Finial drawing.png"
SHITENNO = "commons:Shitennoji after Muroto typhoon.JPG"
SHITENNO2 = "commons:1934 Typhoon Muroto damage at Shitenno-ji.jpg"
RINGS = "commons:Growth Rings tree rings 01.jpg"
KOBE = "commons:Hanshin-Awaji earthquake 1995 Chuo-ku Kobe city Hyogo prefecture 350.jpg"
SKY = "commons:Tokyo Skytree 2014 Ⅲ.jpg"
SKY_UP = "commons:Worm's-eye view of Tokyo Skytree with vertical symmetry impression, a sunny day, in Japan.jpg"
SKY_TOKYO = "commons:Tokyo Sky Tree and Shinjuku skyscrapers 2011 March.jpg"
SKY_2010 = "commons:Tokyo Skytree under construction - Jan 16, 2010.jpg"
SKY_634 = "commons:Tokyo Sky Tree under construction 20110319-2.jpg"
H19 = "commons:Hōryū-ji Gōjūnotō, June 7th, 2019.jpg"
H4 = "commons:Five-storied Pagoda - Hōryū-ji - Ikaruga, Nara, Japan - DSC07573.jpg"
HORYU_KONDO = "commons:Horyu-ji National Treasure World heritage 国宝・世界遺産法隆寺87.JPG"
TOJI_ROOF = "commons:Five roofs of Toji-ji, Kyoto.jpg"
TOJI_SAKURA = "commons:Toji Five-storied Pagoda 東寺五重塔 02 - Apr 14, 2012.jpg"
TOJI_GARDEN = "commons:Toji Pagoda (217868309).jpeg"
N_RED = "commons:Pagoda @ Toshogu Shrine @ Nikko (13969171386).jpg"
N_OLD = "commons:Pagode in het Toshogu heiligdom, Nikko, Japan, RP-F-2000-9-44.jpg"
N_ROOF = "commons:Pagoda @ Toshogu Shrine @ Nikko (13989096221).jpg"
SHITENNO_NOW = "commons:Shitennoji pagoda 2021-05-26.jpg"
DAIGO2 = "commons:Daigoji Kyoto02bs4200.jpg"
DAIGO_SAKURA = "commons:Cherry blossoms and Five-storied Pagoda, Daigo-ji temple, Kyoto - Mar 27, 2009.jpg"
KOFUKU2 = "commons:Five-storied Pagoda - Kofukuji - Nara, Japan - DSC07523.jpg"
KOFUKU_OLD = "commons:Kōfuku-ji five-storied pagoda, looking across the Ara-ike (pond) from Nara Hotel (1915-06 by Elstner Hilton).jpg"
SKY_BASE = "commons:Tokyo Skytree from base.jpg"
SKY_SPRING = "commons:Tokyo Skytree in spring.jpg"
CAVITY = "commons:法隆寺五重塔空洞実測断面図.jpg"
PILLAR_REP = "commons:尼寺北廃寺跡 塔心柱 (復元).JPG"
PILLAR_BASE = "commons:山王廃寺跡 塔心柱根巻石 (複製).JPG"
NARA = "commons:Ikaruga in Nara Prefecture Ja.svg^commons:Map of Japan with highlight on 29 Nara prefecture.svg"
TWO = "row:" + IN_HGSS + "|マダツボミのとうの柱>" + SHIN + "|五重塔の心柱"
THREE = "row:" + SHIN + "|五重塔の心柱>" + SKY_DOC + "|スカイツリーの心柱"
EN_LINE = "row:" + LI + "|英語版の台詞;" + IN_HGSS + "|しなやかな柱"

# ---- コールドオープン ----
S("m", "normal", "金銀の、マダツボミのとう。\n真ん中の柱が、ゆらゆら揺れているでしょ。", IN_HGSS,
  sec="ポケモン雑学採掘場", label="マダツボミのとう（HGSS）", mark=[0.5, 0.45, 0.12])
S("m", "normal", "英語版では、お坊さんが、こう言うの。\nしなやかな柱が、地震からも塔を守る。", IN_HGSS, label="英語版のお坊さんの台詞",
  big="しなやかな柱が 地震から塔を守る", bf="deco")
S("z", "happy", "ゲームの中だけの、\nかっこいい設定なのだ。", ST_HGSS, label="マダツボミのとう")
S("m", "normal", "モデルとされる五重塔は、\n地震で倒れた記録が、ほとんどないの。", HORYU_P, label="法隆寺の五重塔",
  big="地震で倒れた記録が ほとんどない", bf="mincho", ans=True)
S("z", "shock", "木でできた塔なのに！？\nどうして倒れないのだ！？", HORYU_P, label="木の塔がなぜ？")
L.append({"type": "op", "w": "m", "t": "ポケモンの深い雑学を掘り出す、\nポケモン雑学採掘場。",
          "say": "ポケモンの深い雑学を掘り出す、ポケモン雑学さいくつじょう。"})

# ---- 導入 ----
S("m", "normal", "この採掘場も、\n柱がしっかりしていないと、困るわね。", "row:" + BOX_HG + "|ハートゴールド;" + BOX_SS + "|ソウルシルバー",
  sec="導入　マダツボミのとう", label="金銀のリメイク（2009年）")
S("z", "happy", "ハートゴールドは、\nボクも遊んだのだ。", "row:" + BOX_G + "|金（1999年）;" + BOX_HG + "|ハートゴールド（2009年）", label="金とハートゴールド")
S("z", "normal", "マダツボミのとうは、最初のジムがある\nキキョウシティの塔なのだ。", VIOLET, label="キキョウシティ")
S("m", "normal", "キキョウシティの真ん中にある、\n3階建ての木の塔ね。", JOHTO, label="ジョウト地方のキキョウシティ", mark=[0.53, 0.5, 0.08])
S("m", "normal", "1階のまんなかに、\n大きな柱が通っているの。", F1, label="1階の地図（ハートゴールド）", mark=[0.5, 0.4, 0.1])
S("m", "normal", "おばあさんが、この柱には\n言い伝えがあると教えてくれるわ。", F1, label="1階のおばあさん")
S("m", "normal", "30メートルを超えるマダツボミが、\nこの柱になったと言われているの。", "row:art:69|マダツボミ;" + IN_HGSS + "|30メートルの柱",
  label="30メートルのマダツボミの柱", ans=True)
S("z", "surprise", "マダツボミ、でかすぎなのだ！\n図鑑だと、70センチなのだ。", "art:69", label="マダツボミ（高さ0.7メートル）")
S("m", "normal", "別の人は、柱が揺れているのは、\n上の階で修行しているからだ、と言うわ。", F2, label="2階　修行するお坊さんたち")
S("m", "normal", "冒頭の、柱が地震からも塔を守る、という台詞も、\nこの塔のお坊さんが言うのよ。", EN_LINE, label="しなやかな柱が地震から塔を守る")
S("m", "normal", "いちばん上の3階には、長老がいて、\n勝つと、技のフラッシュがもらえるのよ。", F3, label="3階　長老とのバトル")
S("z", "happy", "暗いトンネルで使う、\nあのフラッシュなのだ。", LI, label="長老")
S("z", "think", "その塔には、\nモデルがあるのだ？", ST_GS, label="モデルは？")
S("m", "normal", "公式の発表は、ないの。\nでも、ジョウト地方は関西がもとになっているわ。", JOHTO, label="ジョウト＝関西")
S("m", "normal", "そこで、奈良の法隆寺や興福寺の、\n五重塔ではないか、と言われているの。", "row:" + HORYU_P + "|法隆寺;" + KOFUKU + "|興福寺",
  label="モデルとされる奈良の五重塔")
S("z", "think", "でも、マダツボミのとうは、\n3階建てなのだ。", ST_HGSS, label="ゲームの塔は3階建て")
S("m", "normal", "そうね。でも、発売前の1997年に、\n雑誌に載ったキキョウシティの画面を見て。", BETA2, label="1997年　発売前の画面")
S("z", "surprise", "屋根が、いくつも\n重なっているのだ！", BETA2, label="屋根が何層も重なる塔", mark=[0.72, 0.45, 0.25])
S("m", "normal", "アニメでも、2000年に、\nこの塔の揺れる柱が描かれたわ。", ANIME, label="アニメ（2000年1月）")
S("m", "normal", "柱が、マダツボミのように\nゆらゆら揺れる、と紹介されたの。", ANIME_P, label="アニメの塔の柱（2000年）")
S("m", "normal", "今日は、この揺れる柱のもとになった、\n五重塔の心柱を掘っていくわ。", TWO, label="ゲームの柱と五重塔の心柱")
T("本日の採掘", "揺れる柱は、塔を地震から守るのか？", font="mincho")

# ---- 第一層 ----
T("第一層", "倒れない塔", "第一層　地震で倒れない木の塔", font="deco",
  x={"head": "日本の五重塔は\n地震で倒れた記録が\nほとんどない",
     "img": [TOJI], "bubble": "木の塔なのにすごいのだ", "who": "z",
     "post": "日本の木造の五重塔は、地震で倒れたという記録がほとんどありません。研究所の報告にも「建築構造界における謎」と書かれています。台風で倒れた塔はあるのに、地震では倒れない。ポケモン金銀のマダツボミのとうのモデルとも言われる塔です。理由、わかりますか？"})
S("m", "normal", "五重塔は、お寺の塔よ。\n屋根が5つ重なっているの。", H19, label="法隆寺（奈良県斑鳩町）")
S("m", "normal", "法隆寺は、奈良県の斑鳩町にあるお寺よ。\n飛鳥時代に始まったと言われているわ。", NARA, label="奈良県斑鳩町（黄色）の法隆寺", mark=[0.30, 0.18, 0.07])
S("m", "normal", "1993年には、日本で初めての\n世界遺産の1つに選ばれたの。", HORYU, label="1993年　世界遺産に")
S("m", "normal", "その五重塔は、今ある木の塔で、\n世界でもとても古いものよ。", H4, label="法隆寺の五重塔")
S("z", "think", "マダツボミのとうの、\n本物みたいな塔なのだ。", "row:" + ST_HGSS + "|マダツボミのとう;" + HORYU_P + "|法隆寺の五重塔", label="ゲームの塔と本物の塔")
S("m", "normal", "京都の東寺の五重塔は、高さ約55メートル。\n木の塔では、日本でいちばん高いの。", TOJI, label="東寺の五重塔（約55メートル）")
S("z", "surprise", "55メートル！？\nビルの十何階ぶんなのだ。", TOJI_ROOF, label="ビル十数階ぶんの高さ")
S("m", "normal", "日本は、地震の多い国でしょ。\nそれなのに、五重塔は、地震で倒れた記録が、\nほとんどないの。", DAIGO, label="醍醐寺の五重塔（京都）")
S("m", "normal", "国の研究所の報告にも、\n建築構造界における謎、と書かれているわ。", DAIGO, label="建築研究所の報告",
  big="建築構造界における謎", bf="mincho", ans=True)
S("z", "think", "地震のほかでは、\n倒れたことがあるのだ？", KOFUKU, label="地震のほかでは？")
S("m", "normal", "あるわ。大阪の四天王寺の五重塔は、\n1934年の室戸台風で、倒れたの。", SHITENNO, label="1934年　室戸台風の四天王寺")
S("m", "normal", "火事や、雷で燃えてしまった塔も、\nたくさんあるわ。", SHITENNO2, label="倒れた四天王寺（1934年）")
S("m", "normal", "京都の東寺の五重塔も、雷などで、\n4回も燃えているの。", TOJI_SAKURA, label="東寺の五重塔は4回焼けた")
S("m", "normal", "今の塔は、1644年に徳川家光の寄進で\n建て直された、5代目よ。", TOJI_GARDEN, label="1644年に建った5代目の塔")
S("z", "think", "燃えるほうが、\nずっとこわいのだ。", TOJI_SAKURA, label="こわいのは火事と雷")
S("z", "surprise", "台風では倒れるのに、\n地震では倒れないのだ！？", SHITENNO_NOW, label="建て直された今の四天王寺の塔")
S("m", "normal", "だから、建物の研究者たちは、\nずっとその理由を調べてきたの。", HORYU_GATE, label="法隆寺の中門と五重塔")
S("m", "normal", "その鍵だと言われているのが、\n塔の真ん中を通る、1本の柱よ。", SHIN, label="五重塔の真ん中の柱", mark=[0.5, 0.45, 0.08])

# ---- 第二層 ----
T("第二層", "支えていない柱", "第二層　心柱は、重さを支えていない", font="maru",
  x={"head": "法隆寺の五重塔の心柱は\n594年に切られた木\n根元は腐って空洞だった",
     "img": [HORYU_P], "bubble": "根元がないのに立ってるのだ", "who": "z",
     "post": "法隆寺の五重塔の真ん中を通る心柱は、年輪を数えると594年に切られた木でした。地中の根元は腐って、空洞になっていました。それでも塔は立っていた。心柱は、屋根の重さを支えていないからです。では、何のための柱でしょう？"})
S("m", "normal", "五重塔の真ん中を、下から上まで\nまっすぐ通る柱を、心柱と言うの。", SHIN, label="心柱（しんばしら）", mark=[0.5, 0.5, 0.08])
S("m", "normal", "いちばん上の、金属の飾りの相輪まで、\n心柱が通っているのよ。", SORIN, label="塔のてっぺんの相輪")
S("z", "happy", "マダツボミのとうの柱と、\nおんなじなのだ。", TWO, label="ゲームの柱と心柱")
S("m", "normal", "でもね、心柱は、屋根の重さを、\nほとんど支えていないの。", SHIN, label="心柱は重さを支えていない", ans=True)
S("z", "surprise", "えっ！？\n柱なのに、支えていないのだ！？", SHIN, label="柱なのに？")
S("m", "normal", "屋根の重さは、心柱のまわりの柱が\n受け止めているの。", HORYU_UP, label="屋根はまわりの柱が支える")
S("m", "normal", "心柱のまわりは、\n吹き抜けになっているのよ。", PILLAR_REP, label="心柱のまわりは吹き抜け（復元の心柱）")
S("m", "normal", "法隆寺の五重塔の高さは、\nてっぺんまで約32メートル。", H19, label="法隆寺の五重塔　約32m")
S("z", "surprise", "30メートルのマダツボミと、\nだいたい同じなのだ。", "row:art:69|30メートルのマダツボミ;" + HORYU_P + "|約32メートルの塔",
  label="だいたい同じ高さ")
S("m", "normal", "偶然だと思うけどね。\nその法隆寺の心柱を調べたら、\nおもしろいことが、わかったの。", H19, label="法隆寺の五重塔の心柱")
S("m", "normal", "根元の木の年輪を数えると、\n594年に切られた木だったわ。", RINGS, label="年輪で調べると594年",
  big="594年に切られた木", bf="mincho", ans=True)
S("m", "normal", "外側の年輪まで残っていたから、\n切った年まで、ぴったりわかったの。", RINGS, label="外側の年輪まで残っていた")
S("z", "surprise", "1400年以上も前の木なのだ！？", RINGS, label="1400年以上前の木")
S("m", "normal", "この年が、謎を1つ増やしたの。\n日本書紀には、670年に法隆寺が全焼したとあるわ。", HORYU_KONDO, label="日本書紀　670年に全焼")
S("m", "normal", "今の塔は、そのあとに\n建て直されたと考えられているの。", HORYU_KONDO, label="今の塔は火事のあとの再建")
S("z", "surprise", "なのに、柱の木は、\n594年に切られていたのだ？", RINGS, label="柱は火事より前の木")
S("m", "normal", "そう。燃える70年以上も前の木よ。\nなぜ古い木を使ったのかは、今も議論が続いているわ。", HORYU_KONDO, label="なぜ古い木を？　今も議論")
S("m", "normal", "それから、心柱の根元の、\n地面の下を調べると、", HORYU, label="心柱の根元を調べると")
S("m", "normal", "根元が腐って、\n空洞になっていたの。", CAVITY, label="心柱の下の空洞（1926年の実測図）", ans=True)
S("z", "shock", "柱の根っこが、\nなくなっていたのだ！？", CAVITY, label="根元がなくなっていた")
S("m", "normal", "それでも、塔は、\nちゃんと立っていたわ。", H4, label="それでも塔は立っていた")
S("m", "normal", "心柱が重さを支えていない、\nなによりの証拠ね。", H4, label="重さを支えていない証拠")
S("m", "normal", "今は、根元の空洞には、\n砂が詰めてあるのよ。", HORYU_GATE, label="今は空洞に砂を詰めてある")
S("m", "normal", "1926年には、心柱の下の礎石から、\nお釈迦様の骨を納める器も見つかったわ。", PILLAR_BASE, label="心柱の下の礎石　1926年に舎利の器")
S("z", "think", "じゃあ、心柱は、\n何のための柱なのだ？", SHIN, label="心柱は何のため？")

# ---- 第三層 ----
T("第三層", "吊られた柱", "第三層　宙に浮いている日光の心柱", font="reggae",
  x={"head": "日光東照宮の五重塔の\n心柱は鎖で吊られて\n地面から約10cm浮いている",
     "img": [NIKKO], "bubble": "浮いてるのだ！？", "who": "z",
     "post": "日光東照宮の五重塔（1818年に建て直し）の心柱は、上のほうから鎖で吊られていて、下の礎石から約10センチ浮いています。木の塔は年月で縮むので、心柱が屋根を突き上げないようにする工夫だと説明されています。柱が地面に着いていない塔、見てみたいですか？"})
S("m", "normal", "心柱が、地面から浮いている塔もあるの。\n栃木県の、日光東照宮の五重塔よ。", NIKKO, label="日光東照宮の五重塔（栃木県）")
S("m", "normal", "日光東照宮は、徳川家康をまつる神社。\n神社の中に、五重塔が立っているの。", NIKKO2, label="徳川家康をまつる日光東照宮")
S("m", "normal", "江戸時代の、1818年に建て直された塔よ。\n高さは、約36メートル。", N_OLD, label="1818年再建　高さ約36m")
S("m", "normal", "この塔の心柱は、上の階から、\n鎖で吊り下げられているの。", NIKKO, label="心柱を鎖で吊っている")
S("m", "normal", "下の礎石とのあいだは、\n約10センチ浮いているわ。", NIKKO2, label="礎石から約10センチ浮く", ans=True,
  big="柱が 約10センチ浮いている", bf="deco")
S("z", "surprise", "柱が、宙に\n浮いているのだ！？", N_ROOF, label="宙に浮いた柱")
S("z", "think", "揺れを逃がすために、\n浮かせているのだ？", NIKKO, label="揺れを逃がすため？")
S("m", "normal", "そう説明されることもあるわ。\nでも、よく挙げられる理由は、木の縮みなの。", NIKKO, label="よく挙げられる理由は木の縮み")
S("m", "normal", "木の塔は、何十年もたつと、\n乾いて少しずつ縮んで、低くなるの。", N_RED, label="塔は年月で縮む")
S("m", "normal", "でも、1本の太い心柱は、\nあまり縮まないのよ。", SHIN, label="心柱はあまり縮まない")
S("m", "normal", "すると、心柱が屋根を突き上げて、\nすき間から雨漏りしてしまうの。", SHIN, label="屋根を突き上げて雨漏り")
S("z", "think", "柱だけ、\nにょきっと飛び出すのだ。", SORIN, label="心柱が飛び出す")
S("m", "normal", "吊っておけば、塔が縮んだぶん、\n心柱もいっしょに下がるでしょ。", NIKKO, label="吊れば一緒に下がる", ans=True)
S("z", "happy", "なるほどなのだ。\n浮いているのは、雨漏り対策なのだ。", NIKKO2, label="雨漏りを防ぐ工夫")
S("m", "normal", "江戸時代の大工さんが、\n考え出した工夫だと言われているわ。", N_RED, label="江戸時代の工夫")
S("z", "think", "支えてもいない、地面にも着いていない。\n心柱って、ふしぎな柱なのだ。", PILLAR_REP, label="ふしぎな柱")
S("m", "normal", "そうなの。だから、地震のときに\n何をしているのかが、ずっと議論されてきたの。", PILLAR_REP, label="地震のときに何をしている？")

# ---- 第四層 ----
T("第四層", "倒れない理由", "第四層　なぜ倒れないのか、まだわからない", font="potta",
  x={"head": "五重塔の5分の1の模型\n阪神大震災の揺れを\n何倍にしても倒れなかった",
     "img": [KOBE], "bubble": "何倍もなのだ！？", "who": "z",
     "post": "2004年、つくばの防災科学技術研究所で、宮大工が作った高さ約6メートルの五重塔の模型（5分の1）を揺らす実験がありました。阪神・淡路大震災の神戸の揺れを何倍にも強め、2888ガルにしても倒れませんでした。でも、なぜ倒れないのかは、今もはっきりしていません。"})
S("z", "think", "結局、五重塔は、\nどうして倒れないのだ？", DAIGO, label="なぜ倒れない？")
S("m", "normal", "実は、まだ、\nはっきりわかっていないの。", DAIGO, label="まだはっきりしない", ans=True)
S("z", "shock", "わかっていないのだ！？", DAIGO, label="わかっていない？")
S("m", "normal", "1996年には、五重塔はなぜ倒れないか\nという題の本まで出ているわ。", KOFUKU2, label="1996年に出た本")
S("m", "normal", "説は、いくつもあるの。\n心柱が、振り子やヤジロベエのように働く説。", SHIN, label="振り子説、ヤジロベエ説")
S("m", "normal", "5つの屋根が、蛇のくねくね踊りのように\n互い違いに揺れて、力を逃がす説。", TOJI, label="スネークダンス説")
S("m", "normal", "心柱が、揺れる屋根を押さえて、\nかんぬきのように働く説。", SHIN, label="心柱がかんぬきになる説")
S("m", "normal", "図書館の調べものの回答でも、\nどれとも決めがたい、とされているわ。", KOFUKU_OLD, label="どれとも決めがたい")
S("z", "think", "本物の塔で、\n試すわけにもいかないのだ。", KOFUKU_OLD, label="本物では試せない")
S("m", "normal", "そこで2004年、つくばの研究所で、\n本物そっくりの模型を、揺らしてみたの。", DAIGO_SAKURA, label="2004年　防災科学技術研究所")
S("m", "normal", "宮大工の人が、昔の作り方のまま、\n5分の1の大きさで作った五重塔よ。", DAIGO2, label="宮大工が作った5分の1の模型")
S("m", "normal", "高さは、約6メートル。\n77回も、揺らしたそうよ。", DAIGO2, label="高さ約6メートル　77回揺らした")
S("m", "normal", "1995年の阪神大震災の、神戸の揺れを、\n何倍にも強くしてみたの。", KOBE, label="1995年　阪神・淡路大震災")
S("m", "normal", "揺れの強さは、ガルという単位で表すの。\n神戸で観測された揺れは、約800ガル。", KOBE, label="神戸の揺れ　約800ガル")
S("m", "normal", "実験では、それを強めて、\n2888ガルまで揺らしたわ。", KOBE, label="実験では2888ガル")
S("z", "think", "3倍以上なのだ。\nさすがに、倒れたのだ？", KOBE, label="3倍以上の揺れ")
S("m", "normal", "倒れなかったの。\nてっぺんも、15センチほどしか動かなかったわ。", DAIGO2, label="倒れなかった", ans=True,
  big="それでも倒れなかった", bf="potta")
S("z", "surprise", "マダツボミみたいに、\nしなって、よけたのだ！", "art:69", label="しなってよける？")
S("m", "normal", "マダツボミの図鑑にも、\nこう書いてあるわね。", "row:art:69|マダツボミ;art:70|ウツドン;art:71|ウツボット", label="マダツボミの図鑑")
S("m", "normal", "細く、しなやかな体は、\nどんな強い攻撃でも、しなって避ける。", "art:69", label="ルビー・サファイアの図鑑",
  big="どんな強い攻撃でも しなって避ける", bf="deco")
S("m", "normal", "別の模型の実験では、心柱のつなぎ方を変えると、\n塔の揺れ方が変わったそうよ。", SHIN, label="心柱で揺れ方が変わる")
S("m", "normal", "心柱が、塔の揺れを押さえる働きは、\nあるらしいの。", SHIN, label="心柱が揺れを押さえる働き")
S("m", "normal", "でも、それだけで倒れないのかは、\n今も研究が続いているわ。", TOJI_GARDEN, label="今も研究が続いている")

# ---- 最深層 ----
T("最深層", "634メートルの心柱", "最深層　スカイツリーの心柱", font="train",
  x={"head": "東京スカイツリーの中には\n高さ375メートルの\n心柱が立っている",
     "img": [SKY], "bubble": "五重塔と同じ名前なのだ", "who": "z",
     "post": "東京スカイツリーの真ん中には、直径8メートル、高さ375メートルの鉄筋コンクリートの筒「心柱」があります。上のほうは鉄骨の塔とオイルダンパーでつながれ、地震の揺れを最大で約50%減らします。設計した会社は、結果的に五重塔に似た形になったので、この名前にしたと説明しています。"})
S("m", "normal", "そして、心柱の名前は、\n今も使われているの。", SKY, label="東京スカイツリー（634m）")
S("m", "normal", "東京スカイツリー。\n2012年に開業した、高さ634メートルの電波塔よ。", SKY_UP, label="2012年5月22日に開業")
S("m", "normal", "スカイツリーの真ん中にも、\n心柱があるの。", SKY_DOC, label="スカイツリーの心柱（赤い線）", ans=True)
S("z", "surprise", "スカイツリーにも、\n心柱があるのだ！？", SKY_DOC, label="スカイツリーにも心柱")
S("m", "normal", "設計したのは、日建設計という、\n大きな建物を設計する会社よ。", SKY_UP, label="設計は日建設計")
S("m", "normal", "鉄筋コンクリートでできた、筒の形の柱よ。\n直径8メートル、高さ375メートル。", SKY_DOC, label="直径8m　高さ375m")
S("m", "normal", "外側の鉄骨の塔とは、\n別々に立っているの。", SKY_DOC, label="外の鉄骨の塔とは別々")
S("m", "normal", "筒の中には、上のほうまで続く\n非常階段が通っているの。", SKY_BASE, label="心柱の中は非常階段")
S("z", "surprise", "柱の中を、\n階段でのぼれるのだ！？", SKY_BASE, label="柱の中に階段")
S("m", "normal", "下から125メートルまでは、塔とつないで、\nそこから上は、オイルダンパーでつないであるの。", DAMPER, label="上はオイルダンパーでつなぐ")
S("z", "think", "オイルダンパーって、\n何なのだ？", DAMPER, label="オイルダンパーとは？")
S("m", "normal", "油の入った筒で、動きにブレーキをかける部品よ。\n車のサスペンションにも使われているわ。", DAMPER, label="油で動きにブレーキをかける部品")
S("m", "normal", "地震のとき、重い心柱は、\n外の塔と、ずれて揺れるの。", SKY_DOC, label="心柱は外の塔とずれて揺れる")
S("m", "normal", "そのずれを、ダンパーが受け止めて、\n揺れを打ち消していくの。", SKY_DOC, label="ずれを受け止めて揺れを消す")
S("m", "normal", "地震の揺れを、最大で約50%も\n減らせるそうよ。", SKY_BASE, label="地震の揺れを最大約50%減らす",
  big="揺れを 最大約50%減らす", bf="train")
S("m", "normal", "強い風で揺れるときも、\n最大で約30%減らせるんですって。", SKY_SPRING, label="強い風の揺れも最大約30%減")
S("z", "happy", "五重塔のまねをして、\n作ったのだ！", THREE, label="五重塔のまね？")
S("m", "normal", "それが、ちょっと違うの。\n設計した会社によると、まねしたわけではないのよ。", THREE, label="まねしたわけではない")
S("m", "normal", "最新の揺れを抑える仕組みを考えたら、\n結果的に、五重塔によく似た形になったの。", THREE, label="結果的に五重塔に似た",
  ans=True)
S("m", "normal", "だから、心柱という名前を\nつけたんですって。", THREE, label="だから心柱と名付けた")
S("z", "surprise", "考えていったら、\n昔の答えに、たどり着いたのだ。", THREE, label="昔の答えにたどり着いた")
S("m", "normal", "スカイツリーは、工事中の2011年3月11日に、\n東日本大震災の揺れを受けているわ。", SKY_TOKYO, label="2011年3月　工事中の塔")
S("m", "normal", "ちょうど、625メートルのあたりで、\nてっぺんのアンテナの塔を、引き上げていたところ。", SKY_TOKYO, label="625メートル付近で作業中")
S("z", "shock", "そんな高いところで、\n地震なのだ！？", SKY_TOKYO, label="高いところで地震")
S("m", "normal", "けがをした人はいなくて、\n塔の骨組みにも、被害はなかったの。", SKY_2010, label="けが人なし　骨組みの被害なし")
S("m", "normal", "その1週間後の3月18日に、\n予定どおり、634メートルに届いたわ。", SKY_634, label="3月18日　634mに到達")

# ---- まとめ ----
S("m", "think", "今日の答え。揺れる柱が塔を守るのかは、\n五重塔では、まだ決着していないの。", TWO, label="今日の答え", sec="まとめ")
S("m", "normal", "でも、心柱という名前は、\n634メートルの塔の真ん中に、受け継がれたわ。", THREE, label="心柱の名前は受け継がれた")
S("z", "think", "1400年たっても、\nまだ答えが出ていないのだ。", HORYU_P, label="1400年たっても謎")
S("m", "normal", "ゲームの柱は、30メートルのマダツボミ。\n本物の塔の柱は、1400年前の木。", "row:art:69|マダツボミの柱;" + RINGS + "|594年の木", label="ゲームの柱と本物の柱")
S("z", "happy", "どっちも、\nとんでもない柱なのだ。", TWO, label="どっちもすごい柱")
S("m", "normal", "そう。ゲームのお坊さんの台詞も、\n半分は本当で、半分は、まだ研究中ね。", EN_LINE, label="台詞は半分本当")
S("z", "happy", "マダツボミのとうの柱も、\nけっこう、本気の柱だったのだ。", IN_HGSS, label="マダツボミのとうの柱")
S("m", "normal", "次にマダツボミのとうに登ったら、\n真ん中の柱を、よく見てみてね。", ST_HGSS, label="次に塔に登ったら")
S("z", "normal", "今日の採掘はここまでなのだ。\nチャンネル登録も、よろしくなのだ。", F1, label="マダツボミのとう")
L.append({"type": "ed"})

SAY = {"通って": "とおって", "いちばん上": "いちばんうえ", "東日本大震災": "ひがしにほん大震災"}
KANA = {
    "55メートル！？": "ゴジュウゴメ'エトル、ビ'ルノ/ジュウナンガイブ'ンナノダ",
    "1400年以上も前の木なのだ": "センヨンヒャク'ネン/イジョ'オモ/マ'エノ/キ'ナノダ",
    "1400年たっても": "センヨンヒャク'ネン/タ'ッテモ、マ'ダ/コタエガ'/デテイナイノ'ダ",
    "ゲームの柱は、30メートル": "ゲ'エムノ/ハシラ'ワ、サンジュウメ'エトルノ/マダツ'ボミ、ホンモノノ'/ト'オノ/ハシラ'ワ、センヨンヒャク'ネン/マ'エノ/キ'",
    "宮大工の人が": "ミヤダ'イクノ/ヒトガ'、ムカシノ'/ツクリカ'タノ/ママ'、ゴブンノイ'チノ/オオキ'サデ/ツク'ッタ/ゴジュウノ'トオヨ",
}
for l in L:
    t = l.get("t", "")
    if any(k in t for k in SAY):
        sy = t.replace("\n", "")
        for k, v in SAY.items(): sy = sy.replace(k, v)
        l["say"] = sy
for l in L:
    for k, v in KANA.items():
        if l.get("t", "").replace("\n", "").startswith(k): l["kana"] = v

script = {
    "no": 33,
    "title": "ポケモン金銀のマダツボミのとう、モデルとされる五重塔はなぜ地震で倒れないのか？",
    "neta": "マダツボミの塔のモデルは世界最古級の木造建築",
    "experiment": "書き出し=Pポケモン",
    "thumb": {"layout": "v2", "pre": "マダツボミのとうの元ネタ", "big": ["地震で", "倒れない塔"], "hl": 1, "hl_color": "red",
              "fonts": ["mincho", "mincho"], "pre_font": "maru", "pre_size": 54, "back": TOJI,
              "photo": HORYU_P, "photo_label": "法隆寺の五重塔", "chara": None,
              "sticker": {"img": "art:69", "h": 230, "x": 590, "y": 480}, "big_w": 600},
    "lines": L,
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(script, open(os.path.join(here, "script.json"), "w"), ensure_ascii=False, indent=1)
n = sum(len(l.get("t", "").replace("\n", "")) for l in L)
print("行数", len(L), "字幕の字数", n)
import itertools
from collections import Counter
runs = [k for k, _ in itertools.groupby(l.get("img") for l in L if l.get("type") != "title")]
print("出し直し", [(k, v) for k, v in Counter(runs).items() if v > 2 and k])
for l in L:
    for x in l.get("t", "").split("\n"):
        if len(x) > 26: print("長い", x)
