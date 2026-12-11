import json, os
# 第032回 台本（ポケモン剣盾の攻略本を発売前に漏らした2人、払ったのは1人1600万円超。）
# 2026-12-12 定期作業で作成。12/1〜12/14 公開分は「事件・裁判・禁止・処分」の題材の実験（SNS実験記録）の最後の回。
# ネタ帳の未着手に合う題材が無かったので、自分で探してネタ帳に「（新規）」で足した。
# 裏取り（一次資料は CourtListener の裁判記録。2つ以上で照合）：
#   2019-11-01 19:28（太平洋夏時間）Discordにキョダイマックスカイリキーの写真、15時間でさらに18枚：第二訂正訴状 ¶38-39（W.D. Wash. 2:19-cv-01911 Dkt.33）、Nintendo Life
#   17分で4chan、27分でReddit、300以上のURL：訴状 ¶43-46、Nintendo Life
#   攻略本の発売は2019-11-22（ゲームの1週間後）：訴状 ¶23
#   印刷はLSC Communications、オハイオ州ウィラードの工場の製本の係：訴状 ¶31-32、VGC、AUTOMATON
#   刷った本は立ち入りを限った場所で防水シートをかぶせ、携帯電話とカメラの持ち込み禁止：訴状 ¶29、Kotaku、Dot Esports
#   工場の係→友人→グループチャット→投稿：訴状 ¶34-37、合意判決、VGC
#   2019-11-22 提訴、被告は John/Jane Does 1–3：Dkt.1、WSGR
#   2019-12-10 Discord・4chanなどへの召喚状を認める命令：Dkt.5、WSGR、Nintendo Life（PokéJungle）
#   メタデータは消されていた、9つのIPのうち7つがタンパのあたり、メールはGメール：Dkt.10（弁護士の宣誓書）
#   2020-01-30 チャーター・ベライゾン・グーグルへの召喚状を認める命令：Dkt.11、WSGR
#   根拠は営業秘密（連邦の営業秘密保護法とワシントン州法）、著作権ではない：訴状、合意判決、WSGR
#   「何十万人ものポケモンファンの驚きをだいなしにする」：訴状 ¶4
#   2021-04-19 和解がほぼまとまったと報告：Dkt.43
#   2021-06（署名6/17、記録6/22）合意判決 各15万ドル（損害、弁護士費用、費用）、控訴できない：Dkt.51・52、VGC、Kotaku、Game Developer
#   FNintendo（ポルトガル）レビュー用の製品版から写真、2020-02-11 任天堂と株ポケが今後一緒に仕事をしないと発表、サイトは謝罪：VGC、Nintendo Life、pocketgamer.biz
#   ゲームフリーク 2024-10-10 発表、8月に不正アクセス、2,606件の氏名と社内メール：Siliconera、ANN、pocketmonsters.net、ScanNetSecurity
#   2025-04-18 米任天堂が北カリフォルニア連邦地裁に17 U.S.C. §512(h) の召喚状を請求、GameFreakOUT、FreakLeak、著作物の例にレジェンズアルセウス：Dkt.1（3:25-mc-80094）、AUTOMATON、PC Gamer、Kotaku
#   2025-04-21 書記官の署名で発行、期限 2025-05-07、名前・住所・電話・メール・IP：Dkt.3
#   身元がわかったという報道は見つからない（台本と概要欄にそう書く）
# 被告の実名・住所は出さない（訴状の切り出しでは黒く塗った）。
L = []
def S(w, face, t, img=None, **kw):
    d = {"w": w, "face": face, "t": t}
    if img: d["img"] = img
    d.update(kw); L.append(d)
def T(sub, t, sec=None, **kw):
    L.append({"type": "title", "sub": sub, "t": t, **({"sec": sec} if sec else {}), **kw})
C = lambda f: "commons:" + f

# 画像（2026-12-12 に Chrome のコモンズのタブで実在と中身を確かめた）
SW0 = C("Nintendo Switch Lite Pokemon Zacian and Zamazenta edition White BG.jpg")
SW1 = C("Nintendo Switch Lite Pokemon Zacian and Zamazenta edition 06.JPG")
SW2 = C("Nintendo Switch Lite Pokemon Zacian and Zamazenta edition 07.jpg")
SW3 = C("Nintendo Switch Lite Pokemon Zacian and Zamazenta edition 03.jpg")
SW4 = C("Nintendo Switch Lite Pokemon Zacian and Zamazenta edition 04.jpg")
SW5 = C("Nintendo Switch Lite Pokemon Zacian and Zamazenta edition 01.jpg")
PRESS1 = C("Heidelberg Speedmaster Press IGN.JPG")
PRESS2 = C("Heidelberg Speedmaster 102 CD.jpg")
WILLARD = C("Willard Ohio aerial.jpg")
HURON = C("Map of Huron County Ohio Highlighting Willard City.png")
SEA_CT1 = C("U.S. Courthouse, Seattle.jpg")
SEA_CT2 = C("U.S. Courthouse, Seattle - from Olive Way.jpg")
SEA_CT3 = C("U.S. Courthouse, Seattle, from street level.jpg")
SEA1 = C("Seattle from Space Needle June 2018 003.jpg")
SEA2 = C("Seattle 3.jpg")
BELL1 = C("Bellevue skyline from Lake Washington.JPG")
BELL2 = C("Bellevue Washington skyline aerial view (Quintin Soloviev).jpg")
TAMPA1 = C("Tampa Florida November 2013-2b.jpg")
TAMPA2 = C("Tampa Skyline - Eric Statzer.jpg")
REDDIT = C("Reddit logo.svg")
FOURCHAN = C("4chan logo.svg")
DISCORD = C("Discord Color Text Logo (2015-2021).svg")
DISCORD2 = C("Discord white textlogo (2021).svg")
NOPHONE1 = C("No cell phones - in the library.jpg")
NOPHONE2 = C("No mobile phone.jpg")
CHARTER = C("Charter Spectrum Headquarters.jpg")
GOOGLE = C("Googleplex with Pride colors 2015.gk.jpg")
SUBPOENA = C("Subpoena usgs.jpg")
ARCEUS = C("Pokémon Legends Arceus Logo.png")
LISBON1 = C("Lisbon Skyline (45684560521).jpg")
LISBON2 = C("Portugal, Lisbon - skyline (8588522505).jpg")
E3 = C("E3 2011 - Inside Nintendo Booth 3 (5834937078).jpg")
NOA = C("Nintendo of America Headquarters.jpg")
NOA2 = C("Redmond nintendo.jpg")
NHQ = C("Headquarters of Nintendo Co., Ltd.jpg")
KANDA1 = C("KANDA SQUARE-1.jpg")
KANDA2 = C("KANDA SQUARE-3.jpg")
KANDA3 = C("KANDA SQUARE 2023-05-18.jpg")
KANDA4 = C("KANDA SQUARE-4.jpg")
SFCT = C("Phillip Burton Federal Building & United States Courthouse.jpg")
SF1 = C("San Francisco from Treasure Island (2).jpg")
BIGBEN = C("Big Ben at sunset - 2014-10-27 17-30.jpg")
DOLLAR = C("Obverse of the series 2009 $100 Federal Reserve Note.jpg")
BOOKS = C("Book stacks - Costco Warehouse store Kauai (2499689386).jpg")
GPS = C("Olkhon Island, GPS navigation, Smartphone, Lake Baikal, Russia.jpg")
SMART = C("Smartphone Use.jpg")
VERIZON = C("A modern Verizon retail store in Burlington, Vermont.jpg")
COURTROOM = C("En Banc Courtroom, Thomas F. Eagleton U.S. Courthouse (2014).jpg")
SWITCH = C("Nintendo-Switch-Console-Docked-wJoyConRB.jpg")
PCK = C("Pokémon Center Kyoto (2024).jpg")

L.append({"type": "op", "w": "m", "t": "ポケモンの深い雑学を掘り出す、\nポケモン雑学採掘場。",
          "say": "ポケモンの深い雑学を掘り出す、ポケモン雑学さいくつじょう。"})

# ---- つかみ ----
S("m", "normal", "2019年11月、ポケモン剣盾の\n発売の2週間前。まだ出ていない攻略本の\n写真が、ネットに流れたの。", "post_reddit.jpg",
  sec="ポケモン雑学採掘場", label="ネットに流れた写真（裁判の記録より）")
S("z", "surprise", "これ、カイリキーなのだ！？\nでっかくなってるのだ！", "art:68", label="カイリキー")
S("m", "normal", "撮ったのは、攻略本を刷っていた\n印刷工場の人。株式会社ポケモンの\nアメリカの会社が、裁判を起こしたわ。", PRESS1, label="印刷の機械（イメージ）")
S("m", "normal", "1年半後、漏らした2人は、1人15万ドル。\n当時のお金で、1600万円あまりを\n払うことになったの。", DOLLAR, label="100ドル札",
  big="1人15万ドル", bf="mincho", ans=True)
S("z", "think", "でも、ネットに流した人なんて、\nどこの誰かわからないはずなのだ。", DISCORD2, label="写真が投稿されたDiscord")
S("m", "think", "そこが今日の本題よ。裁判の記録が\nぜんぶ残っているから、それをたどるわね。", SEA_CT1, label="シアトルの連邦地方裁判所")

# ---- 導入 ----
S("z", "happy", "ボクは新しいポケモンは、\n何も調べないで遊ぶ派なのだ。", SW0, label="剣盾のころのスイッチライト",
  sec="導入　ネタバレの値段")
S("m", "normal", "いい遊び方ね。でも発売前の情報は、\n昔から何度も漏れてきたの。\nリーク、と呼ばれているわ。", SW1, label="ザシアン・ザマゼンタの限定版")
S("z", "normal", "リークは、英語で\n漏れるという意味なのだ。", "row:art:810|サルノリ;art:813|ヒバニー;art:816|メッソン")
S("m", "normal", "そう。今日は漏らした側が、\nどこまで追いかけられたかの話。", BIGBEN, label="剣盾のガラル地方のモデル、イギリス")
T("本日の採掘", "名無しのリーク犯は、どうやって突き止められたのか？", font="mincho")

# ---- 第一層 ----
T("第一層", "夜7時28分の1枚", sec="第一層　夜7時28分の1枚", font="dot",
  x={"head": "発売前の剣盾の写真\n最初の1枚は\nキョダイマックスのカイリキー", "img": ["leak_machamp.jpg"], "bubble": "最初の1枚なのだ", "who": "z",
     "post": "2019年11月1日の夜、発売前のポケモン剣盾の攻略本の写真が、チャットアプリのDiscordに投稿されました。最初の1枚はキョダイマックスのカイリキー。15時間でさらに18枚が出て、17分後には4chan、27分後にはRedditに広がりました。会社が見つけたリンクは300以上。"})
S("m", "normal", "2019年11月1日の夜7時28分。\nアメリカの西海岸の時間でね。", "doc_first.png", label="訴状の文（2020年）")
S("m", "normal", "チャットアプリのDiscordに、\n最初の1枚が投稿されたわ。", DISCORD, label="Discord（ディスコード）")
S("z", "normal", "Discordは、ゲームをする人が\nよく集まる、チャットのアプリなのだ。", SMART, label="スマホでチャット")
S("m", "normal", "訴状は、Discordは名前を出さずに使えて、\nメールアドレスだけでアカウントが作れる、\nと書いているわ。", "doc_anon.png", label="訴状の文")
S("z", "think", "名前はあとから、\nいつでも変えられるのだ。", SMART + "@crop=0.1,0.0,0.9,1.0", label="スマホでチャット（イメージ）")
S("m", "normal", "写っていたのは、キョダイマックスした\nカイリキー。剣盾から入った、\n大きくなって姿まで変わる仕組みよ。", "leak_machamp.jpg", label="流出した写真（訴状の添付）",
  ans=True)
S("z", "happy", "ベルトが光ってるのだ。\nでも、発売前にバレちゃったのだ。", "art:68@crop=0.1,0.0,0.9,0.6", label="ふだんのカイリキー")
S("m", "normal", "そこから15時間で、\nさらに18枚が投稿されたの。", "doc_15h.png", label="15時間で18枚")
S("m", "normal", "大きくなったイーブイの写真も、\nその中にあったわ。", "leak_eevee.jpg", label="流出した写真（訴状の添付）")
S("m", "normal", "写真には、新しい姿だけでなく、\nタイプや弱点まで載っていたの。", "leak_kingler.jpg@crop=0.0,0.0,1.0,0.6", label="流出した写真（訴状の添付）")
S("z", "normal", "攻略本だから、\n細かいのだ。", "guide_cover.jpg@crop=0.0,0.0,1.0,0.6", label="公式攻略本")
S("z", "think", "18枚も…。ほかの場所にも、\n広がっちゃったのだ？", "leak_kingler.jpg", label="流出した写真（訴状の添付）")
S("m", "normal", "最初の投稿から17分で、\n名前を出さずに書き込める掲示板、\n4chanに転載されたの。", "post_4chan.jpg", label="4chanへの転載（訴状の添付）")
S("m", "normal", "27分後には、アメリカの大きな掲示板、\nRedditのリークを集める場所にも\n載ったわ。", REDDIT, label="Reddit（レディット）")
S("z", "shock", "30分もしないうちに、\n世界中に回っちゃったのだ…。",
  "row:" + DISCORD + "|Discord>" + FOURCHAN + "|4chan>" + REDDIT + "|Reddit")
S("m", "normal", "会社が見つけた、写真へのリンクは\n300以上。会社はそれぞれのサイトに、\n消すよう求めたわ。", "doc_300.png", label="300以上のURL")

# ---- 第二層 ----
T("第二層", "攻略本は、防水シートの下", sec="第二層　印刷工場", font="mincho",
  x={"head": "剣盾の攻略本は\n防水シートの下\n携帯もカメラも持ち込み禁止", "img": ["doc_tarps.png"], "bubble": "なのに撮れたのだ", "who": "z",
     "post": "ポケモン剣盾の攻略本は、アメリカの印刷工場で刷られました。訴状によると、刷った本は立ち入りを限った場所で防水シートをかぶせて置き、入れる人も携帯電話やカメラを持ち込めない決まりでした。それでも、製本の係の人が工場で写真を撮っていました。"})
S("m", "normal", "漏れたのは、剣盾の公式の攻略本。\n写真の何枚かは、特別版にしか\n載らないページだったの。", "guide_cover.jpg", label="公式攻略本の特別版")
S("m", "normal", "本の発売は11月22日。\nゲームの1週間あとの予定だったわ。", "doc_onsale.png", label="訴状の文")
S("z", "surprise", "ゲームより先に、\n本の中身が出ちゃったのだ。", SW3, label="剣盾のころのスイッチライト")
S("m", "normal", "本を刷っていたのは、アメリカの\n大きな印刷会社。中西部のオハイオ州、\nウィラードという町の工場よ。", HURON, label="オハイオ州ヒューロン郡のウィラード")
S("z", "normal", "畑の中の、\n小さな町なのだ。", WILLARD, label="ウィラードの空からの写真")
S("m", "normal", "写真を撮ったのは、その工場で、\n刷った紙を機械に送ったり、\n束にまとめたりする係の人。", "doc_lsc.png", label="訴状の文（名前は黒く塗った）")
S("m", "normal", "その人が工場で働いていたのは、\n2019年の10月と11月。ちょうど攻略本を\n刷っていたころよ。", PRESS2 + "@crop=0.0,0.0,0.7,1.0", label="印刷の機械（イメージ）")
S("z", "think", "でも、そんなに大事な本なら、\n見張られていたはずなのだ。", PRESS2, label="印刷の機械（イメージ）")
S("m", "normal", "見張られていたわ。刷った本は、\n入れる人を限った場所で、防水シートを\nかぶせて置く決まりだったの。", "doc_tarps.png", label="訴状の文", ans=True)
S("m", "normal", "入れる人も、携帯電話やカメラは\n持ち込めないはずだった。", NOPHONE1, label="携帯電話の持ち込み禁止（イメージ）")
S("z", "shock", "携帯は禁止なのに、\n写真を撮れちゃったのだ？", NOPHONE2, label="携帯禁止のマーク")
S("m", "think", "どうやって撮ったかは、記録には\n書かれていないの。わかっているのは、\nそのあとの流れよ。", BOOKS, label="積まれた本（イメージ）")
S("m", "normal", "工場の人は写真を友だちに送り、\n友だちはグループのチャットへ。\nそこにいた1人が、ネットに出したの。",
  "row:" + PRESS2 + "|工場の係の人>" + SMART + "|友だち>" + DISCORD + "|投稿した人>" + REDDIT + "|ネット全体")
S("z", "normal", "3人をまたいで、\nネットに出ちゃったのだ。", WILLARD + "@crop=0.2,0.2,0.8,0.8", label="ウィラードの町")

# ---- 第三層 ----
T("第三層", "名前のない相手を訴える", sec="第三層　名前のない相手", font="reggae",
  x={"head": "ポケモンの会社が訴えた相手は\n「ジョン・ドウ」\n名前のわからない3人", "img": ["doc_does.png"], "bubble": "名無しを訴えたのだ", "who": "z",
     "post": "2019年11月22日、株式会社ポケモンのアメリカの会社は、剣盾の攻略本の写真を流した人たちを、シアトルの連邦地裁に訴えました。被告の欄は「ジョン・ドウ、ジェーン・ドウ1〜3」。名前がわからないまま訴え、裁判所の許しを得て、Discordや4chanに情報を出させました。"})
S("m", "normal", "11月22日。ちょうど攻略本の発売日に、\n株式会社ポケモンのアメリカの会社が、\nシアトルの連邦の裁判所に訴えたわ。", SEA_CT2, label="シアトルの連邦地方裁判所")
S("z", "think", "でも、誰を訴えたのだ？", SEA1, label="シアトルの町")
S("m", "normal", "被告の欄は、ジョン・ドウ、\nジェーン・ドウの1から3。名前の\nわからない人を呼ぶ、仮の名前よ。", "doc_does.png", label="訴状の1ページ目", ans=True)
S("z", "surprise", "名無しさんのまま、\n訴えられるのだ！？", SEA_CT3, label="シアトルの連邦地方裁判所")
S("m", "normal", "訴えておけば、裁判所の許しを得て、\nほかの会社に、手がかりを\n出させられるの。", SUBPOENA, label="召喚状（サピーナ）の例")
S("m", "normal", "裁判所の名で、情報を出すよう求める\n文書を、召喚状、英語でサピーナというわ。", SEA2, label="シアトルの町")
S("m", "normal", "12月10日、裁判官は、Discordと\n4chanに召喚状を送ることを認めたの。", "doc_order.png", label="裁判所の命令（2019年12月10日）")
S("m", "normal", "次の日に送った召喚状には、返事が来た。\nでも、それだけでは、誰かを\n決めきれなかったの。", SEA2 + "@crop=0.0,0.3,0.7,1.0", label="シアトルの町")
S("m", "normal", "写真そのものも調べたわ。\n写真には、撮った場所が\n記録されていることがあるから。", GPS, label="位置の情報（イメージ）")
S("z", "normal", "スマホの写真には、\n場所が残るのだ？", "leak_machamp.jpg@crop=0.0,0.3,1.0,0.9", label="流出した写真（訴状の添付）")
S("m", "normal", "設定によってはね。でも今回は、\nその情報は消されていたの。", "doc_meta.png", label="弁護士の宣誓書（2020年1月）")
S("m", "normal", "そこで使ったのが、Discordが出した\n接続の記録。ネットにつないだ場所の番号、\nIPアドレスよ。", DISCORD + "@crop=0,0,1,1", label="Discordが出した記録")
S("m", "normal", "投稿した人のアカウントは、9つの番号から\n使われていた。そのうち7つが、フロリダ州の\nタンパのあたりを指していたわ。", TAMPA1, label="フロリダ州タンパ", ans=True)
S("z", "surprise", "番号から、\n町までわかっちゃうのだ。", TAMPA2, label="タンパの町")
S("m", "normal", "町まではね。でも、誰かまでは\nわからない。番号は、回線の会社が\n持ち主に貸しているものだから。", CHARTER, label="回線の会社チャーターの本社")
S("m", "normal", "しかも、アカウントのメールは、\nグーグルのGメールだった。", GOOGLE, label="グーグルの本社")
S("m", "normal", "2020年1月30日、回線の会社、\n携帯の会社、そしてグーグルにも、\n情報を出させることが認められたの。",
  "row:" + CHARTER + "|チャーター;" + VERIZON + "|ベライゾン;" + GOOGLE + "|グーグル")
S("z", "think", "番号から回線の会社へ。メールから\nグーグルへ。少しずつ、\nたどっていくのだ。", TAMPA1 + "@crop=0.3,0.2,0.8,0.9", label="フロリダ州タンパ")

# ---- 第四層 ----
T("第四層", "著作権ではなく、営業秘密", sec="第四層　訴えの決め手", font="deco",
  x={"head": "剣盾の攻略本の訴え\n決め手は著作権ではなく\n営業秘密", "img": ["doc_secret.png"], "bubble": "秘密なのだ", "who": "z",
     "post": "剣盾の攻略本の写真を流した人たちへの訴えは、著作権ではなく営業秘密の法律によるものでした。秘密を守る手を尽くしていたこと、知られていないことに価値があること。訴状は、漏れが「何十万人ものポケモンファンの驚きをだいなしにする」と書いています。"})
S("z", "think", "でも、何がいけないって訴えたのだ？\nポケモンの絵の、著作権なのだ？", PCK, label="ポケモンセンターキョウト")
S("m", "normal", "著作権ではなかったの。訴えの根拠は、\n営業秘密。会社が秘密にしている、\nお金になる情報を守る法律よ。", BELL1, label="ポケモンのアメリカの会社がある町", ans=True)
S("m", "normal", "認められるには、条件が2つ。\n秘密を守る手を尽くしていたこと。\n知られていないことに、価値があること。", "doc_secret.png", label="訴状の文")
S("z", "happy", "だから、防水シートや携帯禁止の話が、\n訴状に書いてあったのだ。", BELL2, label="ベルビュー（ワシントン州）")
S("m", "normal", "訴状には、会社の守りも並んでいるわ。\n社員の経歴の確認、合言葉のいる\nコンピューター、カードキーの入口。", "doc_secure.png", label="訴状の文")
S("m", "happy", "どれも、秘密を守っていた証拠ね。\nもう1つの、価値については、\nこう書いているわ。", SW4, label="剣盾のころのスイッチライト")
S("m", "normal", "何十万人ものポケモンファンの、\n驚きをだいなしにする。", "doc_surprise.png", label="訴状の文", ans=True)
S("z", "happy", "ファンの驚きが、お金になる\n秘密なのだ。ちょっとうれしいのだ。", "row:art:888|ザシアン;art:889|ザマゼンタ")
S("m", "normal", "2020年3月、訴状は書き直されて、\n被告の欄に、投稿した人の本当の名前が\n入ったわ。11月には、工場の人の名前も。", "doc_amend.png", label="書き直した訴状（名前は黒く塗った）")
S("z", "normal", "名無しさんが、\n名前のある人になったのだ。", SEA_CT3 + "@crop=0.1,0.2,0.9,1.0", label="シアトルの連邦地方裁判所")
S("m", "normal", "会社は、市民が裁く陪審の裁判も\n求めていた。でも、そこまでは\n進まなかったの。", COURTROOM, label="アメリカの連邦裁判所の法廷（イメージ）")
S("m", "normal", "2021年4月、両方の側から、和解の話が\nほぼまとまったと裁判所に伝えたの。", SEA_CT1 + "@crop=0.1,0.3,0.9,1.0", label="シアトルの連邦地方裁判所")
S("m", "normal", "6月、裁判官が署名して、\n判決が記録されたわ。", "doc_sign.png", label="裁判官の署名（2021年6月17日）")
S("m", "normal", "2人それぞれ、15万ドル。損害と、\n弁護士の費用を合わせた額よ。\nどちらも控訴はできない、とあるわ。", "doc_judg.png", label="判決の文", ans=True)
S("z", "think", "15万ドルって、\nどのくらいなのだ？", DOLLAR + "@crop=0.0,0.0,0.6,1.0", label="100ドル札")
S("m", "normal", "当時のお金で、1600万円あまり。\n写真を撮った人と、ネットに出した人の、\n2人ともよ。", "row:" + PRESS2 + "|撮った人;" + DISCORD2 + "|出した人")
S("m", "normal", "判決は、両方の側が合意した中身を、\n裁判所が判決として記録したもの。\n裁判官が金額を決めたわけではないの。", SEA1 + "@crop=0.2,0.1,0.9,0.8", label="シアトルの町")

# ---- 第五層 ----
T("第五層", "同じ11月の、もう1つのリーク", sec="第五層　もう1つのリーク", font="fude",
  x={"head": "発売前の剣盾を\n先に遊んだサイト\n任天堂が取引をやめた", "img": [LISBON1], "bubble": "縁を切られたのだ", "who": "z",
     "post": "2019年11月の初め、ポルトガルのゲームサイトFNintendoの書き手が、紹介記事のために預かった発売前のポケモン剣盾から写真を流しました。秘密を守る約束をしていたため、任天堂と株式会社ポケモンは2020年2月、このサイトとはもう仕事をしないと発表しました。"})
S("m", "normal", "実は同じ11月の初め、\n別のところからも、剣盾の写真が\n漏れていたの。", LISBON1, label="ポルトガルの首都リスボン")
S("m", "normal", "ポルトガルの、ゲームを紹介するサイト。\n記事を書くために、発売前の剣盾を\n任天堂から預かっていたわ。", LISBON2, label="リスボンの町")
S("z", "normal", "発売前に遊んで、\n紹介する人たちなのだ。", E3, label="任天堂の展示（2011年）")
S("m", "normal", "任天堂は11月の初めに、まだ発表して\nいないポケモンが写った写真を見つけ、\n出どころを調べていたの。", E3 + "@crop=0.2,0.0,1.0,1.0", label="任天堂の展示（2011年）")
S("m", "normal", "秘密を守る約束をしていたのに、\nサイトの書き手が、画面を撮った写真を\n流してしまったの。", SWITCH, label="ニンテンドースイッチ")
S("m", "normal", "2020年2月、任天堂と株式会社ポケモンは、\nこのサイトとは、もう一緒に仕事を\nしないと発表したわ。", NHQ, label="任天堂の本社（京都）", ans=True)
S("z", "surprise", "裁判じゃなくて、\n縁を切られたのだ。", NOA, label="任天堂のアメリカの会社")
S("m", "normal", "サイトは、その書き手との関係を切って、\n読者と2つの会社に謝ったわ。", LISBON2 + "@crop=0.0,0.2,0.6,1.0", label="リスボンの町")
S("m", "think", "約束をしていた相手とは、取引をやめる。\n約束のない相手は、名前を探して訴える。\n相手によって、手が違うのね。", "row:" + LISBON1 + "|約束を破ったサイト;" + SEA_CT2 + "|名前のない相手")

# ---- 最深層 ----
T("最深層", "訴えずに、名前を求める", sec="最深層　3日で出た召喚状", font="potta",
  x={"head": "ポケモンのリーク犯の名前を\n任天堂がDiscordに求めた\n書類を出して3日で召喚状", "img": ["doc_req25.png"], "bubble": "3日なのだ", "who": "z",
     "post": "2025年4月18日、任天堂のアメリカの会社は、Discordのアカウント「GameFreakOUT」の持ち主の名前や住所を求める召喚状を、裁判所の書記官に請求しました。アメリカの著作権の法律の仕組みで、訴えを起こさずに求められます。3日後に召喚状が出ました。"})
S("m", "normal", "時は進んで、2024年10月10日。\n剣盾を作ったゲームフリークが、\nこんな発表をしたの。", KANDA1, label="ゲームフリークの本社が入るビル（東京）")
S("m", "normal", "8月に会社のサーバーに不正なアクセスがあり、\n社員や元社員など2606人分の名前と、\n社内のメールが漏れたという発表よ。", KANDA2, label="神田スクエア")
S("z", "sad", "作っている人たちの名前が、\n漏れちゃったのだ…。", KANDA3, label="神田スクエア")
S("m", "normal", "そのあと、未発表のゲームの資料だという\nものが、大量にネットに出回ったの。\nファンは、テラリークと呼んだわ。", DISCORD2 + "@crop=0,0,1,1", label="資料が出回ったDiscord")
S("m", "think", "ただ、会社の発表は、ゲームの資料には\n触れていない。中身が本物かは、\n公式には確かめられていないわ。", KANDA4, label="神田スクエア")
S("m", "normal", "2025年4月18日、任天堂のアメリカの会社が、\nカリフォルニア北部の連邦の裁判所に、\nある書類を出したの。", SFCT, label="サンフランシスコの連邦裁判所")
S("m", "normal", "Discordのアカウント、\nGameFreakOUTの持ち主を明かすように。\nそのための召喚状を、書記官に求めたわ。", "doc_req25.png", label="任天堂のアメリカの会社の請求")
S("z", "think", "書記官って、\n裁判官とは違うのだ？", SF1, label="サンフランシスコ")
S("m", "normal", "そこが2019年と違うところ。アメリカの\n著作権の法律には、書き込んだ人の情報を\n出させる、専用の召喚状があるの。", NOA2, label="任天堂のアメリカの会社（レドモンド）")
S("m", "normal", "デジタルミレニアム著作権法、DMCA。\n1998年にできた、ネットの著作権の\n決まりよ。", NOA + "@crop=0.0,0.2,0.8,1.0", label="任天堂のアメリカの会社")
S("m", "normal", "決まった書類がそろえば、裁判所の\n書記官が出す。先に、名前のない相手を\n訴える必要はないのよ。", "doc_req25.png@crop=0.0,0.0,1.0,0.5", label="請求の文", ans=True)
S("z", "surprise", "訴えなくても、\n名前を求められるのだ！？", KANDA1 + "@crop=0.1,0.0,0.9,0.7", label="ゲームフリークの本社が入るビル")
S("m", "normal", "任天堂は、著作権を侵された物の例に、\nポケモンレジェンズアルセウスの\n資料を挙げていたわ。", ARCEUS, label="請求に挙げた作品の1つ")
S("m", "normal", "求めたのは、名前、住所、電話番号、\nメールアドレス、そしてIPアドレス。", "doc_sub25.png", label="召喚状で求めた情報")
S("m", "normal", "書類を出して3日後の4月21日、\n書記官の署名が入った召喚状が出たわ。\n期限は、5月7日。", "doc_clerk.png", label="召喚状の署名（2025年4月21日）")
S("z", "surprise", "書類を出して、\nたった3日なのだ！", SF1 + "@crop=0.0,0.0,0.6,1.0", label="サンフランシスコ",
  big="3日で召喚状", bf="potta")
S("m", "normal", "任天堂は2023年にも、ゼルダの新作の\n画集が流れたとき、Discordに同じ\n召喚状を求めているわ。", NOA2 + "@crop=0.0,0.0,0.8,1.0", label="任天堂のアメリカの会社（レドモンド）")
S("z", "think", "それで、\n誰だかわかったのだ？", SFCT + "@crop=0.1,0.2,0.9,1.0", label="サンフランシスコの連邦裁判所")
S("m", "normal", "身元がわかったという報道は、\n見つからなかったわ。今も、\nはっきりしていないの。", NOA + "@crop=0.1,0.1,0.9,0.9", label="任天堂のアメリカの会社")

# ---- まとめ ----
S("m", "normal", "2019年は、名前のない相手を訴えて、\nDiscord、回線の会社、グーグルと\nたどり、4か月で名前にたどり着いた。",
  "row:" + DISCORD + "|Discord>" + CHARTER + "|回線の会社>" + GOOGLE + "|グーグル", sec="まとめ")
S("m", "normal", "2025年は、訴えずに、\n書記官の召喚状を3日で。", SFCT + "@crop=0.0,0.0,0.7,0.8", label="サンフランシスコの連邦裁判所")
S("z", "normal", "ネタバレの写真から、\nこんなに長い話になるのだ。", "leak_eevee.jpg@crop=0.0,0.2,1.0,0.9", label="流出した写真（訴状の添付）")
S("m", "normal", "Discordに流れた写真は、19枚。でも\n会社にとっては、ファンの驚き\nそのものだったのね。", SW1 + "@crop=0.1,0.1,0.9,0.9", label="剣盾のころのスイッチライト")
S("z", "happy", "ボクは、発売日まで\n目をつぶっておくのだ。", "art:68@crop=0.0,0.0,1.0,0.7", label="カイリキー")
S("z", "normal", "今日の採掘はここまでなのだ。\nチャンネル登録も、よろしくなのだ。", "art:133", label="今日の採掘はここまで")
L.append({"type": "ed"})

SAY = {"ポケモンレジェンズアルセウス": "ポケモンレジェンズ、アルセウス", "日本から": "にほんから", "剣盾": "けんたて", "1人": "ひとり", "4chan": "フォーチャン", "Reddit": "レディット", "Discord": "ディスコード",
       "GameFreakOUT": "ゲームフリークアウト", "DMCA": "ディーエムシーエー", "Gメール": "ジーメール", "IPアドレス": "アイピーアドレス"}
KANA = {
    "1年半後、漏らした2人は": "イチネンハン'ゴ、モラ'シタ/フタリ'ワ、ヒトリ'/ジュウゴマ'ンドル、ト'オジノ/オカネデ'、センロッピャクマンエンア'マリオ/ハラ'ウ/コト'ニ/ナ'ッタノ",
    "被告の欄は、ジョン・ドウ": "ヒコクノ'/ラ'ンワ、ジョンド'オ、ジェエンド'オノ/イチ'カラ/サン'、ナマエノ'/ワカラ'ナイ/ヒトオ'/ヨブ'、カリノ'/ナマエヨ'",
    "裁判所の名で、情報を出すよう": "サイバンショ'ノ/ナデ'、ジョオホオオ'/ダ'ス/ヨ'オ/モトメ'ル/ブ'ンショオ、ショオカンジョオ'、エエゴデ'/サピ'イナト/イウ'ワ",
    "しかも、アカウントのメールは": "シカ'モ、アカ'ウントノ/メエルワ'、グ'ウグルノ/ジイメ'エルダッタ",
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
    "no": 32,
    "title": "ポケモン剣盾の攻略本を発売前に漏らした2人、払ったのは1人1600万円超。",
    "neta": "（新規）剣盾の攻略本を発売前に漏らした2人は、1人15万ドルを払った",
    "thumb": {"layout": "v2", "pre": "剣盾の攻略本を漏らして", "big": ["1人", "1600万円"], "hl": 1, "hl_color": "red",
              "fonts": ["mincho", "mincho"], "pre_font": "maru", "pre_size": 58, "back": SEA_CT1,
              "photo": "leak_machamp.jpg", "photo_label": "流出した写真", "chara": None, "big_w": 600},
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
    if l.get("big") and ("logo" in l.get("img","").lower() or ".svg" in l.get("img","") or "doc_" in l.get("img","")): print("bigが図", l["t"][:10])
