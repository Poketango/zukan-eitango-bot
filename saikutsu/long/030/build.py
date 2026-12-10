import json, os
# 第030回 台本（ポケモンGOのタマゴは寺院を汚すと、インドの最高裁判事の息子が訴えた。）
# 2026-12-10 定期作業で作成。12/1〜12/14 公開分は「事件・裁判・禁止・処分」の題材の実験（SNS実験記録）。
# ネタ帳「インドの裁判所が開発会社に通知を出した」を広げた。
# 裏取り（2つ以上の出典で照合）：
#   グジャラート高裁の公益訴訟（申立人 Alay Anil Dave、弁護人 Nachiket Dave、父は最高裁判事 Anil Dave）：LiveLaw 2016-09-07、BloombergQuint、The Quint、DNA
#   タマゴが菜食の宗教への冒涜、プライバシー、歩き回る危険、子ども、CIA の地図作り：BloombergQuint、The Hacker News、LiveLaw
#   2016-09-07 首席判事 R.スバーシュ・レッディ、V.M.パンチョリ判事が中央政府・州政府・ナイアンティックに通知、期限 10月5日：DeshGujarat、One Law Street、Bar and Bench、LiveLaw 2016-09-23
#   2016-09-14 サンジャイ・チョウダリの2つ目の訴え（全面禁止か公園だけ）、まとめて審理：DeshGujarat（PTI）、Legally India
#   2016-09-23 プレイヤーの参加の申し立て（ヒンドゥー教徒とジャイナ教徒を含む、仮想のタマゴ、寺院に入らない、神像は出ない、未配信で画面写真は当てにならない、作り話の出来事）：LiveLaw、Legally India
#   マドラス高裁 2016-08-19 法学生の訴えを「宣伝のための訴訟」として退けた（首席判事 S.K.カウル）：LiveLaw、The News Minute
#   ムンバイ警察の注意（2016年7月）：DeshGujarat、Business Insider India
#   パリタナ 2014-08-14 肉・魚・タマゴの販売と食肉処理を禁止（僧約200人の断食）：The News Minute 2014-10-12、Wikipedia
#   インドの食品表示で、タマゴ入りは非菜食の茶色の印：FSSAI の表示の規則、BWC India
#   キーホールに CIA の投資部門 In-Q-Tel が出資（ジョン・ハンケが創業、のちのグーグルアース）：In-Q-Tel、Wikipedia
#   アウシュビッツ博物館、ホロコースト記念博物館、アーリントン国立墓地（2016-07-12ごろ）：Christian Science Monitor、Global News
#   広島市 平和記念公園の約10か所、8月6日まで、長崎も同じ週：SoraNews24 2016-07-29、Global News 2016-08-08
#   タイ NBTC 王宮・寺院・病院、国民投票の投票所：VOA（AP）2016-08-08、Business Standard（PTI）2016-08-10
#   2016-12-14 インドで正式配信、リライアンス・ジオ、約3000か所がポケストップとジム、通信料なし：ポケモンGO公式、Business Standard、GSMArena
#   高裁の最終的な判断を伝えた報道は見つからなかった（台本と概要欄にそう書く）
# 宗教が関わる題材なので、訴えた側と遊ぶ側の両方の言い分を出し、どちらも笑わない。
L = []
def S(w, face, t, img=None, **kw):
    d = {"w": w, "face": face, "t": t}
    if img: d["img"] = img
    d.update(kw); L.append(d)
def T(sub, t, sec=None, **kw):
    L.append({"type": "title", "sub": sub, "t": t, **({"sec": sec} if sec else {}), **kw})
C = lambda f: "commons:" + f

# インド（2026-12-10 に内蔵ブラウザのコモンズのタブで実在と中身を確かめた）
GHC1 = C("Gujarat-High-Court.jpg")
GHC2 = C("Gujarathighcourt1.jpg")
GHC3 = C("AHMEDABAD HIGHCOURT yohaan.jpg")
GHC4 = C("Gujarat High court.JPG")
GHC5 = C("Gujarat High Court(1).JPG")
MADRAS1 = C("Madras High Court - panoramio.jpg")
MADRAS2 = C("Madras High Court-2-North fort road-chennai-India.jpg")
MADRAS3 = C("Madras High Court, Chennai.jpg")
SCI1 = C("Supreme Court of India 01.jpg")
SCI2 = C("Supreme Court of India front view 06.jpg")
SCI3 = C("Supreme Court of India, inside buildings 02.jpg")
PALI1 = C("Palitana temples 05.jpg")
PALI2 = C("Palitana temples 16.jpg")
PALI3 = C("Palitana, Shatrunjaya, dholis, pilgrims, and steps (9825131513).jpg")
PALI4 = C("Palitana, Shatrunjaya, Adishwar Temple (9717821147).jpg")
PALI5 = C("Shatrunjaya 05.jpg")
PALI6 = C("Palitana temples 08.jpg")
HUT1 = C("Hutheesing Jain Temple facade.jpg")
HUT2 = C("Hutheesing Jain Temple 3.JPG")
HUT3 = C("Hutheesing Jain Temple, Ahmedabad 9.jpg")
HUT4 = C("Hutheesing Temple Ahmedabad.JPG")
AJIT = C("Sculptures on the pillar of the Ajitnath Jain Temple, Ahmedabad, Gujarat.jpg")
JAMA1 = C("Jama Masjid, Ahmedabad 01.jpg")
JAMA2 = C("Jama Masjid, Ahmedabad 06.jpg")
AKSH = C("Akshardham Gandhinagar Gujarat.jpg")
AHM_SKY = C("Ahmedabad skyline from Patang hotel.jpg")
AHM_ST = C("Street of Ahmedabad, Central Gujarat, India (2008).jpg")
AHM_RIV = C("Sabarmati Riverfront in evening.jpg")
AHM_RIV2 = C("Sabarmati riverfront.jpg")
AHM_STA = C("Ahmedabad-Ahmedabad Junction.jpg")
RICK = C("Auto-rickshaw in Mumbai 2009-09-26.jpg")
BANDRA = C("Mumbai 03-2016 106 Bandra station surroundings.jpg")
MPOLICE = C("Office of the Commissioner of Police in Mumbai.jpg")
MPCAR = C("Mumbai Police Mahindra Bolero Patrol Car.jpg")
CHENNAI = C("Chennai-Skyline-from-Mount.jpg")
DELHI = C("India Gate 1 (New Delhi).jpg")
JAIN_MONK = C("Sthanakvasi Jain Monk.jpg")
EGG1 = C("Boiled Egg - Crossection.jpg")
EGG2 = C("Hard boiled egg 2.jpg")
FSSAI = C("Current FSSAI Veg and Non-veg Labels.svg")
APK = C("APK icon.svg")
JIO = C("Reliance Jio Logo (October 2015).svg")
MAP_IN = C("India-locator-map-blank.svg")
MAP_GJ = C("Gujarat in India (disputed hatched).svg")
MAP_TN = C("Tamil Nadu in India (disputed hatched).svg")
MAP_MH = C("Maharashtra in India (disputed hatched).svg")
MAP_TH = C("Thailand location map.svg")
GAVEL = C("Wooden gavel 20170417.jpg")
CIA = C("Aerial view of CIA headquarters, Langley, Virginia 14762v.jpg")
GMAPS = C("Google Maps Logo 2020.svg")
GEARTH = C("Google Earth logo 2013.svg")
# 世界の聖地
AUSCH = C("Arbeit Mach Frei gate Auschwitz 2012.jpg")
USHMM = C("United States Holocaust Memorial Museum-1.jpg")
ARL = C("Arlington National Cemetery - panoramio.jpg")
HIRO1 = C("Hiroshima Peace Memorial Park cenotaph.jpg")
HIRO2 = C("Peace Memorial Park and Cenotaph, Hiroshima, South view 20190417 1.jpg")
HIRO3 = C("Children's Peace Monument - Hiroshima - Japan - Sarah Stierch.jpg")
NAGA = C("20190202 Nagasaki Peace Park Monument of Peace.jpg")
BKK1 = C("Grand Palace Bangkok 1.jpg")
BKK2 = C("Temple of the Emerald Buddha.jpg")
NBTC = C("NBTC Radio Tower.jpg")
TH_REF = C("Thai referendum 2016-en.svg")
# ポケモンGO（前の回で中身を確かめたもの）
GO_LOGO = C("Pokémon GO logo.svg")
FEVER1 = C("Pokémon GO Fever in Japan (28387761771).jpg")
FEVER2 = C("Pokémon GO Fever in Japan (28387760821).jpg")
FEVER3 = C("Pokémon GO Fever in Japan (27850245443).jpg")
FEVER5 = C("Pokémon GO Fever in Japan (28387760021).jpg")
FEVER6 = C("Pokémon GO Fever in Japan (27850244983).jpg")
STOP1 = C("Pokestop bern 1.jpg")
STOP2 = C("Pokestop bern 2.jpg")
STOP3 = C("Pokestop bern 3.jpg")
STOP5 = C("Pokestop bern 5.jpg")
BERLIN = C("Berliner Stadtbibliothek Pokestop (28822923555).jpg")
GOPLUS = C("Pokémon Go Plus.jpg")
SETAGAYA = C("Pokemon Go Setagaya Park Tokio.jpg")
CENTRAL = C("Pokémon Go Players in Central Park (28355534986).jpg")
MEXICO = C("Pokemon GO players in México City.jpg")
GRONINGEN = C("Pokemon Go Trainers Groningen (28980332695).jpg")
PLAYER = C("Pokemon Go Player (28492023276).jpg")
NOTRES = C("Pokemon Go sign, no trespassing.jpg")
LONDON = C("Pokémon GO - London Massive Lure Party - July 23, 2016 01.jpg")
GOFEST = C("Pokemon go fest.jpg")
HANKE = C("John Hanke by Gage Skidmore.jpg")
HANNOVER = C("Callinstraße Ecke Hahnenstraße in Hannover, Pokémon Go-Spielende.jpg")
SMART = C("Smartphone Use.jpg")
HANDPH = C("Hand-smartphone-technology-calling.jpg")
BLACKPH = C("Black smartphone in hand (Unsplash).jpg")
S7 = C("Samsung Galaxy S7 and S7 Edge.png")
INGRESS = C("Ingress Logo vector.svg")
YOKOHAMA = C("Pokémon Go players gathering at Mr.Mime spawn point in Pokémon GO PARK (Yokohama, 2017).jpg")

REL_NOTICE = ("rel:H=" + C("Legal Gavel (27571702173).jpg") + "|グジャラート高裁@0.2,0.5;N=" + GO_LOGO + "|ナイアンティック@0.8,0.25;G=" + C("India Gate in New Delhi 03-2016.jpg") + "|国と州の政府@0.8,0.75;"
              "H>N:言い分を出して;H>G:言い分を出して")
ROW_PIL = "row:" + PLAYER + "|損をしていない人でも>" + SCI3 + "|世の中のために訴える"
ROW_KEY = "row:" + HANKE + "|ジョン・ハンケ（ナイアンティックの社長）>" + GEARTH + "|作った地図はグーグルアースに"

# ---- つかみ ----
S("m", "normal", "ポケモンGOのタマゴは、寺院を汚す。\nそう訴えられた裁判が、\nインドにあるの。", HUT1,
  sec="ポケモン雑学採掘場", label="ジャイナ教の寺院（インド）")
S("z", "surprise", "タマゴって、歩くとかえる、\nあのタマゴなのだ？", "art:175", label="タマゴから生まれるトゲピー")
S("m", "normal", "そうよ。しかも訴えたのは、\nインドの最高裁判所の\n判事の息子だったの。", SCI1, label="インドの最高裁判所", ans=True)
S("z", "shock", "ゲームのタマゴで、\nそんな人が出てきたのだ！？", GHC1, label="グジャラート高等裁判所",
  big="寺院にタマゴ", bf="mincho")
S("m", "think", "宗教が関わる話だから、今日は、\nどちらの側も笑わずに行くわね。", JAMA1, label="モスク（インドのアーメダバード）")
L.append({"type": "op", "w": "m", "t": "ポケモンの深い雑学を掘り出す、\nポケモン雑学採掘場。",
          "say": "ポケモンの深い雑学を掘り出す、ポケモン雑学さいくつじょう。"})

# ---- 導入 ----
S("z", "happy", "めたん、今日はここまで歩いて、\nタマゴを2つかえしたのだ。", FEVER5,
  sec="導入　歩いてかえすタマゴ", label="歩きながら遊ぶ人たち")
S("m", "normal", "ポケモンGOのタマゴは、ポケストップで\n手に入れて、決まった距離を歩くと\nかえるのよね。", STOP2, label="ポケストップ（スイスのベルン）")
S("z", "happy", "タマゴがかえる瞬間は、\n何が出るか、どきどきするのだ。", "art:133", label="何が出るか")
S("z", "normal", "最初は2キロ、5キロ、10キロだったのだ。\n10キロは、なかなかかえらないのだ。", GOPLUS, label="歩いた距離でかえる")
S("m", "normal", "そのポケストップは、町の目印に\n置かれているわ。お寺や神社、\n教会にもあるの。", BERLIN, label="町の目印がポケストップに")
S("z", "think", "お寺でタマゴをもらうのが、\nだめだったのだ？", "art:102", label="お寺でタマゴ？")
S("m", "normal", "そこが、今日の入り口よ。\nインドの裁判の記録と報道から、\n何が争われたのかを掘るわ。", GHC3, label="グジャラート高等裁判所")
T("本日の採掘", "ポケモンGOのタマゴは、なぜインドの裁判所に持ち込まれたのか？", font="mincho")

# ---- 第一層 ----
T("第一層", "まだ配信されていない国", sec="第一層　まだ配信されていない国", font="deco",
  x={"head": "インドの高裁が\nポケモンGOの訴えを\n「宣伝のための訴訟」と退けた", "img": [MADRAS1], "bubble": "宣伝なのだ？", "who": "z",
     "post": "2016年8月、インドのマドラス高等裁判所は、ポケモンGOを配るサイトを全国で止めるよう求めた法学部の学生の訴えを退けました。世の中のための訴え「公益訴訟」をもじって、判事が付けた呼び名は「宣伝のための訴訟」。このときインドでは、ポケモンGOはまだ正式に配信されていませんでした。"})
S("m", "normal", "2016年の7月、ポケモンGOは、\nアメリカや日本で配信されたわ。", FEVER1, label="2016年7月　日本で配信")
S("m", "normal", "でもインドでは、この年の12月まで、\n正式には配信されていなかったの。", MAP_IN, label="インド")
S("z", "surprise", "じゃあ、インドの人は\n遊べなかったのだ？", DELHI, label="インドの首都デリー")
S("m", "normal", "アプリのファイルをネットから\n直接入れて、遊ぶ人がいたの。\n正式なお店を通らない入れ方よ。", APK, label="アプリのファイル（APK）")
S("z", "think", "お店を通さなくて、\n大丈夫なのだ？", C("Playing Pokémon Go on a bench.jpg"), label="お店を通さない入れ方")
S("m", "normal", "危ないわ。この夏には、ポケモンGOの\nふりをして、スマホを乗っ取る\n偽のアプリまで見つかっていたの。", C("App-augmented-reality-game-gps-163042.jpg"), label="ポケモンGOのふりをした偽アプリ")
S("m", "normal", "7月の終わりには、ムンバイの警察が、\n道路で遊ぶ人に注意を出したわ。", MPOLICE, label="ムンバイの警察")
S("m", "normal", "警察の言葉は、\n「人生はゲームじゃない。\nとくに道路の上では」。", RICK, label="ムンバイの道路")
S("z", "think", "配信されていないのに、\nもう注意されていたのだ。", MEXICO, label="世界じゅうで遊ばれていた")
S("m", "normal", "そして裁判所にも、ポケモンGOを\n止めてほしいという訴えが、\n次々に出たの。", GAVEL, label="裁判所への訴え")
S("m", "normal", "最初は、南のタミル・ナードゥ州。\nチェンナイにある、\nマドラス高等裁判所よ。", "row:" + MAP_TN + "|タミル・ナードゥ州>" + MADRAS1 + "|マドラス高等裁判所")
S("m", "normal", "インドには、自分が損をしていなくても、\n世の中のために起こせる、\n公益訴訟という仕組みがあるの。", ROW_PIL)
S("m", "normal", "法学部の学生が、この仕組みで、\nゲームを配るサイトを全国で\n止めるよう求めたわ。", CHENNAI, label="チェンナイ（インドの南）")
S("z", "normal", "全国で止めるなんて、\nずいぶん大きく出たのだ。", C("Pokémon GO - London Massive Lure Party - July 23, 2016 12.jpg"), label="全国で止める？")
S("m", "normal", "2016年8月19日、裁判所は、\nこの訴えを退けたの。", MADRAS2, label="マドラス高裁（2016年8月19日）", ans=True)
S("m", "normal", "判事は、公益訴訟の名前をもじって、\nこれは「宣伝のための訴訟」だと\n書いたのよ。", MADRAS3, label="「宣伝のための訴訟」")
S("m", "normal", "法律の仕事で名を上げるなら、\nポケモンGOを止めるより、\nもっとよい方法があるはずだとも\n書いたわ。", C("Madras High Court-3-North fort road-chennai-India.jpg"), label="判事の言葉")
S("z", "think", "名前を売るための訴えだと、\n言われたのだ……。", "art:54", label="きびしい言葉")
S("m", "normal", "でも、話はここで終わらなかったわ。\n西のグジャラート州の高裁に、\nもっと変わった訴えが出たの。", MAP_GJ, label="グジャラート州")

# ---- 第二層 ----
T("第二層", "寺院のタマゴ", sec="第二層　寺院のタマゴ", font="mincho",
  x={"head": "ポケモンGOのタマゴは\n寺院への冒涜だと\n最高裁判事の息子が訴えた", "img": [HUT2], "bubble": "タマゴがだめなのだ？", "who": "z",
     "post": "2016年9月、インドのグジャラート高等裁判所に、ポケモンGOの全国での禁止を求める訴えが出ました。訴えたのは、当時の最高裁判事の息子。理由のひとつは、ヒンドゥー教やジャイナ教の寺院のポケストップでタマゴが出ること。菜食を大事にする宗教への冒涜だという主張でした。"})
S("m", "normal", "2016年の9月。グジャラート高裁に\n出された訴えは、ポケモンGOを\n全国で禁止するよう求めていたわ。", GHC4, label="グジャラート高裁（アーメダバード）")
S("m", "normal", "訴えたのは、アライ・デイブさん。\n法廷で話したのは、兄弟で弁護士の\nナチケット・デイブさんよ。", GHC5, label="訴えた兄弟")
S("m", "normal", "2人の父親は、当時インドの\n最高裁判所の判事だった、\nアニル・デイブさんだと報じられたわ。", SCI2, label="インドの最高裁判所")
S("z", "surprise", "判事の息子が、\nポケモンGOを訴えたのだ……。", "art:25", label="判事の息子が訴えた")
S("m", "normal", "訴えの中で、いちばん目を引いたのが、\nタマゴの話よ。", EGG1, label="タマゴ")
S("m", "normal", "ポケストップが、ヒンドゥー教や\nジャイナ教の寺院にあって、\nそこでタマゴが出てくる。", AKSH, label="ヒンドゥー教の寺院（グジャラート州）")
S("m", "normal", "それは、菜食を大事にする宗教への\n冒涜だと訴えたのよ。", PALI1, label="ジャイナ教の寺院", ans=True)
S("z", "think", "タマゴって、\nお肉じゃないのだ？", EGG2, label="タマゴはお肉？")
S("m", "normal", "インドは、肉を食べない人がとても多い\n国よ。アメリカの調査では、\n大人の約4割が菜食だと答えたわ。", C("Market place in Old Ahmedabad City.JPG"), label="インドの大人の約4割が菜食")
S("m", "normal", "インドの食品の表示では、\nタマゴの入った物は、肉と同じ\n茶色の印になるの。", FSSAI, label="緑＝菜食　茶色＝非菜食")
S("z", "surprise", "タマゴは、お肉の\n仲間なのだ！？", "art:113", label="タマゴは非菜食")
S("m", "normal", "とくにジャイナ教は、生き物を\n傷つけないことを、何より大切にする\n宗教よ。", JAIN_MONK, label="ジャイナ教の僧")
S("m", "normal", "ジャイナ教の人の多くは、肉や魚だけ\nでなく、タマゴも食べないの。", C("Girnar Jain temple - Neminath temple.jpg"), label="タマゴも食べない")
S("m", "normal", "グジャラート州には、ジャイナ教の\n聖地、パリタナがあるわ。\n山の上に、数百の寺院が並ぶの。", PALI5, label="パリタナ（グジャラート州）")
S("m", "normal", "2014年、そのパリタナの町では、\n肉や魚、タマゴを売ることが\n禁じられたの。", PALI3, label="2014年に販売を禁止")
S("m", "normal", "約200人の僧が断食をして、\n菜食の町にするよう求めたのが\nきっかけと報じられたわ。", PALI4, label="僧たちの断食")
S("z", "surprise", "町ごと、タマゴを\n売っちゃだめになったのだ！？", PALI2, label="町ごと禁止")
S("m", "normal", "そういう土地の寺院に、\nゲームのタマゴが出る。それが\n許せないという訴えだったのね。", HUT2, label="ジャイナ教の寺院（アーメダバード）")
S("m", "normal", "ほかにも、プライバシーの侵害、\n歩き回る危険、子どもへの影響が\n挙げられていたわ。", FEVER6, label="ほかの理由")
S("m", "normal", "訴えには、ナイアンティックが、\nヒンドゥー教の存在の根っこを\n打っているとまで書かれていたわ。", C("Hutheesing Jain Temple Jharokhas.jpg"), label="訴えの強い言葉")
S("m", "normal", "そして、こんな主張まであった。\nこのゲームは、CIAの地図作りに\n使われている。", CIA, label="CIA（アメリカの情報機関）")
S("z", "shock", "CIAまで出てきたのだ！？", GMAPS, label="グーグルマップにない場所？")
S("m", "normal", "グーグルマップにない場所を、\nプレイヤーに歩かせて調べているという\n話よ。", HANNOVER, label="歩かせて調べる？")
S("m", "normal", "これは当時、ネットで広まっていた\nうわさなの。確かめられた話では\nないわ。", BLACKPH, label="ネットのうわさ")
S("m", "normal", "ナイアンティックの社長が、昔作った\n地図の会社に、CIAの投資部門が\nお金を出していたのが、もとなの。", ROW_KEY)
S("z", "think", "うわさを、そのまま\n裁判所に出したのだ……。", "art:201", label="うわさが訴えに")

# ---- 第三層 ----
T("第三層", "高裁の通知", sec="第三層　高裁の通知", font="reggae",
  x={"head": "インドの高裁が\nポケモンGOの運営に\n「言い分を出して」と通知", "img": [GHC2], "bubble": "受け付けたのだ", "who": "z",
     "post": "2016年9月7日、インドのグジャラート高等裁判所は、ポケモンGOの禁止を求める訴えを受け、国と州の政府、ナイアンティックに通知を出しました。期限は10月5日。1週間後には、安全を理由に「全面禁止か、公園の中だけに」と求める2つ目の訴えも出ました。"})
S("m", "normal", "2016年9月7日。グジャラート高裁は、\nこの訴えを受け付けて、\n通知を出したわ。", GHC2, label="2016年9月7日")
S("m", "normal", "法廷は、首席判事の\nスバーシュ・レッディさんと、\nパンチョリ判事の2人よ。", C("Pol houses of Ahmedabad 1.jpg"), label="高裁のある町アーメダバード")
S("z", "think", "首席判事って、\nえらい人なのだ？", C("Gujarat High Court(2).JPG"), label="首席判事")
S("m", "normal", "その高裁でいちばん上の判事よ。\n公益訴訟は、首席判事の法廷で\n扱われることが多いの。", C("The Old city of Ahmedabad 1.jpg"), label="アーメダバードの旧市街")
S("m", "normal", "通知というのは、訴えられた側に、\n言い分を出しなさいと伝えるもの。\n禁止の命令ではないの。", REL_NOTICE)
S("m", "normal", "相手は、インドの国の政府、\nグジャラート州の政府、それと\nポケモンGOを作ったナイアンティック。", LONDON, label="通知を受けた3者")
S("m", "normal", "答えの期限は、\n10月5日だったわ。", AHM_RIV, label="期限は10月5日")
S("z", "think", "訴えを、ちゃんと\n受け付けたのだ……。", AHM_ST, label="アーメダバードの町")
S("m", "normal", "その1週間後。同じ高裁に、\nもう1つの訴えが出たの。", AHM_SKY, label="2016年9月14日")
S("m", "normal", "こちらは、遊ぶ人の安全が理由。\nダウンロードを全部禁止するか、\n公園の中だけで遊ぶようにと求めたわ。", SETAGAYA, label="公園の中だけで？")
S("z", "normal", "公園だけなら、\n安全かもしれないのだ。", CENTRAL, label="公園で遊ぶ人たち（ニューヨーク）")
S("m", "normal", "高裁は、こちらにも通知を出して、\n2つの訴えを、まとめて\n審理することにしたわ。", AHM_STA, label="2つの訴えをまとめて")

# ---- 第四層 ----
T("第四層", "プレイヤーの反論", sec="第四層　プレイヤーの反論", font="dot",
  x={"head": "ポケモンGOの裁判で\nプレイヤーが反論\n「タマゴはゲームの中だけ」", "img": [GRONINGEN], "bubble": "言い返したのだ！", "who": "z",
     "post": "インドでポケモンGOの禁止を求める訴えに、2016年9月23日、プレイヤーたちが当事者に加えてほしいと申し立てました。中にはヒンドゥー教徒もジャイナ教徒も。言い分は、タマゴはゲームの中だけのもの、寺院に入る必要はない、そして未配信の国の画面の写真は証拠として当てにならない、でした。"})
S("m", "normal", "9月23日。この裁判に、\nプレイヤーの側からも、\n申し立てが出たの。", FEVER2, label="2016年9月23日")
S("m", "normal", "ゲームを遊ぶ人たちが、自分たちも\n当事者に加えてほしいと、\n高裁に求めたのよ。", GRONINGEN, label="プレイヤーたち")
S("m", "normal", "その中には、ヒンドゥー教の人も、\nジャイナ教の人もいたわ。", AJIT, label="同じ宗教の人も")
S("z", "think", "ゲームの会社ではなくて、\nプレイヤーが言い返したのだ？", C("Pokémon Go players in Anchorage, Alaska.jpg"), label="プレイヤーが言い返した")
S("z", "surprise", "同じ宗教の人が、\n反対側に立ったのだ。", "art:440", label="反対側に立った")
S("m", "normal", "1つ目の言い分は、タマゴは\nゲームの中だけの、\n形のないタマゴだということ。", "art:242", label="ゲームの中のタマゴ", ans=True)
S("m", "normal", "かえって出てくるのも、本物の\n生き物ではなく、ポケモンよ。", "art:172", label="タマゴからかえるピチュー")
S("m", "normal", "2つ目は、タマゴを受け取るのに、\n寺院の中に入らなくていいこと。\nゲームには、神の像も出てこない。", STOP3, label="近くを通るだけで回せる")
S("z", "think", "たしかに、近くを\n通るだけで回せるのだ。", STOP5, label="ポケストップ")
S("m", "normal", "3つ目が、鋭かったわ。ポケモンGOは、\nまだインドで正式には\n配信されていない。", HUT4, label="まだ正式に配信されていない")
S("m", "normal", "だから、訴えに付けられた\nゲームの画面の写真は、証拠として\n当てにならないと言ったの。", SMART, label="画面の写真は証拠になる？", ans=True)
S("z", "surprise", "配信されていないのを、\n逆に使ったのだ！", HANDPH, label="未配信を逆に使った",
  big="証拠にならない", bf="reggae")
S("m", "normal", "訴えに書かれた出来事には、\n作り話も混じっていると、\n資料を付けて反論したわ。", S7, label="作り話も混じっている")
S("m", "normal", "さらに、歩くことで、体にも\n人づきあいにもいいと、\n医者や学者の声も集めたの。", GOFEST, label="歩くゲームのよいところ")
S("z", "happy", "ボクも、タマゴのために、\nいっぱい歩いたのだ。", YOKOHAMA, label="タマゴのために歩く")

# ---- 第五層 ----
T("第五層", "聖地とポケストップ", sec="第五層　聖地とポケストップ", font="fude",
  x={"head": "広島市の依頼で\n平和記念公園から\nポケストップが消えた", "img": [HIRO1], "bubble": "日本でもなのだ", "who": "z",
     "post": "2016年7月、広島市はナイアンティックに、平和記念公園の約10か所のポケストップとジムを、原爆の日の8月6日までに外すよう求めました。長崎の平和公園も同じ週に依頼。アウシュビッツの博物館、ワシントンのホロコースト記念博物館も「遊ぶ場所ではない」と呼びかけました。"})
S("m", "normal", "祈りの場所とポケモンGOが\nぶつかったのは、インドだけでは\nないわ。", NOTRES, label="ここは遊ぶ場所？")
S("m", "normal", "2016年7月、ポーランドの\nアウシュビッツの博物館は、\n敷地のポケモンを外すよう求めたの。", AUSCH, label="アウシュビッツ・ビルケナウ博物館")
S("m", "normal", "第二次世界大戦の、\n強制収容所の跡よ。", C("The arbeit macht frei gate in Auschwitz I.jpg"), label="強制収容所の跡（ポーランド）")
S("m", "normal", "同じころ、アメリカのホロコースト\n記念博物館と、アーリントン国立墓地も、\nふさわしくないと呼びかけたわ。", "row:" + USHMM + "|ホロコースト記念博物館;" + ARL + "|アーリントン国立墓地")
S("z", "sad", "そういう場所で、\nポケモンを探すのは、\nちがうのだ。", C("United States Holocaust Memorial Museum-2.jpg"), label="ふさわしくない")
S("m", "normal", "日本もよ。広島市は、平和記念公園の\nポケストップとジム、約10か所を\n外すよう求めたの。", HIRO1, label="広島平和記念公園の慰霊碑")
S("m", "normal", "近くには、原爆の子の像もあるわ。\n期限は、原爆の日の8月6日。", HIRO3, label="原爆の子の像")
S("m", "normal", "公園のまわりには、店の多い通りも\nあって、祈りに来る人ばかりでは\nないのが心配だと伝えられたわ。", C("Atomic Bomb Dome, Hiroshima, South view 20190417 1.jpg"), label="祈りに来る人ばかりではない")
S("m", "normal", "8月の初めには、公園から\n消えていたと報じられたわ。", HIRO2, label="公園から消えた", ans=True)
S("m", "normal", "長崎の平和公園も、同じ週に、\n外すよう求めていたの。", NAGA, label="長崎の平和公園")
S("m", "normal", "8月にポケモンGOが始まったタイでは、\n王宮や仏教の寺院、病院で\n遊べないようにする方針が出たわ。", "row:" + MAP_TH + "|タイ>" + BKK1 + "|王宮（バンコク）")
S("m", "normal", "通信を受け持つ役所が、\n現地の会社と話し合って、\n外す場所を決めると報じられたの。", NBTC, label="タイの通信の役所")
S("m", "normal", "文化を受け持つ役所も、古い遺跡に\n人が押し寄せて、傷まないかを\n心配したの。", C("Wat Phra Kaew by Ninara TSP edit crop.jpg"), label="古い遺跡を守る")
S("m", "normal", "憲法の国民投票の日には、\n投票所に入らないようにという\n呼びかけまであったわ。", TH_REF, label="2016年8月7日の国民投票")
S("z", "think", "どの国も、ゲームを止めるより、\n場所を外してもらったのだ。", BKK2, label="場所を外す")
S("m", "normal", "そうね。でもインドの訴えは、\n場所を外すのではなく、ゲームを\nまるごと禁止するよう求めていたの。", C("Gujarat High Court(3).JPG"), label="ゲームをまるごと禁止？")

# ---- 最深層 ----
T("最深層", "訴えの行方", sec="最深層　訴えの行方", font="potta",
  x={"head": "禁止を訴えられた3か月後\nインドのポケモンGOは\n店がポケストップに", "img": [JIO], "bubble": "3000か所なのだ", "who": "z",
     "post": "インドでポケモンGOの禁止を求める訴えが出た3か月後の2016年12月14日、ポケモンGOはインドで正式に配信されました。組んだのは通信会社リライアンス・ジオで、ジオの店など約3000か所がポケストップとジムに。タマゴで訴えられた国で、町の店がタマゴを配る場所になりました。"})
S("m", "normal", "では、グジャラート高裁は、\n最後にどう判断したのか。", C("Gujarat Montage.jpg"), label="高裁の判断は？")
S("m", "normal", "インドの報道を探したけれど、\n判決や取り下げを伝えた記事は、\n見つからなかったわ。", C("Indian Newspapers.jpg"), label="判決を伝える記事は見つからない")
S("z", "think", "結末は、\nわからないままなのだ？", "art:200", label="結末は？")
S("m", "normal", "でも、ゲームが禁止されなかった\nことは、はっきりしているの。", C("Pokémon GO Fever in Japan (27850246023).jpg"), label="禁止はされなかった", ans=True)
S("m", "normal", "2016年12月14日。ポケモンGOは、\nインドで正式に配信されたわ。", C("Pokémon Go (29066282615).jpg"), label="2016年12月14日　正式配信")
S("z", "surprise", "日本より、\nずいぶん遅かったのだ。", FEVER3, label="日本は2016年7月22日")
S("m", "normal", "日本の配信から、\n5か月近くあとのことよ。\nそのあいだに、裁判が起きていたの。", C("Pokémon GO Fever in Japan (27850241813).jpg"), label="5か月近くあと")
S("m", "normal", "組んだのは、インドの通信会社\nリライアンス・ジオ。", JIO, label="リライアンス・ジオ")
S("m", "normal", "ジオのお店など、約3000か所が、\nポケストップとジムになったの。", BANDRA, label="インドの町（ムンバイ）",
  big="約3000か所", bf="potta")
S("z", "surprise", "お店が、まるごと\nポケストップになったのだ！？", C("Rickshaw crowd on the streets of Mumbai.jpg"), label="町のお店がポケストップに")
S("m", "normal", "ジオのSIMを使う人は、しばらくの間、\n通信料なしで遊べたわ。", C("Pokémon Go (50536008267).jpg"), label="通信料なしで遊べた")
S("m", "normal", "タマゴで訴えられた国で、\n3か月後には、町のお店が\nタマゴを配る場所になったのよ。", AHM_RIV2, label="3か月後", ans="idea")
S("z", "think", "寺院のタマゴは、\nどうなったのだ？", HUT3, label="寺院のタマゴは？")
S("m", "normal", "それは、記録では確かめられないわ。\nでも、訴えた側の思いも、\n遊ぶ側の言い分も、どちらもわかるわね。", JAMA2, label="どちらの言い分も")

# ---- まとめ ----
S("m", "think", "今日の話をまとめると、ポケモンGOの\nタマゴは、インドで宗教の問題として\n裁判所に持ち込まれた。", PALI6, label="今日のまとめ", sec="まとめ")
S("m", "normal", "ぶつかったのは、信じる人にとって\n大事な場所と、ゲームの中だけの\nタマゴだったわ。", C("Bhadreshwar Jain Temple 01.jpg"), label="大事な場所とゲーム")
S("m", "normal", "世界の多くの場所では、ゲームを止めず、\nポケストップを外すことで、\n折り合いをつけてきたの。", STOP1, label="ポケストップを外して折り合う")
S("z", "normal", "ボクも、お寺のポケストップは、\n静かに回すのだ。", C("Photo of Pokémon Go PokéStop at San José Library in San José, California.jpg"), label="静かに回す")
S("m", "normal", "お参りする人の邪魔だけは、\nしないようにしましょうね。", C("Interior of a Jain Temple in Limbodara, Gujarat.jpg"), label="お参りする人の邪魔をしない")
S("z", "normal", "今日の採掘はここまでなのだ。\nチャンネル登録も、よろしくなのだ。", "art:468", label="今日の採掘はここまで")
L.append({"type": "ed"})

SAY = {"日本もよ": "にほんもよ"}
KANA = {
    "訴えたのは、アライ": "ウッタ'エタノワ、アラ'イ/デ'イブサン、ホオテエデ'/ハナ'シタノワ、キョ'オダイデ/ベンゴ'シノ/ナチ'ケット/デ'イブサンヨ",
    "2人の父親は": "フタリ'ノ/チチオヤワ'、ト'オジ/イ'ンドノ/サイコオサイバンショ'ノ/ハ'ンジダッタ、ア'ニル/デ'イブサンダト/ホオジラレタ'ワ",
    "組んだのは、インドの通信会社": "ク'ンダノワ、イ'ンドノ/ツウシンガイシャ'、リラ'イアンス/ジ'オ",
    "最初は、南のタミル": "サイショワ'、ミナミノ'/タミルナアドゥ'シュウ、チェ'ンナイニ/ア'ル、マ'ドラス/コオトオサイバンショ'ヨ",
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
    "no": 30,
    "title": "ポケモンGOのタマゴは寺院を汚すと、インドの最高裁判事の息子が訴えた。",
    "neta": "インドの裁判所が開発会社に通知を出した",
    "thumb": {"layout": "v2", "pre": "ポケモンGOのタマゴで", "big": ["寺院を", "汚す？"], "hl": 1, "hl_color": "red",
              "fonts": ["mincho", "potta"], "pre_font": "maru", "pre_size": 58, "back": PALI2,
              "photo": HUT2, "photo_label": "インドの寺院", "chara": None, "big_w": 600,
              "sticker": {"img": "art:175", "h": 260, "x": 470, "y": 420}},
    "lines": L,
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(script, open(os.path.join(here, "script.json"), "w"), ensure_ascii=False, indent=1)
n = sum(len(l.get("t", "").replace("\n", "")) for l in L)
print(len(L), "行", n, "字")
from collections import Counter
c = Counter(l.get("img") for l in L if l.get("img"))
print("重なり", [k for k, v in c.items() if v > 1])
for l in L:
    for s in l.get("t", "").split("\n"):
        if len(s) > 26: print("長い", s)
    if l.get("big") and ("logo" in l.get("img","").lower() or ".svg" in l.get("img","")): print("bigがロゴ", l["t"][:10])
