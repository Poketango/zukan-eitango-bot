import json, os
# 第022回 台本（人口35人の村で、ポケモンGOが夜に禁止された。）
# 2026-12-03 定期作業で作成。ネタ帳「人口35人の村が夜のポケモンGOを禁止」。
# SNS実験記録（採掘場の横動画）の追加の実験：12/1〜12/14公開分は「事件・裁判・禁止・処分」に関わる現実の出来事を題材にする → 禁止と裁判の話。
# 裏取り（2つ以上の情報源で照合したものだけを使う）：
#   リロにプレイヤーが押し寄せた（2016年7〜8月、珍しいポケモン、夜中の3〜4時まで、騒音とごみ）：VRT NWS、NoobFeed、4gamers.be、NOS
#   住民が夜の外出禁止を求めた、市の報道官は最初「非現実的」、警察の巡回とごみ回収を毎日に：NOS 2016-08-18、4gamers
#   アントワープ市議会が承認、22時〜7時、2016年12月31日まで：VRT 2016-09-27、4gamers、iTechPost、Oddity Central
#   人口約35人（2016年の報道）：VRT、NoobFeed、iTechPost。統計では2024年に43人（citypopulation.de）
#   リロ要塞：ウィレム沈黙公（オラニエ公）の命令、スペイン軍からアントワープを守る、16世紀の終わり：アントワープ大学、ウィキペディア
#   港の拡張で4つの村（Oosterweel、Wilmarsdonk、Oorderen、旧Lillo）が消え、要塞の中の村だけ残った：VRT 2022、Amusing Planet、ウィキペディア
#   ドゥール：取り壊しの計画で人がほとんどいなくなり、2022年に村を残すと決まった：AFP（The Star）、Brussels Times
#   キックダウン：2016年8月に「オランダのポケモンの首都」を名乗り数千人：DutchNews、AFP（phys.org）。Natura 2000：Binnenlands Bestuur、IBTimes
#   市の対策（警備員、柵、仮設トイレ）：DutchNews、NOS
#   2016年9月28日 仮処分の申し立て、8月半ばから連絡しても返事がない、求めたこと（23時〜7時、保護区は完全に）：DutchNews、Binnenlands Bestuur、IBTimes
#   10月7日 ナイアンティックが保護区と線路から外すと約束、夜は技術的に難しいが取り組む：Binnenlands Bestuur（ANP）、DutchNews
#   10月11日 市は手続きを凍結（判決は出ていない）：RTÉ、phys.org（AFP）
#   ProRail 2016年7月12日、ハッテムで2人が線路から連れ出された、列車の減速：Treinreiziger（ANP）、IBTimes UK
#   削除の申請の窓口（2016年7月）：iMore、Fortune。広島の平和記念公園、ベルリンの記念碑：RTÉ、phys.org
# 使っていないもの：罰金350ユーロ（1つの出典だけ）、1日2,000人（1つの出典だけ）、規則の範囲の通りの名前（1つの出典だけ）、
#   ナイアンティックがかえってポケストップを増やした話（1つの出典だけ）、街灯の分解、要塞の着工年（資料で違う）、ジュルビーズの例。
L = []
def S(w, face, t, img=None, **kw):
    d = {"w": w, "face": face, "t": t}
    if img: d["img"] = img
    d.update(kw); L.append(d)
def T(sub, t, sec=None, **kw):
    L.append({"type": "title", "sub": sub, "t": t, **({"sec": sec} if sec else {}), **kw})

# コモンズ（2026-12-03 に内蔵ブラウザで実在と中身を確かめた）
LILLO = "commons:Lillo ID10880.jpg"                       # リロの通り
LILLO_NIGHT = "commons:Havenmarkt, Lillo, Belgie pic2.JPG"  # 夜の広場と教会（2016年1月）
LILLO_NIGHT2 = "commons:Havenmarkt, Lillo, Belgie pic1.JPG"
LILLO_ST = "commons:Tolhuisstraat, Lillo, Belgie pic1.JPG"
LILLO_SQ = "commons:Lillo kerk en plein.jpg"
LILLO_KAZ = "commons:Lillo Kazerneplein.JPG"
LILLO_MAP = "commons:Lillo plattegrond.JPG"                # 村の案内板の地図（星形の要塞）
LILLO_1649 = "commons:Fort Lillo (Atlas van Loon).jpg"     # 1649年の地図
LILLO_MOAT = "commons:Lillo vestinggracht.JPG"
LILLO_RIVER = "commons:Lillo Schelde.jpg"
LILLO_HARBOR = "commons:Lillo haven laagtij.JPG"
WILLEM = "commons:William I, Prince of Orange by Adriaen Thomasz. Key Rijksmuseum Amsterdam SK-A-3148.jpg"
PORT = "commons:Port of Antwerp - 54779144289.jpg"
PORT2 = "commons:Port of Antwerp - 54779144289.jpg"
MILL = "commons:Molen \"De Eenhoorn\", Lillo (Antwerpen).jpg^commons:A Lillo, De Eenhoorn, stellingmolen 07W.JPG"
DISTRICT = "commons:District Berendrecht-Zandvliet-Lillo Location 2025.svg^commons:Antwerpen Districten 2025.svg"
WILMARS_1966 = "commons:De Afbraak Van Wilmarsdonk 1966 (groot).jpg"
WILMARS_CH = "commons:Wilmarsdonk - Sint-Laurentiuskerk.jpg"
DOEL = "commons:Doel - Village 1.jpg"
DOEL_SIGN = "commons:Doel - Doel moet blijven 1.jpg"
FERRY = "commons:Lillo-Doel - Ferry 1.jpg"
BENELUX = "commons:Benelux location map.svg^commons:Benelux-map.svg"
CITYHALL = "commons:Antwerp city hall.jpg^commons:Stadhuis Grote Markt Antwerpen.jpg"
CITYHALL2 = "commons:Stadhuis Grote Markt Antwerpen.jpg^commons:Antwerp city hall.jpg"
BINNENHOF = "commons:Den Haag, het Binnenhof diverse RM met de Hofvijver op de voorgrond foto8 2015-08-05 18.56.jpg"
COURT = "commons:Paleis van Justitie Prins Clauslaan.jpg"
HATTEM = "commons:Hattem.jpg^commons:Dijkpoort Hattem P1570699.jpg"
PRORAIL = "commons:ProRail logo op bouwkeet.jpg"
AMC = "commons:Academisch Medisch Centrum Amsterdam 001.jpg"
HANKE = "commons:John Hanke by Gage Skidmore.jpg"
GHQ = "commons:Googleplex HQ (cropped).jpg"
KIJK_BLVD = "commons:Kijkduin boulevard 2016.jpg"
KIJK_AIR = "commons:Luchtfoto Kijkduin.jpg"
HAGUE_MAP = "commons:The Hague location map (Den Haag).svg"
KIJK_2016 = "commons:Pokemon go kijkduin deltaplein 2016.jpg"   # 2016年9月3日のキックダウン
KIJK_DUNE = "commons:Kijkduin from the dunes.jpg"
KIJK_BEACH = "commons:Kijkduin Beach.jpg"
KIJK_SQ = "commons:Deltaplein Kijkduin 2020.jpg"
GRONINGEN = "commons:Pokemon Go Trainers Groningen (28980332695).jpg"   # 2016年8月のオランダのプレイヤー
PLAYER = "commons:Pokemon Go Player (28492023276).jpg"
LONDON = "commons:Pokémon GO - London Massive Lure Party - July 23, 2016 01.jpg"
STOP = "commons:Pokestop bern 1.jpg"
NOTRESPASS = "commons:Pokemon Go sign, no trespassing.jpg"
TRAIN = "commons:Delft DDM1 met NS 1858 als trein 5130 Dordrecht-Den Haag Centraal bocht (24743449053).jpg"
HIROSHIMA = "commons:Hiroshima Peace Memorial Park cenotaph.jpg"
BERLIN = "commons:Memorial to the Murdered Jews of Europe Berlin 2014-07-13.jpg"
GOLOGO = "commons:Pokémon GO logo.svg"
PHONE = "commons:App-augmented-reality-game-gps-163042.jpg"
RARE = "row:art:9|カメックス;art:149|カイリュー"
TWO_TOWNS = "row:" + LILLO_NIGHT + "|ベルギーのリロ;" + KIJK_2016 + "|オランダのキックダウン"
GONE = "row:" + WILMARS_1966 + "|1966年　取り壊し中の村>" + WILMARS_CH + "|今は教会の塔だけ"
TWO_PLACES = "row:" + HIROSHIMA + "|広島の平和記念公園;" + BERLIN + "|ベルリンの記念碑"

# ---- コールドオープン ----
S("m", "normal", "ベルギーの港の中に、\n人口わずか35人ほどの村があるの。", LILLO,
  sec="ポケモン雑学採掘場", label="ベルギーの村リロ",
  kana="ベルギイノ/ミナトノ/ナカニ、ジ'ンコオ/ワズカ/サンジュウゴニンホドノ/ム'ラガ/ア'ルノ")
S("m", "normal", "2016年、この村で、\n夜のポケモンGOが禁止されたわ。", LILLO_NIGHT, label="2016年　夜のポケGO禁止",
  big="夜10時から朝7時まで ポケモンGO禁止", bf="mincho", ans=True)
S("z", "shock", "村で、ポケモンGOが禁止！？\nいったい何があったのだ！？", LILLO_NIGHT, label="何があった？")
S("m", "normal", "となりのオランダでは、市が、\nポケモンGOの会社を、裁判に訴えたの。", KIJK_2016, label="オランダのキックダウン")
S("z", "surprise", "ゲームの会社を、\n町が訴えたのだ！？", KIJK_2016, label="町がゲームの会社を訴えた")
L.append({"type": "op", "w": "m", "t": "ポケモンの深い雑学を掘り出す、\nポケモン雑学採掘場。",
          "say": "ポケモンの深い雑学を掘り出す、ポケモン雑学さいくつじょう。"})

# ---- 導入 ----
S("m", "normal", "2016年の夏、ポケモンGOが、\n世界中で遊べるようになったわね。", LONDON, sec="導入　2016年の夏",
  label="2016年7月　ロンドンの集まり")
S("z", "happy", "覚えているのだ。\nみんな、スマホを持って外を歩いていたのだ。", GRONINGEN, label="2016年8月　オランダ")
S("m", "normal", "ゲームの地図は、現実の地図そのもの。\n実際にその場所まで歩かないと、\nポケモンに会えないゲームだったわね。", PHONE, label="現実の地図で遊ぶゲーム")
S("m", "normal", "ポケストップのある場所や、\n珍しいポケモンが出る場所に、人が集まったの。", STOP, label="ポケストップの場所に人が集まる")
S("m", "normal", "でも、人が集まりすぎて、\n困ってしまった町も出てきたのよ。", NOTRESPASS, label="2016年7月の看板")
S("z", "think", "ポケモンGOの人に向けた、\n立ち入り禁止の看板なのだ。", NOTRESPASS, label="ポケモンGOの人へ")
S("m", "normal", "今日は、ベルギーとオランダ。\n夜のポケモンGOを止めようとした、2つの町の話よ。", BENELUX, label="ベルギーとオランダ")
S("m", "normal", "ベルギーのリロ村と、\nオランダのハーグ市のキックダウン。", TWO_TOWNS, label="2つの町")
T("本日の採掘", "町はなぜ、夜のポケモンGOを止めたのか？", font="mincho")

# ---- 第一層 ----
T("第一層", "港の中の要塞の村", "第一層　港に取り残された村", font="deco",
  x={"head": "ベルギーのリロは\n港の中に残った\n人口約35人の要塞の村",
     "img": [LILLO_MAP], "bubble": "星の形なのだ", "who": "z",
     "post": "ベルギーのアントワープ港の中にあるリロは、16世紀の終わりに作られた星形の要塞の中の村です。港を広げるために周りの4つの村が取り壊され、要塞の中だけが残りました。2016年の報道で人口は約35人。この静かな村に、ポケモンGOの人が押し寄せました。行ってみたいですか？"})
S("m", "normal", "1つめの舞台は、ベルギーのアントワープ。\nヨーロッパで2番目に大きな港の町よ。", PORT, label="アントワープの港（ベルギー）")
S("m", "normal", "スヘルデ川に沿って、コンテナの船着き場が、\n何キロも続いているわ。", PORT, label="スヘルデ川沿いの港",
  kana="スヘ'ルデガワニ/ソ'ッテ、コンテ'ナノ/フナツキバガ、ナンキ'ロモ/ツヅイテ/イ'ルワ")
S("m", "normal", "その広い港の中に、\nリロという小さな村があるの。", DISTRICT, label="アントワープの北の港の地区")
S("m", "normal", "村は、川のそばの、\n星の形をした要塞の中にあるわ。", LILLO_MAP, label="村の案内板の地図")
S("z", "surprise", "ほんとに、星の形なのだ。\nまわりが堀で囲まれているのだ。", LILLO_1649, label="1649年の地図のリロ要塞",
  kana="ホ'ントニ、ホシノ/カタチナ'ノダ。マワリガ/ホ'リデ/カコマレテ/イ'ルノダ")
S("m", "normal", "16世紀の終わりに、オランダの独立を率いた\nウィレム沈黙公が、作らせた要塞なの。", WILLEM, label="ウィレム沈黙公（オラニエ公）",
  kana="ジュウロク'セイキノ/オワリニ、オランダノ/ドクリツオ/ヒキイタ、ウィレム/チンモ'クコオガ、ツクラセタ/ヨオサイナノ")
S("m", "normal", "スペインの軍から、\nアントワープを守るためよ。", LILLO_MOAT, label="スペインの軍から守る要塞")
S("z", "think", "400年以上前の要塞に、\n人が住んでいるのだ。", LILLO_ST, label="要塞の中の家",
  kana="ヨンヒャクネン/イジョオ/マエノ/ヨオサイニ、ヒトガ/ス'ンデ/イ'ルノダ")
S("m", "normal", "でも、村がこんなに小さくなったのは、\n要塞のせいではないの。", LILLO_SQ, label="リロの教会と広場")
S("m", "normal", "1950年代から60年代にかけて、\n港を広げるために、まわりの村が取り壊されたの。", WILMARS_1966, label="1966年　取り壊される村",
  kana="セ'ンキュウヒャク/ゴジュウネンダイカラ/ロクジュウネンダイニ/カ'ケテ、ミナトオ/ヒロゲル/タメニ、マワリノ/ムラガ/トリコワサレタノ")
S("m", "normal", "消えた村は、4つ。\n要塞の外にあった、昔のリロの村もそうよ。", GONE, label="港のために消えた4つの村", ans=True)
S("z", "sad", "教会の塔だけが、\nぽつんと残っているのだ。", WILMARS_CH, label="今は教会の塔だけ")
S("m", "normal", "要塞の中の村だけが、\n港の中に、取り残されたの。", LILLO_HARBOR, label="要塞の中の村だけが残った")
S("m", "normal", "2016年の報道では、\n人口は、35人ほどと書かれているわ。", LILLO, label="2016年　人口約35人",
  kana="ニセンジュウロ'クネンノ/ホオドオデワ、ジ'ンコオワ、サンジュウゴニンホドト/カカレテ/イ'ルワ")
S("m", "normal", "川の向こう岸のドゥールという村も、\n取り壊しの計画で、人がほとんどいなくなったの。", DOEL, label="向こう岸の村ドゥール")
S("m", "normal", "ドゥールのすぐ横には、\n原子力発電所まで建っているのよ。", DOEL, label="ドゥールの村と原子力発電所")
S("m", "normal", "リロとドゥールのあいだは、\n川を渡る小さな船で行き来できるの。", FERRY, label="リロとドゥールを結ぶ船")
S("m", "normal", "住民たちは、村を残してと訴え続けて、\n2022年に、村を残すことが決まったわ。", DOEL_SIGN, label="ドゥールを残せ、の看板",
  kana="ジューミンタチワ、ム'ラオ/ノコシテト/ウッタエツヅケテ、ニセンニジュウニ'ネンニ、ム'ラオ/ノコス/コトガ/キマッタワ")
S("z", "sad", "港のために、\n村がいくつも消えたのだ。", PORT, label="広がり続けた港")
S("m", "normal", "そんな、静かな要塞の村に、\n2016年の夏、人が押し寄せたの。", LILLO_NIGHT2, label="2016年の夏のリロ")

# ---- 第二層 ----
T("第二層", "夜中の3時まで", "第二層　35人の村に押し寄せた人たち", font="maru",
  x={"head": "人口35人の村リロに\n珍しいポケモンを求めて\n毎晩プレイヤーが押し寄せた",
     "img": [LILLO_NIGHT], "bubble": "夜中の3時までなのだ", "who": "z",
     "post": "2016年の夏、ベルギーのリロ村には、ポケストップと珍しいポケモンが集まっていました。カメックスやカイリューが出るとSNSで広まり、何百人ものプレイヤーが、夜中の3時、4時まで集まりました。住民は騒がしさとごみに悩みました。あなたなら、夜中でもカイリューを取りに行きますか？"})
S("z", "think", "どうして、そんな小さな村に、\n人が来たのだ？", LILLO_NIGHT2, label="どうして小さな村に？")
S("m", "normal", "通りが数本しかない村に、ポケストップと、\n珍しいポケモンが、集まっていたの。", LILLO_ST, label="通りが数本しかない村")
S("m", "normal", "ポケストップは、教会や風車、記念碑のような、\n目印になる場所に置かれることが多いの。", MILL, label="リロの風車",
  say="ポケストップは、教会やふうしゃ、記念碑のような、目印になる場所に置かれることが多いの。")
S("m", "normal", "古い要塞の村には、\nそういう目印が、ぎゅっと詰まっていたのね。", LILLO_SQ, label="目印が詰まった村")
S("z", "happy", "歩かなくても、\nポケストップが回せる村なのだ。", LILLO_ST, label="歩かずに回せる村")
S("m", "normal", "カメックスやカイリューが出ると、\nSNSで広まったのよ。", RARE, label="出ると広まったポケモン", ans=True)
S("z", "happy", "配信されたころのカイリューは、\nめったに会えなかったのだ。", "art:149", label="カイリュー")
S("z", "think", "ミニリュウから育てると、\nカイリューへの最後の進化だけで、\nアメが100個も要ったのだ。", "row:art:147|ミニリュウ>art:148|ハクリュー>art:149|カイリュー", label="カイリューまでの進化",
  kana="ミニリュ'ウカラ/ソダテルト、カイリュ'ウエノ/サ'イゴノ/シンカダケデ、ア'メガ/ヒャッコモ/イッタノダ")
S("m", "normal", "だから、野生のカイリューに\n会えるなら、それだけで大事件ね。", "art:149", label="野生のカイリューは大事件")
S("z", "happy", "出るとわかったら、\nボクも夜中でも行っちゃうのだ。", "art:149", label="夜中でも行きたくなる")
S("m", "normal", "そう思った人が、何百人もいたの。\n毎日のように、村に来たわ。", PLAYER, label="何百人ものプレイヤー")
S("m", "normal", "しかも、夜中の3時、4時まで、\n人がいなくならなかったの。", LILLO_NIGHT, label="夜中の3時、4時まで",
  big="夜中の3時、4時まで", bf="potta",
  kana="シカモ、ヨナカノ/サ'ンジ、ヨ'ジマデ、ヒトガ/イナクナラナカ'ッタノ")
S("m", "normal", "話し声や車の音、\n瓶やたばこのごみ。", LILLO_SQ, label="騒がしさとごみ")
S("z", "sad", "35人の村に、何百人。\n住んでいる人は、眠れないのだ。", LILLO_NIGHT2, label="住民は眠れない",
  kana="サンジュウゴニンノ/ム'ラニ、ナンビャクニン。ス'ンデ/イル/ヒトワ、ネムレナ'イノダ")
S("m", "normal", "住民たちは、夜の外出禁止を、\n市に求めたの。", LILLO_KAZ, label="住民が夜の外出禁止を求めた")
S("z", "think", "ゲームのせいで、\n外出禁止になるのだ？", LILLO_KAZ, label="ゲームのせいで外出禁止？")
S("m", "normal", "アントワープ市の報道官も、最初は、\n現実的ではない、と答えたわ。", CITYHALL, label="市は最初「現実的でない」")
S("m", "normal", "代わりに、警察の見回りを増やして、\nごみの回収を、週2回から毎日にしたの。", LILLO_ST, label="見回りとごみの回収を増やした")
S("z", "think", "それでも、人は\n減らなかったのだ？", LILLO_NIGHT, label="それでも減らない")
S("m", "normal", "ええ。夜の騒ぎは、\n何週間も続いたの。", LILLO_NIGHT2, label="何週間も続いた")

# ---- 第三層 ----
T("第三層", "夜10時から朝7時", "第三層　村の夜のポケモンGO禁止", font="reggae",
  x={"head": "ベルギーのリロ村\n夜10時〜朝7時の\nポケモンGOを禁止",
     "img": [LILLO_NIGHT2], "bubble": "期限つきなのだ", "who": "z",
     "post": "2016年9月、ベルギーのアントワープ市議会は、港の中の村リロで、夜10時から朝7時まで外でポケモンGOを遊ぶことを禁じる決まりを認めました。期限は2016年の大みそかまで。人口約35人の村の頼みで決まりました。ゲームを、時間と場所で止める。あなたはどう思いますか？"})
S("z", "think", "村の決まりを、\n村で決めればいいのだ。", LILLO_KAZ, label="村で決めればいい？")
S("m", "normal", "それが、リロは、ひとつの町ではないの。\nアントワープ市の中の、1つの地区なのよ。", DISTRICT, label="リロはアントワープ市の一部")
S("m", "normal", "だから、決めるのは、村ではなくて、\n大きなアントワープ市のほうなの。", CITYHALL2, label="決めるのはアントワープ市")
S("m", "normal", "とうとう2016年9月、村の頼みを受けて、\nアントワープ市議会が、決まりを認めたの。", CITYHALL, label="2016年9月　市議会",
  kana="トオトオ/ニセンジュウロ'クネン/クガツ、ム'ラノ/タノミオ/ウケテ、アントワ'アプ/シギ'カイガ、キマリオ/ミトメタノ")
S("m", "normal", "夜10時から朝7時まで、村の通りや広場で、\nポケモンGOを遊ぶのは、禁止。", LILLO_NIGHT, label="夜10時〜朝7時は禁止", ans=True,
  big="夜10時〜朝7時 ポケモンGO禁止", bf="mincho",
  kana="ヨ'ルジュウジカラ/ア'サシチジマデ、ム'ラノ/トオリヤ/ヒロバデ、ポケモンゴ'オオ/アソブノワ、キ'ンシ")
S("z", "shock", "ほんとに、\n禁止になったのだ！？", LILLO_NIGHT, label="ほんとに禁止")
S("m", "normal", "期限は、2016年の、\n大みそかまでだったわ。", LILLO_SQ, label="期限は2016年12月31日まで",
  kana="キ'ゲンワ、ニセンジュウロ'クネンノ、オオミソカマデ/ダッタワ")
S("m", "normal", "市は、決まりが守られているか、\n見て回るとも言ったの。", LILLO_KAZ, label="市は見て回ると発表")
S("z", "think", "ゲームを遊ぶのを、\n町が止められるのだ？", PHONE, label="ゲームを町が止められる？")
S("m", "normal", "止めたのは、ゲームそのものではないの。\nその場所で、その時間に遊ぶこと、だけ。", "row:" + LILLO_NIGHT + "|その場所で;" + PHONE + "|夜に遊ぶこと",
  label="場所と時間だけを止めた")
S("m", "normal", "家の中や、昼間なら、\nいつもどおり遊べたのよ。", LILLO, label="昼間はいつもどおり")
S("m", "normal", "ベルギーでは、ほかにも、画面を見ながら\n車道を渡ると、55ユーロの罰金になりうる、\nと報じられていたわ。", PLAYER, label="歩きスマホに55ユーロの罰金も",
  kana="ベルギイデワ、ホカニモ、ガメンオ/ミナガラ/シャドオオ/ワタルト、ゴジュウゴユ'ウロノ/バッキンニ/ナリウル、ト/ホオジラレテ/イタワ")
S("z", "surprise", "歩きスマホで、\n罰金なのだ！？", PLAYER, label="歩きスマホで罰金")
S("m", "normal", "もとからある交通の決まりよ。\nポケモンGOで、あらためて注意されたの。", PLAYER, label="もとからある交通の決まり")
S("z", "happy", "夜の村で、スマホを見ながら\nうろうろしなければいいのだ。", LILLO_NIGHT2, label="夜にうろうろしない")
S("m", "normal", "でも、本当は、ゲームの中の地図から、\n村のポケモンを消すのが、いちばん早いでしょ。", GOLOGO, label="ゲームの地図から消せば早い")
S("z", "think", "ゲームの会社に、\n頼めばいいのだ。", GOLOGO, label="会社に頼めば？")
S("m", "normal", "その会社に、裁判で迫った町が、\nとなりのオランダにあるの。", HAGUE_MAP, label="オランダのハーグ")

# ---- 第四層 ----
T("第四層", "ポケモンの首都", "第四層　ハーグ市、ナイアンティックを訴える", font="potta",
  x={"head": "オランダのハーグ市は\nポケモンGOの会社を\n裁判に訴えた",
     "img": [KIJK_2016], "bubble": "町が会社を訴えたのだ", "who": "z",
     "post": "2016年、オランダのハーグ市の海辺のキックダウンは「オランダのポケモンの首都」を名乗り、数千人が来ました。保護区の砂丘が荒らされ、市はナイアンティックに連絡しても返事がなかったため、9月28日に裁判所へ急ぎの命令を求めました。審理の4日前、会社は保護区からポケモンを消すと約束しました。"})
S("m", "normal", "2つめの舞台は、オランダのハーグ。\n国の政治の中心の町よ。", BINNENHOF, label="ハーグの国会の建物")
S("m", "normal", "オランダの首都はアムステルダムだけど、\n国会や政府の建物は、ハーグにあるの。", BINNENHOF, label="国会と政府はハーグに")
S("z", "surprise", "首都と、政治の町が、\n別々なのだ。", HAGUE_MAP, label="オランダのハーグ市")
S("m", "normal", "その海辺に、キックダウンという地区があるの。", KIJK_AIR, label="キックダウン（2016年5月）")
S("m", "normal", "2016年の8月、キックダウンは、\n自分からこう名乗ったの。", KIJK_BLVD, label="2016年のキックダウンの海辺")
S("m", "normal", "オランダの、ポケモンの首都。", KIJK_BEACH, label="オランダのポケモンの首都",
  big="オランダの ポケモンの首都", bf="potta")
S("z", "surprise", "自分から呼んだのだ！？\nそれは、人が来るのだ。", KIJK_2016, label="自分から名乗った")
S("m", "normal", "来たのは、数千人。\nこれが、2016年9月のキックダウンの写真よ。", KIJK_2016, label="2016年9月3日のキックダウン", ans=True,
  kana="キタノワ、スウセ'ンニン。コレガ、ニセンジュウロ'クネン/クガツノ/キックダ'ウンノ/シャシンヨ")
S("m", "normal", "海辺の砂丘は、ナチュラ2000という、\nヨーロッパの自然の保護区なの。", KIJK_DUNE, label="自然の保護区の砂丘",
  kana="ウミベノ/サキュウワ、ナチュラ/ニセ'ント/ユウ、ヨオロ'ッパノ/シゼンノ/ホゴ'クナノ")
S("m", "normal", "ヨーロッパの国々が、守るべき自然を\n選んで登録した、保護区の集まりなの。", KIJK_DUNE, label="ヨーロッパの自然の保護区")
S("z", "think", "砂丘の中にも、\nポケモンが出たのだ？", KIJK_DUNE, label="砂丘にもポケモン")
S("m", "normal", "そこにプレイヤーが入り込んで、\n砂丘を踏み荒らし、ごみも増えたわ。", KIJK_DUNE, label="砂丘への立ち入りとごみ")
S("m", "normal", "市は、警備員を増やして、柵を高くして、\n仮設のトイレも置いたの。", KIJK_2016, label="警備員、柵、仮設トイレ",
  say="市は、警備員を増やして、さくを高くして、仮設のトイレも置いたの。")
S("z", "think", "市のお金で、\n後片付けをしているのだ。", KIJK_BLVD, label="市が後片付け")
S("m", "normal", "市は、8月の半ばから、\nポケモンGOを作ったナイアンティックに、\n電話や手紙で、頼み続けたの。", GOLOGO, label="ナイアンティックに連絡")
S("z", "think", "ナイアンティックって、\nどんな会社なのだ？", GHQ, label="ナイアンティックとは？")
S("m", "normal", "グーグルの社内から独立した、\nアメリカの会社よ。当時、\nポケモンGOを動かしていたのが、この会社。", GHQ, label="グーグルから独立した会社")
S("m", "normal", "社長は、ジョン・ハンケさん。グーグルで、\n地図のサービスを作っていた人よ。", HANKE, label="ジョン・ハンケ社長（2016年）")
S("z", "happy", "地図を作っていた人が、\n地図のゲームを作ったのだ。", HANKE, label="地図の人が作ったゲーム")
S("m", "normal", "でも、市には、\n返事がなかったわ。", KIJK_DUNE, label="返事がなかった")
S("m", "normal", "そこで、9月28日。市は裁判所に、\n急ぎの命令を出してほしいと訴えたの。", COURT, label="2016年9月28日　裁判所へ",
  kana="ソコデ、クガツ/ニジュウハチ'ニチ。シ'ワ/サイバ'ンショニ、イソギノ/メエレエオ/ダシテ/ホシ'イト/ウッタエタノ")
S("m", "normal", "コルト・ヘディングという、オランダの\n急ぎの裁判よ。ふつうの裁判より早く、\n裁判所が命令を出せるの。", COURT, label="急ぎの裁判（コルト・ヘディング）")
S("z", "surprise", "市が、ゲームの会社に、\n本気で裁判なのだ！", KIJK_2016, label="市が本気で裁判")
S("m", "normal", "求めたのは、2つ。夜11時から朝7時まで、\nポケモンを出さないこと。", KIJK_2016, label="夜11時〜朝7時は出さない",
  kana="モトメタノワ、フタ'ツ。ヨ'ルジュウイチジカラ/ア'サシチジマデ、ポケモンオ/ダサナ'イ/コト")
S("m", "normal", "それと、保護区の砂丘には、\n一切、出さないこと。", KIJK_DUNE, label="保護区には一切出さない")
S("z", "think", "裁判で、会社は\nどうなったのだ？", COURT, label="裁判はどうなった？")
S("m", "normal", "審理の日は、10月11日。\nその4日前の10月7日に、会社が約束したの。", GOLOGO, label="2016年10月7日　会社が約束",
  kana="シ'ンリノ/ヒワ、ジュウガツ/ジュウイチ'ニチ。ソノ/ヨッカマエノ/ジュウガツ/ナノカニ、カ'イシャガ/ヤクソク/シタノ")
S("m", "normal", "保護区から、ポケモンと、\nポケストップと、ジムを消します、って。", KIJK_DUNE, label="保護区から消すと約束", ans=True)
S("m", "normal", "夜だけ消すのは、技術的に難しい。\nでも、取り組む、とも答えたわ。", KIJK_2016, label="夜だけ消すのは難しい")
S("m", "normal", "それで市は、訴えをいったん止めたの。\nだから、判決は出ていないわ。", COURT, label="訴えを止めた　判決はなし")
S("z", "surprise", "裁判になる前に、\n会社のほうが動いたのだ。", KIJK_BEACH, label="審理の前に会社が動いた")
S("m", "normal", "町がゲームの会社を訴えたことは、\nAFP通信などで、世界にも伝えられたわ。", KIJK_AIR, label="世界中のニュースに")

# ---- 最深層 ----
T("最深層", "出てはいけない場所", "最深層　線路と記念碑からポケモンを消す", font="train",
  x={"head": "線路でポケモンを探す人が\n警察に連れ出された\nオランダの鉄道会社の頼み",
     "img": [TRAIN], "bubble": "線路は危ないのだ", "who": "z",
     "post": "2016年7月、オランダで線路に入ってポケモンを探す人が出て、警察が2人を連れ出しました。線路を管理するProRailはゲームを変えるよう求め、10月にナイアンティックは線路のまわりにポケモンを出さないと約束しました。広島の平和記念公園からもポケストップは外されました。"})
S("m", "normal", "10月7日に、会社はもう1つ、\n約束をしているの。", TRAIN, label="もう1つの約束")
S("m", "normal", "線路のまわりに、\nポケモンを出さない。", TRAIN, label="線路のまわりに出さない", ans=True)
S("z", "shock", "線路に、\nポケモンが出ていたのだ！？", PHONE, label="線路にポケモン？")
S("m", "normal", "配信されてすぐの7月、オランダの\nハッテムという町で、騒ぎがあったの。", HATTEM, label="2016年7月　ハッテム")
S("m", "normal", "ハッテムは、オランダの東のほうにある、\n古くて小さな町よ。", HATTEM, label="オランダの町ハッテム")
S("m", "normal", "線路に入っていた2人を、\n警察が連れ出したわ。", TRAIN, label="線路から2人を連れ出した")
S("m", "normal", "ハーグの南の、デルフトとスキーダムの\nあいだでは、線路の人のために、\n列車が速度を落としたの。", TRAIN, label="列車が速度を落とした")
S("m", "normal", "線路を管理する会社のプロレイルは、\nすぐに、ゲームを変えてほしいと頼んだわ。", PRORAIL, label="線路の会社がゲームの変更を求めた")
S("z", "sad", "線路でポケモンを探すのは、\n本当に危ないのだ。", PRORAIL, label="線路は危ない")
S("z", "think", "ゲームのせいで、\n列車まで遅くなったのだ。", TRAIN, label="列車まで遅くなった")
S("m", "normal", "アムステルダムの大きな病院でも、\n入ってはいけない場所にプレイヤーが入って、\n来ないでほしい、と呼びかけたわ。", AMC, label="アムステルダムの大学病院")
S("m", "normal", "ゲームの中にも、出てはいけない場所がある。\n2016年の夏に、それがはっきりしたの。", PHONE, label="出てはいけない場所")
S("m", "normal", "広島の平和記念公園や、ナチスに殺された\nユダヤの人たちを悼む、ベルリンの記念碑。", TWO_PLACES, label="祈りの場所")
S("m", "normal", "そういう場所からも、\nポケストップは外されたわ。", TWO_PLACES, label="ポケストップが外された", ans=True)
S("m", "normal", "ナイアンティックは、2016年の7月には、\nポケストップを消してほしい、という\n申し出を受け付けていたの。", STOP, label="消してほしい、の申し出の窓口")
S("m", "normal", "アプリの中からも、ポケストップの\n問題を知らせることができたわ。", PHONE, label="アプリから問題を知らせる")
S("m", "normal", "8月には、株式会社ポケモンも、\n消してほしいという申し出は、\nナイアンティックが受けると説明したわ。", GOLOGO, label="申し出はナイアンティックへ")
S("z", "think", "ゲームの地図が、\n現実の町に合わせていったのだ。", "row:" + GOLOGO + "|ゲームの地図>" + LILLO_MAP + "|現実の町", label="ゲームが現実に合わせる")
S("m", "normal", "そう。町の決まりと、裁判と、鉄道の会社が、\nゲームの地図を、書きかえさせたの。", "row:" + LILLO_NIGHT + "|町の決まり;" + KIJK_2016 + "|裁判;" + TRAIN + "|鉄道",
  label="ゲームの地図を書きかえさせた")

# ---- まとめ ----
S("m", "think", "今日の答え。ゲームが集めた人の数が、\n小さな町の夜が受け止められる量を、こえたのよ。", TWO_TOWNS, label="今日の答え", sec="まとめ")
S("z", "think", "ゲームが悪いのか、\n夜中に行く人が悪いのか、\nむずかしいのだ。", PLAYER, label="どっちが悪い？")
S("m", "normal", "どちらの町も、遊ぶ人を\n罰したかったわけではないの。\n夜の静けさと、自然を守りたかっただけ。", TWO_TOWNS, label="守りたかったもの")
S("z", "think", "今のリロは、\nどうなっているのだ？", LILLO, label="今のリロ")
S("m", "normal", "今も、要塞の中の、静かな村よ。\n統計では、40人ほどが住んでいるわ。", LILLO_RIVER, label="今も静かな要塞の村",
  kana="イ'マモ、ヨオサイノ/ナカノ、シ'ズカナ/ム'ラヨ。トオケエデワ、ヨンジュウニンホドガ/ス'ンデ/イ'ルワ")
S("m", "normal", "珍しいポケモンが出る場所にも、\nそこで眠っている人がいる、ってことね。", LILLO_NIGHT2, label="そこで眠っている人がいる")
S("z", "happy", "行くなら、昼間に、\n静かに遊ぶのだ。", LILLO_SQ, label="行くなら昼間に静かに")
S("m", "normal", "要塞の堀と、川の景色も、\nゆっくり見てきてね。", LILLO_MOAT, label="要塞の堀")
S("z", "happy", "カイリューが出なくても、\nいい村なのだ。", LILLO_RIVER, label="川のそばの村")
S("z", "normal", "今日の採掘はここまでなのだ。\nチャンネル登録も、よろしくなのだ。", FERRY, label="リロとドゥールを結ぶ船")
L.append({"type": "ed"})

script = {
    "no": 22,
    "title": "人口35人の村で、ポケモンGOが夜に禁止された。",
    "neta": "人口35人の村が夜のポケモンGOを禁止",
    "thumb": {"layout": "v2", "pre": "人口35人の村で", "big": ["夜のポケGO", "禁止"], "hl": 1, "hl_color": "red",
              "fonts": ["mincho", "mincho"], "pre_font": "maru", "pre_size": 66, "back": PORT,
              "photo": LILLO_NIGHT, "photo_label": "ベルギーの村リロ", "chara": None,
              "sticker": {"img": "art:149", "h": 290, "x": 460, "y": 420}, "big_w": 640},
    "lines": L,
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(script, open(os.path.join(here, "script.json"), "w"), ensure_ascii=False, indent=1)
n = sum(len(l.get("t", "").replace("\n", "")) for l in L)
print("行数", len(L), "字幕の字数", n)
