import json, os
# 第031回 台本（ポケモンGOを国として初めて禁止したイラン、条件は「サーバーを国内に置け」だった。）
# 2026-12-11 定期作業で作成。12/1〜12/14 公開分は「事件・裁判・禁止・処分」の題材の実験（SNS実験記録）。
# ネタ帳の未着手に合う題材が無かったので、自分で探してネタ帳に「（新規）」で足した。
# 裏取り（2つ以上の出典で照合）：
#   2016-07-17 国立コンピューターゲーム財団（NFCG、イスラム宣伝機関の傘下）の会長がメフル通信に条件：主なサーバーをイラン国内に置く、
#     場所は財団と調整し軍事・治安の施設を外す、守らなければ止める。応じる見込みは低いと本人も：Global Voices 2016-07-21、IBTimes UK、IranWire
#   2016-05 イランが外国のメッセージアプリに利用者のデータを国内に移すよう求めた（1年の猶予）：PCWorld、Jerusalem Post、Hacker News（2016-05-30）
#   2016-08-03 テヘランのメッラト公園で約30人、ポケストップ1つ、ジム2つ、地図データが少ない、VPNカードが店で売られる：AFP（The National、Times of Israel）
#   正式に配信されていない、VPNで遊ぶ：VOA、AP、Digital Trends
#   2016-08-05 犯罪的コンテンツ判定委員会（検察のもと、政府機関の代表、13人）が全会一致で禁止、事務局長（検事総長代理）がタスニム通信に「安全の面で国と国民に多くの問題」：VOA 2016-08-06、IranWire、Times of Israel、The National
#   2016-08-08 サイバー空間最高評議会の事務局長が ISNA に「位置情報を使う仮想現実の技術」への懸念、同様のアプリは文化イスラム指導省の許可が要る：AP（phys.org）、CBS
#   強硬派の論者「誘導ミサイルの手引きの道具になりうる」、救急車・消防車の妨げ、アメリカの会社のスパイ：AFP（Times of Israel、The National）
#   イスラエル軍 基地での禁止（2016-07-26 報道、カメラと位置情報で基地の場所や写真が漏れる、偽アプリ）：Jerusalem Post、AP、CSM
#   インドネシア 国軍は勤務中禁止、大統領宮殿の敷地内禁止「大統領の仕事場で遊び場ではない」、国防相が外国の情報機関に使われるおそれ、チレボンの軍の施設にフランス人が入り一時拘束：Jakarta Post、AP
#   クウェート内務省 宮殿・モスク・石油施設・軍の基地にカメラを向けない：AP、Gulf News
#   エジプトの議員「スパイの機関の最新の道具」：Al Jazeera 2016-07-19、AP
#   ペンタゴン 2016-08-12 禁止ではなく公用の端末に入れないよう依頼、「税金で配った電話は仕事に」、中庭の中心にジム：Military Times、ABC7、Washington Examiner
#   クラッシュ・オブ・クラン 2016年12月末に同じ委員会が禁止（暴力、部族の争い、若者の家庭への悪影響、心理学者の報告）：TechCrunch 2016-12-30、PocketGamer.biz
#   バトルフィールド3 2011年に禁止：IBTimes UK ほか
#   バービー人形 1996年に反イスラム的とされ、2012年1月に警察が押収と店の閉鎖：NPR 2012-01-21、RNZ
#   判定委員会は 2013-05-30 に米財務省の制裁対象（大統領令13628、検閲）：OFAC、UANI
#   アップルの App Store はイランで正式に開かれず、2017年8月にイランのアプリを制裁を理由に取り下げ：CNBC、Bloomberg、Fortune
#   ナイアンティックの答え、禁止の解除はどちらも報道が見つからない（台本と概要欄にそう書く）
# 政治と宗教が関わる題材なので、イランの言い分も他国の対応も同じ調子で紹介し、どちらも笑わない。
L = []
def S(w, face, t, img=None, **kw):
    d = {"w": w, "face": face, "t": t}
    if img: d["img"] = img
    d.update(kw); L.append(d)
def T(sub, t, sec=None, **kw):
    L.append({"type": "title", "sub": sub, "t": t, **({"sec": sec} if sec else {}), **kw})
C = lambda f: "commons:" + f

# イラン（2026-12-11 に内蔵ブラウザのコモンズのタブで実在と中身を確かめた）
MAP_IR = C("Iran location map.svg")
AZADI1 = C("Azadi Tower, Tehran.jpg")
AZADI2 = C("Azadi Tower at night III.jpg")
AZADI3 = C("Azadi Tower in the spring.jpg")
SKY1 = C("Tehran skyline- Alborz Mountains on background-20150401.jpg")
SKY2 = C("Tehran in a clean day.jpg")
SKY3 = C("North of Tehran Skyline view.jpg")
SKY4 = C("Tehran skyline 2006.jpg")
AERIAL = C("Aerial photographs of Tehran - 25 September 2011 17.jpg")
MILAD1 = C("Milad tower in iran.jpg")
MILAD2 = C("Milad tower2023.jpg")
TRAFFIC = C("Tehran end-year traffic, 19 March 2018 (13961228001006636570840100161167 81764).jpg")
MELLAT1 = C("Nature Day at Mellat Park in Tehran 2 Apr 2025 7.jpg")
MELLAT2 = C("Nature Day at Mellat Park in Tehran 2 Apr 2025 16.jpg")
MELLAT3 = C("Nature Day at Mellat Park in Tehran 2 Apr 2025 2.jpg")
MELLAT4 = C("Nature Day at Mellat Park in Tehran 2 Apr 2025 29.jpg")
MELLAT5 = C("Nature Day at Mellat Park in Tehran 2 Apr 2025 3.jpg")
LALEH1 = C("Laleh Park in summer.jpg")
LALEH2 = C("Parc Laleh, Téhéran (5).jpg")
ERAM = C("Amingholamali Eram Park Tehran.JPG")
YOUTH1 = C("Tehran Iran (Persia) July 2018 02.jpg")
YOUTH2 = C("Youth in Tehran, 27 April 2011 (16 9002076056 L600).jpg")
BAZAAR1 = C("Grand Bazaar, Tehran.jpg")
BAZAAR2 = C("Tehran Old Bazaar.jpg")
METRO1 = C("Tehran Metro 1.jpg")
METRO2 = C("Tehran Metro 2.jpg")
TAJRISH = C("Tajrish, Tehran, Tehran Province, Iran (2025) 04.jpg")
TAJRISH2 = C("Tajrish, Tehran, Tehran Province, Iran (2025) 08.jpg")
VALIASR1 = C("Valiasr Street at night.jpg")
VALIASR2 = C("Valiasr street in Tehran.jpg")
COURT1 = C("Tehran Courthouse.JPG")
COURT2 = C("Kakh Dadgostari 9826.jpg")
JUSTICE = C("Justice Statue Iran.jpg")
CENSOR1 = C("Internet censorship in iran page presented - صفحه سانسور اینترنت در ایران - صفحه فیلترینگ اینترنت در ایران (1).jpg")
CENSOR2 = C("Censorship Frustration.png")
CENSOR3 = C("Internet censorship in Iran - Internet shutdown in Iran (2).png")
TASNIM = C("Tasnim News Agency logo.jpg")
MCIG = C("Flag of the Ministry of Culture and Islamic Guidance.svg")
IPO = C("1985 \"Foundation Anniversary of Islamic Propagation Organization\" stamp of Iran.jpg")
MISSILE = C("Sejjil missile launch - November 2008 (02).jpg")
SCUD = C("Iranian scud missile launcher.jpg")
AMBU1 = C("Ambulance motorcycles of Tehran 1.jpg")
AMBU2 = C("Ambulance motorcycles of Tehran 3.jpg")
COC_ERR = C("COC-Error-in Iran.png")
COC_AD = C("Clash of Clans ad@sp1900 door.jpg")
COC_GDC = C("Clash of Clans- Designing Games That People Will Play For Years (16119522833).jpg")
BF3 = C("Battlefield 3 logo.png")
BARBIE = C("Early Barbie dolls.jpg")
APPLE_IR = C("Apple Store in Iran.JPG")
APPSTORE = C("App Store (iOS).svg")
GPLAY = C("Google Play 2022 logo.svg")
TELEGRAM = C("Telegram logo.svg")
SERVER1 = C("BalticServers data center.jpg")
SERVER2 = C("Data center roof.jpg")
SERVER3 = C("Virginia Tech - data center.jpg")
NAVI = C("Smartphone with navigation map app.jpg")
GPS = C("Olkhon Island, GPS navigation, Smartphone, Lake Baikal, Russia.jpg")
TREAS1 = C("Us-treasury-building.jpg")
TREAS2 = C("U.S. Treasury Building and Albert Gallatin Statue.jpg")
GULF = C("Persian Gulf at Night.jpg")
# ほかの国
IDF1 = C("Flickr - Israel Defense Forces - IDF Elite Units' Soldiers Take Cover in the Elyakim Combat Training Base (7).jpg")
IDF2 = C("800px-IDF chit chat.jpg")
KIRYA = C("HaKirja Tel Aviv.jpg")
MERDEKA1 = C("Istana Merdeka.jpg")
MERDEKA2 = C("Merdeka Palace Changing Guard 1.jpg")
TNI = C("Indonesia Army soldiers.jpg")
JAKARTA = C("Jakarta skyline 2.jpg")
KUW_MOSQ = C("Kuwait City Grand Mosque Exterior South Facade 5.jpg")
KUW_OIL = C("Mina-Al-Ahmadi oil refinery night.jpg")
EGYPT = C("The Egyptian Parliament building.jpg")
PENT1 = C("The Pentagon January 2008.jpg")
PENT2 = C("Aerial view of the Pentagon, Arlington, VA (38285035892).jpg")
KREMLIN = C("Kremlin Senate 01.jpg")
# ポケモンGO（前の回で中身を確かめたもの）
GO_LOGO = C("Pokémon GO logo.svg")
FEVER1 = C("Pokémon GO Fever in Japan (28387761771).jpg")
FEVER2 = C("Pokémon GO Fever in Japan (28387760821).jpg")
FEVER3 = C("Pokémon GO Fever in Japan (27850245443).jpg")
STOP1 = C("Pokestop bern 1.jpg")
STOP2 = C("Pokestop bern 2.jpg")
SETAGAYA = C("Pokemon Go Setagaya Park Tokio.jpg")
MEXICO = C("Pokemon GO players in México City.jpg")
CENTRAL = C("Pokémon Go Players in Central Park (28355534986).jpg")
HANKE = C("John Hanke by Gage Skidmore.jpg")
SMART = C("Smartphone Use.jpg")
LONDON = C("Pokémon GO - London Massive Lure Party - July 23, 2016 01.jpg")
GRONINGEN = C("Pokemon Go Trainers Groningen (28980332695).jpg")
PLAYER = C("Pokemon Go Player (28492023276).jpg")
NOTRES = C("Pokemon Go sign, no trespassing.jpg")

REL_BAN = ("rel:C=" + COURT1 + "|判定の委員会（検察のもと）@0.2,0.5;G=" + GO_LOGO + "|ポケモンGO@0.8,0.25;P=" + MELLAT3 + "|イランのプレイヤー@0.8,0.75;"
           "C>G:国内で禁止;G>P:VPNで遊ぶ")
REL_TWIST = ("rel:U=" + TREAS1 + "|アメリカ財務省@0.5,0.18;C=" + COURT2 + "|判定の委員会@0.18,0.75;G=" + GO_LOGO + "|アメリカのゲーム@0.82,0.75;"
             "U>C:制裁（2013年）;C>G:禁止（2016年）;U>G:制裁で正式に届かない")

# ---- つかみ ----
S("m", "normal", "ポケモンGOを、国として初めて\n禁止した国。それはイランだと、\n世界の通信社が報じたの。", AZADI1,
  sec="ポケモン雑学採掘場", label="イランの首都テヘラン")
S("z", "surprise", "国まるごと、\nポケモンGOが禁止なのだ！？", MAP_IR, label="イラン")
S("m", "normal", "しかも禁止の前に、イランは\nゲームの会社に、\nある条件を出していたわ。", SKY1, label="テヘランの町")
S("m", "normal", "ゲームのサーバーを、\nイランの中に置くこと。", SERVER1, label="サーバー（データを置くコンピューター）",
  big="サーバーを国内に", bf="mincho", ans=True)
S("z", "think", "サーバーって、ゲームのデータを\n置いておく、コンピューター\nのことなのだ？", SERVER2, label="サーバーの置き場")
S("m", "think", "そうよ。今日は、国の安全とゲームが\nぶつかった話。どちらの側も笑わずに、\n記録をたどるわね。", AZADI2, label="アザディ・タワー（テヘラン）")
L.append({"type": "op", "w": "m", "t": "ポケモンの深い雑学を掘り出す、\nポケモン雑学採掘場。",
          "say": "ポケモンの深い雑学を掘り出す、ポケモン雑学さいくつじょう。"})

# ---- 導入 ----
S("z", "happy", "めたん、ボクは今日、\n近くの公園で、ジムを3つ\n取ってきたのだ。", SETAGAYA,
  sec="導入　国の安全とゲーム", label="公園で遊ぶ人たち")
S("m", "normal", "公園にポケストップやジムが多いのは、\nどこの国でも同じね。", STOP1, label="ポケストップ（スイスのベルン）")
S("z", "happy", "世界のどこでも遊べるのが、\nポケモンGOのいいところなのだ。", MEXICO, label="メキシコシティのプレイヤー")
S("m", "normal", "ところが2016年の夏。配信が\n始まったばかりのポケモンGOを、\n国の安全の問題として見た国が\nあったの。", GO_LOGO, label="2016年7月に配信")
S("z", "think", "国の安全って、ゲームが\n何か悪いことをするのだ？", "art:137", label="ゲームが国の安全に？")
S("m", "normal", "それを、イランの役所の発表と、\n世界の報道から掘るわ。", TASNIM, label="イランの通信社（タスニム）")
T("本日の採掘", "なぜイランは、ポケモンGOを国ごと禁止したのか？", font="mincho")

# ---- 第一層 ----
T("第一層", "配信されていない国のポケモンGO", sec="第一層　配信されていない国", font="deco",
  x={"head": "ポケストップは1つ\nジムは2つ\nテヘランの公園のポケモンGO", "img": [MELLAT1], "bubble": "1つだけなのだ", "who": "z",
     "post": "2016年8月、イランの首都テヘランの公園で、夕方に約30人がポケモンGOをしていたと、フランスの通信社が伝えました。イランでは正式に配信されておらず、みんなVPNで遊んでいました。公園のポケストップは1つ、ジムは2つ。もとになる地図のデータが少なかったためです。"})
S("m", "normal", "まず、イランの場所から。日本から\n西へ約7700キロ、中東の国よ。", "row:" + MAP_IR + "|イラン>" + SKY2 + "|首都テヘラン")
S("m", "normal", "首都のテヘランには、\n900万人近くが暮らしているの。", MILAD1, label="ミラード・タワー（テヘラン）")
S("z", "surprise", "東京23区と、\nそんなに変わらないのだ。", TRAFFIC, label="テヘランの夜の道")
S("m", "normal", "ポケモンGOは、イランでは\n正式に配信されたことがないの。", GPLAY, label="アプリのお店に並ばなかった")
S("m", "normal", "グーグルのアプリのお店にも、\nイランのアプリのお店にも、\n並ばなかったわ。", YOUTH1, label="テヘランの若い人たち")
S("z", "think", "じゃあ、イランの人は\n遊べなかったのだ？", YOUTH2, label="遊べなかった？")
S("m", "normal", "それでも遊ぶ人はいたわ。\nネットの出入り口を、外国にあるように\n見せるVPNという仕組みを使ってね。", NAVI, label="VPN（外国にいるように見せる）")
S("z", "normal", "外国から遊んでいるふりを\nしたのだ。", GPS, label="外国にいるふり")
S("m", "normal", "町の携帯電話の店では、VPNのカードが\n売られていて、取り締まりも\nほとんどなかったと報じられたわ。", BAZAAR1, label="テヘランのバザール")
S("z", "think", "ゲームで遊ぶだけなのに、\nひと手間かかるのだ。", TAJRISH2, label="テヘランの町")
S("m", "normal", "2016年8月3日の夕方。テヘランの\nメッラト公園では、約30人が\nポケモンGOをしていたの。", MELLAT1, label="メッラト公園（テヘラン）")
S("m", "normal", "伝えたのは、フランスの通信社よ。", MELLAT2, label="フランスの通信社が伝えた")
S("z", "surprise", "公園に30人も\n集まっていたのだ！", MELLAT4, label="夕方の公園に約30人")
S("m", "normal", "でも、その公園にあったポケストップは\n1つ。ジムは2つだけ。", STOP2, label="ポケストップ1つ　ジム2つ", ans=True)
S("z", "sad", "たった1つでは、\nボールがすぐ足りなくなるのだ。", "art:129", label="ボールが足りない")
S("m", "normal", "プレイヤーの不満は、ポケストップの\n少なさ。もとになる地図のデータが、\n少なかったからと伝えられたわ。", AERIAL, label="テヘランの空中写真")
S("z", "think", "地図のデータが少ないと、\nポケストップも少ないのだ。", TAJRISH, label="テヘランの町（タジリーシュ）")
S("m", "normal", "そんなイランで、ポケモンGOに\n最初に注文をつけたのは、\nゲームを受け持つ国の財団だったの。", METRO1, label="テヘランの地下鉄")

# ---- 第二層 ----
T("第二層", "サーバーをイランに置け", sec="第二層　サーバーをイランに置け", font="mincho",
  x={"head": "イランの条件は\n「ポケモンGOの\nサーバーを国内に」", "img": [SERVER3], "bubble": "国内になのだ？", "who": "z",
     "post": "2016年7月、イランの国立コンピューターゲーム財団の会長は、ポケモンGOを認める条件を出しました。主なサーバーをイラン国内に置くこと、ポケストップやジムの場所を財団と相談し、軍や治安の施設を外すこと。守らなければ止める、と。2週間あまり後、イランは国として禁止しました。"})
S("m", "normal", "国立コンピューターゲーム財団。\nゲームに年齢の区分を付けたり、\n売ってよいかを調べたりする所よ。", VALIASR2, label="テヘランの町（ヴァリーアスル通り）")
S("m", "normal", "イスラムの教えを広める組織の、\n下にある財団なの。", IPO, label="イスラムの教えを広める組織（切手）")
S("m", "normal", "2016年7月17日。財団の会長が、\nイランの通信社に、ポケモンGOを\n認める条件を話したわ。", SKY3, label="2016年7月17日")
S("m", "normal", "1つ目は、ゲームのいちばん大事な\nサーバーを、イランの中に置くこと。", SERVER3, label="条件1　サーバーをイランに", ans=True)
S("m", "normal", "2つ目は、ポケストップやジムの場所を、\n財団と相談して決めること。", MELLAT5, label="条件2　場所は財団と相談")
S("m", "normal", "とくに、軍や治安の施設には、\n置かないことよ。", SCUD, label="軍や治安の施設には置かない")
S("z", "think", "軍の基地にジムがあったら、\n困るのだ？", "art:376", label="基地にジム？")
S("m", "normal", "人が集まって、スマホのカメラを\n向けるもの。基地の場所や中の様子が、\n外に出るおそれがあるわね。", SMART, label="スマホのカメラ")
S("m", "normal", "守らなければ、このゲームを止めると、\n会長は言ったの。", COURT2, label="守らなければ止める")
S("m", "normal", "会長の言葉は、イランの市場に\n正式に入りたいなら、\n私たちの決まりを守ること。", BAZAAR2, label="イランの市場に入りたいなら")
S("z", "normal", "決まりを守れば、\n遊べるようになったのだ？", PLAYER, label="決まりを守れば？")
S("m", "normal", "会長自身も、ゲームの会社が応じる\n見込みは低いと、認めていたわ。", HANKE, label="ジョン・ハンケ（ナイアンティックの社長）")
S("m", "normal", "財団は、開発の会社に\nメールを送ったとされるけれど、\n条件を正式に伝えたわけではないと\n報じられたわ。", C("Email Shiny Icon.svg"), label="財団が送ったメール")
S("m", "normal", "実はこの年の5月、イランは\n外国のメッセージアプリにも、\n利用者のデータを国内に移すよう\n求めていたの。", TELEGRAM, label="外国のメッセージアプリ")
S("z", "surprise", "ゲームだけじゃ\nなかったのだ。", METRO2, label="ゲームだけではない")
S("m", "normal", "VPNで遊ぶイランの人の位置の\nデータも、国の外のサーバーに\n送られていたことになるわね。", SERVER2.replace("Data center roof", "Datacenter-telecom"), label="位置のデータは国の外へ")
S("m", "normal", "サーバーが国の外にあると、\nイランの法律が届きにくいの。\nポケモンGOも、同じ考えで見られたのね。", GULF, label="国の外にあるデータ")

# ---- 第三層 ----
T("第三層", "全会一致の禁止", sec="第三層　全会一致の禁止", font="reggae",
  x={"head": "イランの委員会が\nポケモンGOを\n全会一致で禁止", "img": [COURT1], "bubble": "全会一致なのだ", "who": "z",
     "post": "2016年8月5日、イランの検察のもとにある委員会が、ポケモンGOを全会一致で禁止しました。国内で見られなくするサイトやアプリを決める委員会です。理由は安全。仮想と現実を混ぜるゲームは、国と国民の安全に多くの問題を起こしうる、という言葉でした。"})
S("m", "normal", "条件が出てから、2週間あまり。\n8月5日、イランの検察のもとにある\n委員会が、禁止を決めたの。", COURT1, label="2016年8月5日")
S("m", "normal", "国内で見られなくするサイトや\nアプリを決める委員会よ。いくつもの\n役所の代表が集まっているの。", CENSOR1, label="見られなくしたサイトの画面")
S("z", "shock", "ネットで見られなくするものを、\n決めるところなのだ……。", CENSOR2, label="見られなくする")
S("m", "normal", "委員会の事務局長は、全会一致で\n禁止したと、イランの通信社に\n話したわ。", REL_BAN, ans=True)
S("m", "normal", "理由は、安全。仮想と現実を混ぜる\nゲームなので、国と国民の安全に、\n多くの問題を起こしうるという言葉よ。", JUSTICE, label="「安全の面で多くの問題」")
S("z", "think", "安全の問題って、具体的に\n何が危ないのだ？", "art:201", label="何が危ない？")
S("m", "normal", "具体的な中身は、\n示されなかったの。", AZADI3, label="中身は示されなかった")
S("m", "normal", "3日後には、ネットの政策をまとめる\n評議会の事務局長も、位置情報を使う\n技術に懸念があると話したわ。", MILAD2, label="ネットの政策の評議会")
S("m", "normal", "同じようなアプリを出すには、\n文化とイスラムの指導を受け持つ省の、\n許可が要るとも言ったの。", MCIG, label="文化・イスラム指導省")
S("z", "normal", "町の地図の上で人を動かすのが、\n心配だったのだ。", VALIASR1, label="夜のテヘラン")
S("m", "normal", "もっと強い言葉もあったわ。\n強硬派の論者は、こうしたゲームが、\nミサイルの誘導に使われうると言ったの。", MISSILE, label="イランのミサイルの発射（2008年）")
S("z", "shock", "ゲームが、\nミサイルの話になったのだ！？", SKY4, label="テヘラン（2006年）",
  big="ミサイルの誘導？", bf="reggae")
S("m", "normal", "人が集まって、救急車や消防車の\n通り道をふさぐおそれも、\n挙げていたわ。", AMBU1, label="テヘランの救急バイク")
S("m", "normal", "そして、アメリカの会社のゲームを使った\nスパイ。開発したナイアンティックは、\nアメリカの会社よ。", LONDON, label="アメリカの会社のゲーム")
S("m", "normal", "ただ、こうした心配が、ポケモンGOで\n本当に起きたという記録は、\n示されていないの。", AMBU2, label="起きたという記録は無い")

# ---- 第四層 ----
T("第四層", "基地を外した国、宮殿を外した国", sec="第四層　ほかの国の軍と政府", font="dot",
  x={"head": "ペンタゴンの中庭に\nポケモンGOのジム\n禁止はしなかった", "img": [PENT2], "bubble": "中庭にジムなのだ", "who": "z",
     "post": "2016年8月、アメリカの国防総省はポケモンGOを禁止しませんでした。仕事用に配ったスマホに入れないよう呼びかけただけで、報道官は「税金で配った電話は仕事に使ってほしい」。建物の中庭の真ん中にジムがあることも認めました。同じ夏、イスラエル軍は基地の中で、インドネシアは大統領宮殿の敷地で禁止しています。"})
S("m", "normal", "実は、ポケモンGOを安全の問題として\n見たのは、イランだけではないわ。", FEVER1, label="2016年の夏")
S("m", "normal", "7月、イスラエルの軍は、基地の中で\nポケモンGOを使うことを禁じたの。", IDF1, label="イスラエル軍の兵士")
S("m", "normal", "カメラと位置情報で、基地の場所や\n中の写真が漏れるおそれ。偽のアプリで\n情報を抜かれるおそれもあったわ。", IDF2, label="基地の中ではスマホに注意")
S("m", "normal", "インドネシアでは、軍が、\n勤務中に遊ぶことを禁じたの。", TNI, label="インドネシアの軍")
S("m", "normal", "大統領の宮殿も、敷地の中を禁止にして、\nこう言ったわ。ここは大統領の仕事場で、\n遊び場ではない。", MERDEKA1, label="ムルデカ宮殿（ジャカルタ）")
S("z", "normal", "宮殿でポケモンを探すのは、\nさすがにまずいのだ。", MERDEKA2, label="宮殿の衛兵の交代")
S("m", "normal", "国防大臣は、外国の情報機関に\n使われるおそれを口にしたわ。", JAKARTA, label="インドネシア（ジャカルタ）")
S("m", "normal", "遊んでいたフランス人の男性が、\n軍の施設に入って、一時、\n取り押さえられたことも報じられたの。", C("Indonesian Guard of Honor at Istana Merdeka, Jakarta.jpg"), label="インドネシア軍の兵士たち")
S("m", "normal", "クウェートの役所は、宮殿やモスク、\n石油の施設、軍の基地に、カメラを\n向けないよう呼びかけたわ。", "row:" + KUW_MOSQ + "|モスク;" + KUW_OIL + "|石油の施設")
S("m", "normal", "エジプトでは議員が、ポケモンGOは、\nスパイの機関の最新の道具だと言ったの。", EGYPT, label="エジプトの議会")
S("m", "normal", "ロシアでは、上院の議員が、\n悪魔がこのゲームを通って\nやってきたとまで言ったの。", KREMLIN, label="ロシアの上院のある建物")
S("m", "normal", "ロシアで教会の中で遊ぶ動画を上げた\nブロガーが有罪になった話は、\n第14回で掘ったわね。", C("Ekaterinburg, Russia (938696670).jpg"), label="第14回　ロシアのブロガーの裁判")
S("m", "normal", "サウジアラビアでは、昔のポケモンの\nファトワが改めて出たと報じられ、\nすぐに役所が、新しくは出していないと\n打ち消したわ。", "art:133", label="第9回　サウジアラビアのファトワ")
S("z", "think", "ファトワって、イスラムの法学者が\n出す、教えの上での判断のこと\nなのだ？", C("Kuwait City Grand Mosque Interior 01.jpg"), label="ファトワ＝イスラムの法の判断")
S("m", "normal", "そうよ。第9回で掘った、\n2001年に出たポケモンについての\nファトワのことよ。", C("Kuwait City Grand Mosque Exterior Doors.jpg"), label="2001年のファトワ")
S("m", "normal", "では、アメリカの国防総省、\nペンタゴンはどうしたと思う？", PENT1, label="ペンタゴン（アメリカの国防総省）")
S("z", "think", "アメリカの軍なら、\nいちばん厳しく禁止しそうなのだ。", "art:306", label="いちばん厳しい？")
S("m", "normal", "禁止は、しなかったの。仕事用に配った\nスマホに、入れないよう\n呼びかけただけよ。", C("Hand-smartphone-technology-calling.jpg"), label="仕事用のスマホだけ", ans=True)
S("m", "normal", "報道官の言葉は、税金で配った電話は、\n仕事に使ってほしい。", C("Seal of the United States Department of Defense.svg"), label="国防総省の報道官")
S("m", "normal", "そして、建物の中庭の真ん中に、\nジムがあることも認めたわ。", PENT2, label="中庭の真ん中にジム", ans=True)
S("z", "surprise", "ペンタゴンの中庭に、\nジムがあったのだ！", "art:68", label="ペンタゴンのジム")
S("m", "normal", "基地だけ外した国、宮殿だけ外した国、\n仕事のスマホだけ外した国。\nそして、国ごと止めたのがイランよ。", "row:" + C("Flickr - Israel Defense Forces - IDF Elite Units' Soldiers Take Cover in the Elyakim Combat Training Base (2).jpg") + "|基地>" + C("Istana Merdeka nampak jauh - Jakarta.jpg") + "|宮殿>" + MAP_IR + "|国ごと")

# ---- 第五層 ----
T("第五層", "同じ委員会が止めたもの", sec="第五層　同じ委員会が止めたもの", font="fude",
  x={"head": "ポケモンGOの4か月後\n同じ委員会が\nクラッシュ・オブ・クランも禁止", "img": [COC_AD], "bubble": "クラクラもなのだ", "who": "z",
     "post": "2016年12月の終わり、ポケモンGOを禁止したイランの委員会は、クラッシュ・オブ・クランも禁止しました。理由は、暴力と部族どうしの争いをあおり、若者の家庭の暮らしに悪いこと。ポケモンGOは中身ではなく、町で人を動かすことが安全の問題とされたのとは、理由がまるで違いました。"})
S("m", "normal", "イランは、ポケモンGOの前から、\nいくつものゲームを止めてきたの。", BF3, label="バトルフィールド3")
S("m", "normal", "2011年には、アメリカの戦争ゲーム、\nバトルフィールド3を禁止したわ。\nテヘランが舞台になる場面があるの。", C("Tehran skyline may 2007.jpg"), label="舞台になったテヘラン")
S("m", "normal", "そして、ポケモンGOの4か月あと。\n2016年12月の終わりに、同じ委員会が、\nクラッシュ・オブ・クランを禁止したの。", COC_AD, label="クラッシュ・オブ・クランの広告")
S("z", "surprise", "クラクラも、\n止められたのだ！？", COC_ERR, label="イランで出たクラクラの画面")
S("m", "normal", "心理学者の報告をもとに、暴力と、\n部族どうしの争いをあおり、若者の\n家庭の暮らしに悪いという理由よ。", COC_GDC, label="クラッシュ・オブ・クラン")
S("z", "think", "ポケモンGOとは、\n理由がずいぶん違うのだ。", "art:202", label="理由がちがう")
S("m", "normal", "そうね。クラクラは、ゲームの中身が\n問題にされた。ポケモンGOは、外の町で\n人を動かすことが問題にされたの。", ERAM, label="中身か、町か", ans=True)
S("m", "normal", "ゲームのほかでは、バービー人形が、\n1996年に、イスラムの教えに\n反するものとされたわ。", BARBIE, label="バービー人形")
S("m", "normal", "2012年には、警察が、店から\nバービー人形を押収したと\n報じられたの。", C("Guidance Patrol in 2008 (1).jpg"), label="イランの風紀の取り締まり（2008年）")
S("z", "sad", "人形まで、\n取り上げられたのだ……。", "art:39", label="人形も")
S("m", "normal", "では最後に、ポケモンGOを止めた\nこの委員会について、調べて\nわかったことを話すわ。", C("Iranian national flag (tehran).jpg"), label="この委員会について")

# ---- 最深層 ----
T("最深層", "3重のねじれ", sec="最深層　3重のねじれ", font="potta",
  x={"head": "ポケモンGOを止めた\nイランの委員会は\nアメリカの制裁リストに", "img": [TREAS2], "bubble": "制裁されていたのだ", "who": "z",
     "post": "2016年にポケモンGOを禁止したイランの委員会は、その3年前の2013年に、アメリカの財務省の制裁の対象になっていました。理由はネットの検閲。アメリカに制裁された委員会が、アメリカの会社のゲームを止め、そのゲームはアメリカの制裁でイランには正式に届かない。ねじれが3重に重なっていました。"})
S("m", "normal", "2013年5月30日。アメリカの財務省は、\nこの委員会を、制裁の対象に\n加えていたの。", TREAS2, label="アメリカの財務省", ans=True)
S("m", "normal", "理由は、ネットの検閲。国民が\n見られるものを\n狭めているという判断よ。", CENSOR3, label="理由はネットの検閲")
S("z", "shock", "アメリカに制裁された委員会が、\nアメリカのゲームを\n止めたのだ！？", TREAS1, label="アメリカ財務省",
  big="制裁された委員会", bf="potta")
S("m", "normal", "しかもそのゲームは、もともとイランでは\n正式に遊べない。アップルのアプリの\nお店も、イランでは開かれていないの。", APPSTORE, label="アップルのアプリのお店")
S("m", "normal", "2017年には、アップルが、制裁を\n理由に、イランの会社のアプリを、\nお店から取り下げたと報じられたわ。", APPLE_IR, label="イランのアップル製品の店")
S("z", "think", "制裁で届かないゲームを、\n制裁された委員会が\n禁止した……。", REL_TWIST)
S("m", "normal", "ねじれが3重に重なっているの。\nゲームの外の、国と国の争いの\n真ん中に、ポケモンGOがいたのね。", "art:25", label="国と国の争いの真ん中に")
S("m", "normal", "どちらの国の言い分が正しいかは、\nここでは決めないわ。記録に残る\n事実だけを並べたの。", C("Vista de Teherán desde la Torre Milad, Irán, 2016-09-17, DD 74.jpg"), label="2016年のテヘラン")
S("m", "normal", "ナイアンティックが、この禁止に\n答えたのか。探したけれど、伝えた\n記事は見つからなかったわ。", GRONINGEN, label="答えた記事は見つからない")
S("m", "normal", "禁止が解かれたという報道も、\n見つからなかったの。", NOTRES, label="解除の報道も見つからない")
S("z", "think", "イランの公園で、今もポケモンを\n探す人は、いるのだ？", LALEH1, label="ラーレ公園（テヘラン）")
S("m", "normal", "それも、確かめられる記録はないわ。\nでも、30人が集まったメッラト公園は、\n今も町の人の憩いの場よ。", MELLAT3, label="メッラト公園（2025年）")

# ---- まとめ ----
S("m", "think", "今日の話をまとめると、ポケモンGOは\nイランで、ゲームの中身ではなく、\nデータと場所の問題として止められた。", LALEH2, label="今日のまとめ", sec="まとめ")
S("m", "normal", "求められたのは、サーバーを国内に\n置くこと。それができないなら、\n国ごと止めたのよ。", C("Azadi Tower at night II.jpg"), label="サーバーを国内に")
S("m", "normal", "ほかの国は、基地や宮殿だけを外して、\n折り合いをつけたの。", C("Flickr - Israel Defense Forces - IDF Elite Units' Soldiers Take Cover in the Elyakim Combat Training Base (18).jpg"), label="イスラエル軍の訓練の基地")
S("z", "normal", "ボクの場所がわかっても困らないけれど、\n国にとっては、そうじゃないのだ。", CENTRAL, label="場所がわかるゲーム")
S("m", "normal", "地図の上で人を動かすゲームだから、\n国の目には、ただの遊びに\n見えなかったのね。", C("Azadi Tower at night in low angle.jpg"), label="ただの遊びには見えない")
S("z", "normal", "今日の採掘はここまでなのだ。\nチャンネル登録も、よろしくなのだ。", "art:94", label="今日の採掘はここまで")
L.append({"type": "ed"})

SAY = {"日本から": "にほんから", "国ごと": "くにごと"}
KANA = {}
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
    "no": 31,
    "title": "ポケモンGOを国として初めて禁止したイラン、条件は「サーバーを国内に置け」だった。",
    "neta": "（新規）イランがポケモンGOを国として初めて禁止した",
    "thumb": {"layout": "v2", "pre": "ポケモンGOを国ごと", "big": ["イランが", "禁止"], "hl": 1, "hl_color": "red",
              "fonts": ["mincho", "potta"], "pre_font": "maru", "pre_size": 58, "back": SKY1,
              "photo": MELLAT1, "photo_label": "テヘランの公園", "chara": None, "big_w": 600,
              "sticker": {"img": "art:25", "h": 260, "x": 470, "y": 420}},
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
