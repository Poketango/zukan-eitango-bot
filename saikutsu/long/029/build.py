import json, os
# 第029回 台本（ポケモンGOの死亡事故のあと、ながら運転の反則金は3倍になった。）
# 2026-12-09 定期作業で作成。12/1〜12/14 公開分は「事件・裁判・禁止・処分」の題材の実験（SNS実験記録）。
# ネタ帳「配信から約1か月で日本の事故は79件目に」（ポケモンGO）を広げた。
# 裏取り（2つ以上の出典で照合）：
#   配信から1か月で事故79件・人身22件・摘発1140件・約95%が画面の注視（産経・読売の報道、Tokyo Reporter、Japan Times 2016-08-25）
#   徳島市の事故 2016-08-23（39歳の農業の男性、72歳の女性が死亡・60歳が重傷、国内で初めての死亡事故、最初は時計を見ていたと説明）：GameBusiness 2016-08-24、Japan Times 2016-08-25
#   徳島地裁 2016-10-31 禁錮1年2月の実刑（求刑1年8月）：GameBusiness 2016-10-31、Japan Times 2016-10-31、弁護士ドットコム
#   一宮市の事故 2016-10-26 と 名古屋地裁一宮支部 2017-03-08 禁錮3年（求刑4年）：判決文の原本（courts.go.jp、hanrei-pdf-86589）、Japan Times 2017-03-09、Japan Today
#     父親「軽すぎる」：Japan Times、Japan Today
#   春日井市の事故 2016-08-11、名古屋地裁 禁錮2年6月、名古屋高裁 2017-09-26 控訴棄却：判決文の原本（hanrei-pdf-87140）、Japan Times 2017-05-12、SoraNews24
#   Faccio・McConnell "Death by Pokémon GO"（ティピカヌー郡、148日、増えた事故286件・ポケストップ100m以内134件・けが31人・死者2人・
#     郡で520万〜2550万ドル・全米に当てはめて20億〜73億ドル）：NBER w24308、SSRN、Purdue Research、Krannert、Vice
#   Ayers ら JAMA Internal Medicine 2016（10日間のツイート、18%が運転しながら）：JAMA、NPR
#   2016-08-08 の速度の警告と「同乗者です」：Engadget、MacRumors
#   2016-11 速く動くとポケストップが使えない：Jakarta Post（AFP、朝日新聞）、Inquirer、国会の答弁
#   愛知県警の本部長の文書の要請（2016年11月）と改修の報告（12月）：衆議院 内閣委員会 2019-05-24 会議録（北村政府参考人）
#   大臣「スマートフォン用ゲームアプリ…をきっかけに」：同じ会議録（山本国務大臣）
#   2016-11-15 自民党の会議：Japan Times、ScanNetSecurity
#   2019-12-01 施行の改正の数字：大阪府警、内閣府 交通安全白書 令和2年版
#   速度の上限の数字は公表されていない：朝日新聞（AFP経由）、ナイアンティックの安全のFAQ
# 被害者・運転者の名前は出さない。ボケは入れない。ずんだもんの悲しみの声（namida）は1回だけ。
L = []
def S(w, face, t, img=None, **kw):
    d = {"w": w, "face": face, "t": t}
    if img: d["img"] = img
    d.update(kw); L.append(d)
def T(sub, t, sec=None, **kw):
    L.append({"type": "title", "sub": sub, "t": t, **({"sec": sec} if sec else {}), **kw})
C = lambda f: "commons:" + f

# 判決文と国会の会議録（2026-12-09 に Chrome で原本を保存し、コンテナで黄色の印を付けて切り出した）
D_SHUBUN, D_JIJITSU, D_3BYO, D_GAME, D_OKORU = "doc_shubun.png", "doc_jijitsu.png", "doc_3byo.png", "doc_game.png", "doc_okoru.png"
D_KASU, D_KASU2 = "doc_kasugai.png", "doc_kasugai2.png"
D_DAIJIN, D_KENKEI = "doc_kokkai_daijin.png", "doc_kokkai_kenkei.png"
# コモンズ（2026-12-09 に内蔵ブラウザのコモンズのタブで実在と中身を確かめた）
TK_COURT1 = C("Tokushima District court.JPG")
TK_COURT2 = C("Tokushima District Court.jpeg")
TK_CITY = C("Tokushima City View from the Top of Bizan 20200405.jpg")
TK_POLICE = C("Tokushima Prefectural Police.jpg")
ICHI = C("Ichinomiya Montage.jpg")
NG_COURT = C("Nagoya District Court.jpg")
NG_HIGH = C("Nagoya High Court, Sannomaru Naka Ward Nagoya 2022.jpg")
KEISATSU = C("Keisatsucho.jpg")
DIET1 = C("Kokkaigijido.jpg")
DIET2 = C("National Diet Building 02.jpg")
DIET3 = C("Diet of Japan Kokkai 2009.jpg")
CHAMBER = C("Chamber of the House of Representatives of Japan.jpg")
KRANNERT = C("Krannert School of Management.JPG")
PURDUE5 = C("Purdue 5.JPG")
BELL = C("Purdue Bell Tower Purdue University 2016 01.jpg")
TIPP1 = C("Tippecanoe courthouse 7-2004.jpg")
TIPP2 = C("Tippecanoe County Courthouse and Lafayette statue.jpg")
LAF = C("Main St., Lafayette, Indiana, Estados Unidos, 2012-10-15, DD 01.jpg")
STOP1 = C("Pokestop bern 1.jpg")
STOP3 = C("Pokestop bern 3.jpg")
STOP5 = C("Pokestop bern 5.jpg")
ADV_N = C("Pokémon Go traffic advisory.jpg")
ADV_D = C("Pokémon Go traffic advisory (day).jpg")
ONT = C("Pokémon Go sign on Ontario Highway 401 in Windsor, ON.jpg")
CELL = C("Cell phone use while driving.jpg")
TEXT = C("Man texting while driving.jpg")
WRECK = C("Wrecked car to illustrate the dangers of texting while driving.jpg")
WMAP = C("Legality of phone use while driving worldmap.svg")
KID = C("Schoolkid wearing yellow hat and randoseru in Japan; April 2011.jpg")
CHILD_SIGN = C("Child Pedestrian Crossing Sign in Japan.jpg")
STOPSIGN = C("Japan Stop&Pedestrian Crossing.jpg")
CROSS = C("Pedestrian Crossing with Textured Paving Blocks.jpg")
FEVER1 = C("Pokémon GO Fever in Japan (28387761771).jpg")
FEVER2 = C("Pokémon GO Fever in Japan (28387760821).jpg")
FEVER3 = C("Pokémon GO Fever in Japan (27850245443).jpg")
FEVER4 = C("Pokémon GO Fever in Japan (27850246023).jpg")
FEVER5 = C("Pokémon GO Fever in Japan (28387760021).jpg")
FEVER6 = C("Pokémon GO Fever in Japan (27850244983).jpg")
GO_LOGO = C("Pokémon GO logo.svg")
YOKOHAMA = C("Pokémon Go players gathering at Mr.Mime spawn point in Pokémon GO PARK (Yokohama, 2017).jpg")
SETAGAYA = C("Pokemon Go Setagaya Park Tokio.jpg")
ACC = C("Japanese car accident blur.jpg")
AICHI_TP = C("Aichi Traffic Police Force 1 Office 20130904.JPG")
KASUGAI = C("Kasugai City Skyline6.jpg")
KASUGAI_HALL = C("Kasugai City Hall ac (1).jpg")
SUPREME = C("Supreme Court of Japan-2.jpg")
TWITTER = C("Twitter 2012 logo.svg")
TRUCK = C("ISUZU ELF, 5th Gen, wide-cab-type, Carrier car.jpg")
LICENSE = C("Driver'sLicenseJAPAN2012.jpg")
APP_AR = C("App-augmented-reality-game-gps-163042.jpg")
HOK = C("Hokkaido Prefectural Police Kei Police Car on scene of traffic accident.jpg")
S7 = C("Samsung Galaxy S7 and S7 Edge.png")
PCAR = C("Japanese TOYOTA CROWN GRS180 police car.jpg")
AICHI_HQ1 = C("Aichi Prefectural Police Headquarters, Sannomaru Naka Ward Nagoya 2022.jpg")
AICHI_HQ2 = C("Aichi Police Headquarters.jpg")
HANKE = C("John Hanke by Gage Skidmore.jpg")
GOFEST = C("Pokemon Go Fest - 07-22-2017 - Photo 01 (36250721805).jpg")
GOPLUS = C("Pokémon Go Plus.jpg")
DSCHOOL = C("Komagane Driving School 20200219 01.jpg")
ROUTE = C("Minami-oshikiri Elementary School Route 20170924.jpg")
STREET = C("Kohoku New Town -03.jpg")
KOBAN = C("Koban (police box) from Sudo-cho.jpg")
TRAM = C("Pokémon GO Tram in Sapporo.jpg")
HANNOVER = C("Callinstraße Ecke Hahnenstraße in Hannover, Pokémon Go-Spielende.jpg")
SMART = C("Smartphone Use.jpg")
HANDPH = C("Hand-smartphone-technology-calling.jpg")
TK_MAP = C("Map of Japan with highlight on 36 Tokushima prefecture.svg")
AICHI_MAP = C("Map of Japan with highlight on 23 Aichi prefecture.svg")
ICHI_MAP = C("Ichinomiya in Aichi Prefecture Ja.svg")
KASU_MAP = C("Kasugai in Aichi Prefecture Ja.svg")
IND_MAP = C("Indiana in United States.svg")
TIPP_MAP = C("Map of Indiana highlighting Tippecanoe County.svg")
FUCHU = C("Fuchu Prison (Nov 3, 2025).jpg")
MOCK = C("Courtroon in Suekawa Memorial Hall (RItsumeikan University, Kyoto, Japan).JPG")
STOP2 = C("Pokestop bern 2.jpg")
STOP6 = C("Pokestop bern 6.jpg")
STOP7 = C("Pokestop bern 7.jpg")
BERLIN = C("Berliner Stadtbibliothek Pokestop (28822923555).jpg")
GOPLUS2 = C("Nintendo-Niantic-Pokemon-Go-Plus-wStrap.jpg")
TK_STA = C("Tokushima Station.jpg")
NAGOYA = C("Nagoya Station.jpg")
GOFEST4 = C("Pokemon Go Fest - 07-22-2017 - Photo 04 (36116084351).jpg")
GOFEST10 = C("Pokemon Go Fest - 07-22-2017 - Photo 10 (36116078921).jpg")
D_KYUKEI, D_OMOI, D_YUYO, D_KIDOU = "doc_kyukei.png", "doc_omoi.png", "doc_yuyo.png", "doc_kidou.png"
D_DAKOU, D_KYUKEI2, D_BETSU = "doc_dakou.png", "doc_kyukei2.png", "doc_betsu.png"

ROW_3SEC = "row:" + TRUCK + "|時速約33キロ>" + CROSS + "|3秒で約27メートル進む"
ROW_STOP = "row:" + STOP3 + "|ポケストップの近く;" + TIPP2 + "|ジムの近く"
REL_AICHI = ("rel:A=" + AICHI_HQ1 + "|愛知県警の本部長@0.18,0.45;N=" + GO_LOGO + "|ゲームの運営会社@0.82,0.45;"
             "A>N:運転中は動かないように;N>A:速いと操作できないよう改修")

# ---- つかみ ----
S("m", "normal", "「まさに起こるべくして起きた事故」。\n裁判所が、判決文にそう書いた\nポケモンGOの事故があるの。", D_OKORU,
  sec="ポケモン雑学採掘場", label="判決文の一文（2017年）")
S("z", "surprise", "裁判所が、\nポケモンGOのことを\n書いたのだ……？", FEVER2, label="ポケモンGOの事故？")
S("m", "normal", "運転しながら、ポケモンGOをして、\n前を見ていなかった時間は、\nたった3秒よ。", D_3BYO, label="判決文「約3秒間」")
S("m", "normal", "そのあと国は、運転中のスマホの\n反則金を、3倍に上げたわ。", DIET1, label="国会議事堂", ans=True)
S("z", "shock", "ゲームの事故が、\n法律まで変えたのだ！？", CHAMBER, label="衆議院の本会議場", big="反則金3倍", bf="mincho")
S("m", "think", "今日は暗い題材だから、\nふざけないで行くわね。", KOBAN, label="今日は、ふざけない")
L.append({"type": "op", "w": "m", "t": "ポケモンの深い雑学を掘り出す、\nポケモン雑学採掘場。",
          "say": "ポケモンの深い雑学を掘り出す、ポケモン雑学さいくつじょう。"})

# ---- 導入 ----
S("z", "happy", "めたん、今日は歩いて\nここまで来たのだ。途中で\nポケストップを10個回したのだ。", STOP1,
  sec="導入　スマホを見ながら", label="ポケストップ（スイスのベルン）")
S("m", "normal", "歩きスマホは、危ないわよ。\nでも、車に比べたら、まだ遅いわね。", HANNOVER, label="歩きながら遊ぶ人たち")
S("z", "think", "車で回したら、\nもっと早いのだ？", PCAR, label="車で回したら？")
S("m", "normal", "それを本当にやって、\n人をはねた人たちがいたの。", ACC, label="運転中の事故")
S("m", "normal", "今日は、日本の裁判の記録と、\nアメリカの論文、国会の会議録から、\nその後に何が変わったかを掘るわ。", NG_COURT, label="名古屋地方裁判所")
T("本日の採掘", "ポケモンGOの死亡事故は、ゲームと法律の何を変えたのか？", font="mincho")

# ---- 第一層 ----
T("第一層", "配信から1か月", sec="第一層　配信から1か月", font="deco",
  x={"head": "ポケモンGOの配信から\n1か月で\nプレイヤーの事故は79件", "img": [FEVER1], "bubble": "1か月でなのだ？", "who": "z",
     "post": "日本でポケモンGOが配信されたのは2016年7月22日。それから1か月で、プレイヤーが起こした交通事故は79件、そのうち22件が人身事故と報じられました。運転中の違反の摘発は1140件で、約95%が運転中に画面を見ていたもの。そして8月23日、徳島市で国内で初めての死亡事故が起きます。"})
S("m", "normal", "日本でポケモンGOが配信されたのは、\n2016年の7月22日よ。", FEVER1, label="2016年7月　配信の直後")
S("m", "normal", "町じゅうで、スマホを持った人が\nポケモンを探していたわ。", FEVER3, label="配信の直後の東京")
S("z", "happy", "ボクも、公園で\n夜まで探したのだ。", SETAGAYA, label="公園に集まった人たち")
S("m", "normal", "でも、配信から1か月で、\nプレイヤーが起こした交通事故は、\n79件と報じられたの。", FEVER4, label="1か月で事故79件",
  big="1か月で79件", bf="reggae")
S("m", "normal", "そのうち、人がけがをした事故が\n22件。", HOK, label="人がけがをした事故22件")
S("m", "normal", "運転中の違反で、警察に\n取り締まられたのは1140件。\nほとんどが、画面を見ていたものよ。", PCAR + "@crop=0,0.1,1,0.95", label="摘発1140件")
S("z", "surprise", "そんなに、運転しながら\n遊んでいたのだ……。", CELL, label="運転しながら画面を見る")
S("m", "normal", "そして8月23日の夜。\n徳島市で、国内で初めての\n死亡事故が起きたわ。", TK_CITY, label="徳島市（徳島県）")
S("m", "normal", "39歳の男性が、車を運転しながら\nポケモンGOをしていて、\n道を渡っていた女性2人をはねたの。", TK_POLICE, label="徳島県警")
S("m", "normal", "徳島県は、四国の東にある県よ。\n男性は、農協に作物を届けた\n帰りだったと報じられたわ。", TK_MAP, label="徳島県（四国）")
S("m", "normal", "72歳の女性が亡くなり、\n60歳の女性も重いけがをしたわ。", CROSS + "@crop=0,0.2,1,1", label="女性2人がはねられた")
S("m", "normal", "男性は、最初、スマホの時計を\n見ていた、と話したけど、のちに、\nポケモンGOをしていたと認めたの。", SMART, label="「時計を見ていた」")
S("z", "sad", "初めての、\n亡くなった事故なのだ……。", TK_COURT2, label="徳島地方裁判所", v="namida")
S("m", "normal", "裁判は早かったわ。10月31日、\n徳島地方裁判所は、禁錮1年2か月の\n判決を出したの。", TK_COURT1, label="判決（2016年10月31日）")
S("z", "think", "禁錮って、\n懲役とは違うのだ？", LICENSE, label="禁錮と懲役")
S("m", "normal", "どちらも刑務所に入る刑だけど、\n禁錮は、刑務所での作業が\n義務ではないの。", KEISATSU, label="禁錮は作業の義務がない")
S("m", "normal", "ちなみに、2025年の6月からは、\n懲役と禁錮は、拘禁刑という\n1つの刑にまとめられているわ。", FUCHU, label="今は拘禁刑（府中刑務所）")
S("m", "normal", "わざとではない事故には、\n禁錮が選ばれることが多かったの。\nそして、執行猶予は付かなかった。", C("Tokushima region court of law.JPG"), label="執行猶予なし（実刑）")
S("m", "normal", "執行猶予が付けば、すぐには\n刑務所に入らずに済む。それが付かない\n判決が、事故から約2か月で出たの。", C("Tokushima-chiho-saibansyo2.JPG"), label="事故から約2か月")

# ---- 第二層 ----
T("第二層", "判決文の3秒", sec="第二層　判決文の3秒", font="mincho",
  x={"head": "ポケモンGOの死亡事故\n前を見なかったのは\nたった3秒", "img": [D_3BYO], "bubble": "3秒なのだ？", "who": "z",
     "post": "2016年10月、愛知県一宮市で、ポケモンGOをしながらトラックを運転した男が、下校中の小学4年生をはねて死なせました。判決文によると、時速約33キロで、前を見なかったのは約3秒。2017年3月、裁判所は禁錮3年を言い渡し、「まさに起こるべくして起きた事故」と書きました。"})
S("m", "normal", "2か月後の10月26日。\n愛知県の一宮市で、また事故が\n起きたわ。", ICHI, label="一宮市（愛知県）")
S("m", "normal", "一宮市は、名古屋の北西にある\n愛知県の市よ。", ICHI_MAP, label="一宮市の場所（愛知県）")
S("m", "normal", "トラックの運転手が、下校中の\n小学4年生の男の子をはねて、\n男の子は亡くなったの。", KID, label="下校の時間だった")
S("m", "normal", "裁判所の判決文には、そのときの\n様子が、細かく書かれているわ。", D_JIJITSU, label="判決文「ゲームに気を取られ」")
S("m", "normal", "トラックは、時速約33キロ。\nスマホは、運転席の横のシートに\n置いてあった。", TRUCK, label="時速約33キロのトラック")
S("m", "normal", "判決文によると、運転手は、出発の\n数分前に、ポケモンGOを起動して、\n会社から工事現場へ向かっていたの。", D_KIDOU, label="判決文「ポケモンGO」")
S("m", "normal", "運転手は、横断歩道の約35メートル\n手前で、そばにいる小学生たちに\n気づいていたの。", CHILD_SIGN, label="約35メートル手前で気づいた")
S("m", "normal", "それでも、ゲームのために画面に\n目を移して、指で操作したわ。\n前を見なかったのは、約3秒。", HANDPH, label="指で画面を操作した")

S("z", "think", "3秒なら、\n短い気がするのだ……。", STOPSIGN, label="3秒は短い？")
S("m", "normal", "時速33キロだと、車は1秒に\n約9メートル進むの。3秒なら、\n約27メートルよ。", ROW_3SEC, label="3秒で約27メートル（計算）")
S("z", "shock", "前を見ないまま、\nそんなに進むのだ！？", FEVER5, label="画面を見ている間に")
S("m", "normal", "男の子に気づいたのは、\nわずか2.8メートル手前。\nブレーキは、間に合わなかったわ。", STREET, label="気づいたのは2.8メートル手前")
S("m", "normal", "2017年の3月8日。名古屋地方裁判所の\n一宮支部は、禁錮3年を言い渡したの。", D_SHUBUN, label="主文「禁錮3年」（2017年3月）", ans=True)
S("m", "normal", "検察官が求めた刑は、禁錮4年。\n弁護側は、執行猶予を付けてほしい\nと言っていたわ。", D_KYUKEI, label="求刑は禁錮4年")
S("m", "normal", "亡くなった男の子の家族も、\n裁判に加わって意見を言える\n仕組みを使って、もっと重い刑を求めたの。", MOCK, label="被害者の家族も裁判に加わる")
S("m", "normal", "判決は、9歳の子が亡くなった結果を、\n被害者が1人の事故の中では、\nこの上なく重い、とも書いたわ。", D_OMOI, label="「この上なく重い」")
S("m", "normal", "判決文は、運転には、全く必要の\nないゲームのために、前を見なかった。\n非常に悪質だ、と書いたわ。", D_GAME, label="「全く必要のないゲーム」")
S("m", "normal", "しかも、ふだんから、ゲームをしながら\n運転していて、事故の報道を見ても、\n他人事だと思っていた。", AICHI_TP, label="ふだんからゲームをしながら運転")
S("m", "normal", "保険で賠償されることや、\n反省していることも考えたうえで、\n執行猶予は付けられない、としたの。", D_YUYO, label="「執行を猶予すべきものではない」")
S("m", "normal", "だから、まさに起こるべくして\n起きた事故だとしたの。", "doc_okoru2.png", label="「起こるべくして起きた事故」")
S("m", "normal", "亡くなった男の子のお父さんは、\n判決は軽すぎる、と話したと\n報じられたわ。", ROUTE, label="「軽すぎる」")
S("m", "normal", "実は、愛知県では、その前の8月にも、\nポケモンGOが関わる死亡事故が\n起きていたの。", AICHI_MAP, label="愛知県")
S("m", "normal", "春日井市で、スマホの充電に\n気を取られて、自転車の女性を\nはねた事故よ。", D_KASU, label="判決文「充電コードを差し込む」")
S("m", "normal", "春日井市は、名古屋の北東にある市よ。\nこちらは夜の事故で、女性は\n2週間後に亡くなったわ。", KASU_MAP, label="春日井市の場所（愛知県）")
S("m", "normal", "高裁の判決文によると、事故の直前、\n車は大きく蛇行して、対向車線にまで\nはみ出していたの。", D_DAKOU, label="判決文「蛇行運転」")
S("m", "normal", "この裁判で、弁護側は、\n別のポケモンGOの死亡事故と比べて、\n刑が重すぎる、と訴えたわ。", KASUGAI_HALL, label="別の事故と比べて重すぎる？")
S("m", "normal", "こちらは、画面を見て操作していた\nわけではない。夜で、車も少なかった。\nそう主張したの。", D_BETSU, label="判決文「別事件」")
S("z", "think", "充電していただけでも、\nだめなのだ？", NAGOYA, label="充電していただけ？")
S("m", "normal", "名古屋高等裁判所は、蛇行に\n気づいたはずなのに、充電を続けたことを、\n強く責めたわ。", NG_HIGH, label="名古屋高等裁判所")
S("m", "normal", "1審の判決は、禁錮2年6か月。\n求刑は3年6か月だった。\n高裁は、それを変えなかったの。", D_KYUKEI2, label="1審は禁錮2年6か月")
S("m", "normal", "判決文には、いわば起こるべくして\n起こった、とあるわ。一宮の判決と\n同じ言葉よ。", D_KASU2, label="高裁も「起こるべくして」")
S("m", "normal", "徳島、春日井、一宮。10月の終わり\nまでに、ポケモンGOが関わる事故で\n亡くなった人は、国内で3人になったの。", KASUGAI, label="10月末までに国内で3人")

# ---- 第三層 ----
T("第三層", "ポケストップの近く", sec="第三層　ポケストップの近く", font="reggae",
  x={"head": "アメリカの論文\nポケストップの近くだけ\n事故が増えていた", "img": [STOP5], "bubble": "近くだけなのだ？", "who": "z",
     "post": "アメリカのパデュー大学の経済学者2人が、インディアナ州の1つの郡で、約1万2千件の事故の記録を調べました。ポケモンGOの配信から148日で、ポケストップから100メートル以内だけで事故が134件増え、死者は2人増えたと推計。全米に当てはめた損害は20億〜73億ドルとしています。"})
S("z", "think", "でも、事故がポケモンGOの\nせいかどうかって、\nどうやってわかるのだ？", WRECK, label="ゲームのせいだとわかる？")
S("m", "normal", "それを、数字で調べた人たちがいるの。\nアメリカのパデュー大学の、\n経済学者2人よ。", BELL, label="パデュー大学（インディアナ州）")
S("m", "normal", "大学がある、インディアナ州の\nティピカヌー郡の警察の、約1万2千件の\n事故の記録を、地図に置いたの。", TIPP1, label="ティピカヌー郡の裁判所")
S("m", "normal", "インディアナ州は、アメリカの\n中西部にある州よ。", IND_MAP, label="インディアナ州（アメリカ）")
S("m", "normal", "ティピカヌー郡は、その州の\n西寄りにある郡ね。", TIPP_MAP, label="ティピカヌー郡")
S("m", "normal", "そして、ポケストップの近くと、\nそうでない場所で、配信の前とあとを\n比べたわ。", TIPP2, label="配信の前とあとを比べた")
S("m", "normal", "ポケストップは、近くを通るだけで、\n道具がもらえる場所。\n運転しながらでも、回せてしまうの。", STOP2, label="通るだけで回せるポケストップ")
S("m", "normal", "配信から148日で、郡の事故は\n286件増えたと推計されたの。", LAF, label="郡の町ラファイエット")
S("m", "normal", "そのうち、134件が、ポケストップから\n100メートル以内で起きていたわ。", STOP5, label="ポケストップの100メートル以内",
  big="134件", bf="reggae")
S("z", "surprise", "ポケストップの近くだけ、\n増えていたのだ……。", STOP3 + "@crop=0.3,0,1,1", label="ポケストップの近くだけ")
S("m", "normal", "その分だけで、けが人が31人、\n亡くなった人が2人、\n増えたと計算されたわ。", HOK + "@crop=0.2,0,1,1", label="けが人31人、死者2人")
S("m", "normal", "乗っている人が遊んでいた分も\n考えて、134件のうち120件は、\nそれでは説明がつかないとしたの。", STOP6, label="120件は同乗者では説明がつかない")
S("m", "normal", "ジムの近くと比べても、\nポケストップの近くのほうが、\n事故の増え方が大きかったわ。", STOP7, label="ジムよりポケストップの近く")
S("m", "normal", "損害は、全米に当てはめると、\n20億ドルから73億ドル。\n日本円にすると、数千億円以上の\n推計よ。", KRANNERT, label="全米で20億〜73億ドル（推計）")
S("m", "normal", "別の研究では、10日間のツイートを\n読んで、18%が、自分は運転しながら\n遊んでいる、という内容だったの。", TWITTER, label="ツイートの18%が運転しながら")
S("m", "normal", "10日間で、推計11万件以上の\n書き込みよ。", BERLIN, label="10日間で推計11万件以上")
S("z", "think", "自分から、\n書いていたのだ……。", TEXT, label="運転しながらスマホ")

# ---- 第四層 ----
T("第四層", "ゲームが変わった", sec="第四層　ゲームが変わった", font="dot",
  x={"head": "愛知県警が文書で求め\nポケモンGOは\n速いと遊べなくなった", "img": [AICHI_HQ2], "bubble": "警察が頼んだのだ", "who": "z",
     "post": "一宮市の事故の翌月の2016年11月、愛知県警の本部長が、運営会社に、運転中はゲームが起動しない、または操作できないようにすることを文書で求めました。12月、警察庁は、一定の速さを超えると操作できなくなるよう改修した、と報告を受けました（2019年の国会の答弁）。"})
S("m", "normal", "ゲームの側も、変わっていったわ。\n2016年の8月の更新で、速く動くと、\n警告が出るようになったの。", ADV_N, label="道路の掲示板の注意")
S("z", "think", "警告が出れば、\nやめるのだ？", GOFEST4, label="警告でやめる？")
S("m", "normal", "ただ、「同乗者です」のボタンを押せば、\nそのまま遊べたの。運転手かどうかは、\n確かめようがなかったのね。", S7, label="「同乗者です」で続けられた")
S("m", "normal", "11月になると、車の速さで\n動いているときは、ポケストップが\n使えなくなったわ。", ADV_D, label="速いとポケストップが使えない")
S("m", "normal", "その11月、愛知県警の本部長が、\n運営会社に、文書を出したの。", AICHI_HQ1, label="愛知県警察本部")
S("m", "normal", "運転中は、ゲームが起動しないか、\n操作できないようにしてほしいと\n求めたの。", REL_AICHI, label="文書での要請（2016年11月）")
S("m", "normal", "12月、警察庁は、一定の速さを\n超えると操作できなくなるよう\n改修した、と報告を受けたわ。", D_KENKEI, label="国会の答弁（2019年5月）")
S("z", "think", "何キロからなのだ？", ONT, label="何キロから？")
S("m", "normal", "その数字は、公表されていないの。\n今の公式の案内も、運転中は\n操作しないで、と書いているだけよ。", GOPLUS, label="速さの上限は公表されていない")
S("m", "normal", "当時の運営会社の社長、ジョン・ハンケは、\nずっと「外に出て歩こう」と\n呼びかけてきた人よ。", HANKE, label="ナイアンティックのジョン・ハンケ")
S("z", "think", "歩くゲームなのに、\n車で遊ばれたのだ。", GOFEST, label="歩いて遊ぶゲーム")

# ---- 最深層 ----
T("最深層", "国会の会議録", sec="最深層　国会の会議録", font="fude",
  x={"head": "国会の答弁\n罰則を強めたきっかけは\n「スマートフォン用ゲームアプリ」", "img": [DIET2], "bubble": "名前は出なかったのだ", "who": "z",
     "post": "2019年5月、衆議院の内閣委員会で、国家公安委員長は、運転中の携帯電話の罰則を強めたきっかけとして「スマートフォン用ゲームアプリを使用しながら自動車を運転したことに起因する死亡事故」を挙げました。2019年12月の改正で、普通車の反則金は6千円から1万8千円、違反点数は1点から3点になりました。"})
S("m", "normal", "一宮市の事故の翌月、2016年の\n11月15日には、自民党の会議が、\nながら運転を厳しく罰する検討に入ったわ。", DIET3, label="自民党の会議（2016年11月）")
S("m", "normal", "そして2019年の5月。衆議院の委員会で、\n大臣は、罰則を強める理由を\nこう話したの。", CHAMBER + "@crop=0.15,0.1,0.85,0.9", label="衆議院の内閣委員会（2019年5月）")
S("m", "normal", "スマートフォン用ゲームアプリを使い\nながら運転した死亡事故をきっかけに、\n罰則の強化を求める声が出ている。", D_DAIJIN, label="国会の会議録", ans=True)
S("z", "surprise", "ポケモンGOとは、\n言わなかったのだ。", GO_LOGO, label="ゲームの名前は出なかった")
S("m", "normal", "会議録に、ゲームの名前は\n出てこないわ。でも同じ日に、警察庁が\n説明した愛知県の事故は、一宮市のものよ。", ICHI + "@crop=0,0,1,0.5", label="答弁で話された愛知県の事故")
S("m", "normal", "2019年の12月1日、改正された法律が\n始まったわ。", DSCHOOL, label="2019年12月1日に施行")
S("m", "normal", "運転中に、スマホを手に持って使うと、\n普通車の反則金は、6千円から\n1万8千円になったの。", HANDPH + "@crop=0.2,0,0.8,1", label="反則金6千円→1万8千円",
  big="3倍", bf="mincho")
S("m", "normal", "違反点数も、1点から3点。\n罰金も、5万円までから、10万円までに\n上がったわ。", LICENSE + "@crop=0,0,1,0.6", label="違反点数1点→3点")
S("m", "normal", "スマホのせいで、事故の危険を\n生じさせた場合は、反則金では済まず、\n刑事事件として扱われるようになった。", AICHI_TP + "@crop=0,0,1,0.6", label="危険を生じさせたら刑事事件")
S("m", "normal", "罰則も、懲役3か月までから、\n懲役1年までに上がったわ。", DIET2 + "@crop=0.25,0,1,1", label="懲役3か月→1年")
S("m", "normal", "違反点数は6点。\n1回で、免許停止よ。", KEISATSU + "@crop=0.2,0,1,1", label="6点で免許停止")
S("z", "think", "ポケモンGOだけで、\n変わったのだ？", C("Nintendo-Niantic-Pokemon-Go-Plus-wStrap.jpg"), label="ポケモンGOだけで？")
S("m", "normal", "それだけではないわ。スマホを使い\nながらの事故は、2018年に2790件。\n5年で約1.4倍に増えていたの。", APP_AR, label="2018年に2790件")
S("m", "normal", "ただ、大臣が、罰則を強める\nきっかけとして話したのは、\nゲームの事故だったのよ。", DIET1 + "@crop=0.2,0.2,0.8,0.9", label="きっかけはゲームの事故")
S("z", "think", "名前は出なくても、\nあの事故のことなのだ。", GOFEST10, label="名前は出なくても")

# ---- まとめ ----
S("m", "think", "今日の話をまとめると、ポケモンGOの\n死亡事故は、ゲームの仕組みも、\n日本の法律も変えた。", TRAM, label="今日のまとめ", sec="まとめ")
S("m", "normal", "ゲームの仕組みで止められるのは、\n速さだけ。運転しているのが誰かまでは、\nわからないわ。", C("Pokestop bern 4.jpg"), label="止められるのは速さだけ")
S("m", "normal", "だから、最後は法律と、ハンドルを\n握る人の側が、変わるしかなかったのね。", C("Pokemon go fest.jpg"), label="最後はハンドルを握る人")
S("m", "normal", "どちらも、前を見なかった、\nたった数秒から始まったことよ。", FEVER6, label="たった数秒から")
S("z", "normal", "ボクも、ポケストップは、\n車を止めてから回すのだ。", YOKOHAMA, label="車を止めてから")
S("m", "normal", "運転する人は、そもそも\nスマホを持たないでね。", DSCHOOL + "@crop=0.3,0,1,1", label="運転中はスマホを持たない")
S("z", "normal", "今日の採掘はここまでなのだ。\nチャンネル登録も、よろしくなのだ。", "art:113", label="今日の採掘はここまで")
L.append({"type": "ed"})

SAY = {"そのあと国は": "そのあと、くには"}
KANA = {
    "10日間で、推計11万件": "トオカ'カンデ、スイケエデ'/ジュウイチマ'ンケン/イ'ジョオノ/カキコミヨ'",
    "損害は、全米に当てはめると": "ソンガイワ'、ゼンベエニ'/アテハメ'ルト、ニジュウオク'ドルカラ/ナナジュウサンオク'ドル、ニホンエンニ'/スルト'、スウセンオク'エン/イ'ジョオノ/スイケエヨ'",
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
    "no": 29,
    "title": "ポケモンGOの死亡事故のあと、ながら運転の反則金は3倍になった。",
    "neta": "配信から約1か月で日本の事故は79件目に",
    "thumb": {"file": "thumbnail.jpg", "layout": "v2", "pre": "ポケモンGOの判決文", "big": ["前を見ない", "3秒"], "hl": 1, "hl_color": "red",
              "fonts": ["mincho", "potta"], "pre_font": "maru", "pre_size": 58, "back": ACC,
              "photo": D_3BYO, "photo_label": "判決文", "chara": None, "big_w": 600},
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
