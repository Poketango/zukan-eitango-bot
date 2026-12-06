import json, os
# 第026回 台本（「正式ライセンス」を名乗った中国の偽ポケモンゲーム、賠償23億円の判決。）
# 2026-12-06 定期作業で作成。ネタ帳「中国ではポケモンGOのパクリゲームが生まれた」から、裁判まで掘った。
# 裏取り（2つ以上の出典で照合）：
#   一審判決 2024-07-12、深セン市中級人民法院、1.07億元（約23.4億円、1元=21.89円）、麦馳に支払い、ほか3社に一部の連帯責任、
#     2社が控訴、提訴 2021-12-03：株式会社ポケモン 2024-09-13 発表、AUTOMATON、GamesRadar、騰訊新聞
#   請求額5億元、被告6社：中南文化の公告（SCMP 2022-09）、中国新聞網 2022-09-01
#   宣伝「复刻经典」「高度还原」「正版授权」、宣伝画像のサトシ・ピカチュウ・ミジュマル・ポカブ：澎湃（法院の投稿）、China Daily 2025-04-27、AUTOMATON
#   侵害の中身（キャラ・主人公・マップが一つずつ対応、数値の体系が同じ）、著作権法と不正競争防止法：GCORES、NatLawReview、南方網
#   被告の言い分（遊び方のルールは著作権で守られない）、二審の法院が示した別の判例：澎湃、China Daily
#   二審 2024-12-18 広東省高級人民法院、調停、WIPO の調停人：株式会社ポケモン 2025-02-19 発表、China Daily、南方網
#   謝罪声明（2015年7月から配信、全配信停止、法治日報と澎湃新聞に掲載、2025-02-12）：株式会社ポケモンの PDF（中国語原本と参考訳）
#   調停の金額は非公表：株式会社ポケモン、China Daily、Game*Spark
#   売上（2016年12月の単月3000万元超、累計3億元超、2018年8494万元）、値尚互動の買収8.7億元、2017年の収入3.35億元・純利益1.22億元・41.6%、
#     2019年末の司法競売：中国新聞網（証券時報）2022-09-01、騰訊新聞 2024-09-13
#   ポケモンGOと中国（微博のうわさ、外交部の答え、2017年1月のARゲームの審査の停止、グーグルの遮断）：ロイター 2016-07、CS Monitor 2017-01-10、RFA
#   城市精霊GO（深センの会社、iOS無料1位、サーバー10倍、ピカチュウに似たアイコン）：China Daily 2016-07-15、IANS、unwire、SoraNews24
#   中国語の正式名（2016年2月）、サン・ムーンが初の中国語対応：GAME Watch 2016-02-27、科技新報
#   香港の抗議（2016年5月、比卡超の名前）：SoraNews24、Japan Times、澎湃
L = []
def S(w, face, t, img=None, **kw):
    d = {"w": w, "face": face, "t": t}
    if img: d["img"] = img
    d.update(kw); L.append(d)
def T(sub, t, sec=None, **kw):
    L.append({"type": "title", "sub": sub, "t": t, **({"sec": sec} if sec else {}), **kw})

# 実物の画像（記事の画像はゲームの実物の画面として使う）
STORE = "game_store.jpg"     # AUTOMATON 2024-09-17 の記事に載ったアプリストアの画面
STORE_AD = STORE + "@crop=0.0,0.38,1.0,0.92"
STORE_TOP = STORE + "@crop=0.0,0.0,1.0,0.2"
G_ASH = "game_ash.jpg"         # Game*Spark 2025-02-21 の記事に載ったゲームの画面
G_BATTLE = "game_battle.jpg"
G_GACHA = "game_gacha.jpg"
# 公式発表と謝罪声明（株式会社ポケモンのサイトから。台本と同じフォルダ）
D345 = "doc_345_title.png"; D345M = "doc_345_money.png"; D345A = "doc_345_appeal.png"
D352 = "doc_352_title.png"; D352P = "doc_352_paper.png"
JA_START = "doc_ja_start.png"; JA_BIN = "doc_ja_binjo.png"; JA_OWABI = "doc_ja_owabi.png"; JA_SIGN = "doc_ja_sign.png"
CN_TOP = "doc_cn_top.png"; CN_SEAL = "doc_cn_seal.png"
# コモンズ（2026-12-06 に Chrome のコモンズのタブで実在と作者・ライセンスを確かめた）
GO = "commons:Pokémon GO logo.svg"
RELMAP = "commons:Pokémon Go Release Map.svg"
LONDON = "commons:Pokémon GO - London Massive Lure Party - July 23, 2016 01.jpg"   # Jwslubbock CC BY-SA 4.0
SETA = "commons:Pokemon Go Setagaya Park Tokio.jpg"                               # Brian Miller CC BY 2.0
GFW = "commons:Topology of the Chinese firewall.svg"                              # torproject.org CC BY 3.0 us
GMAP = "commons:Google Maps icon (2015-2020).svg"                                 # パブリックドメイン
VPN = "commons:Virtual Private Network overview.svg"                              # Ludovic.ferre CC BY-SA 4.0
REUTERS = "commons:Thomson Reuters logo.svg"                                      # パブリックドメイン
BJ = "commons:Jingshan View of Beijing CBD - Flickr.jpg"                          # CC0
SZ5 = "commons:Shenzhen Skyline from Futian District5.jpg"                        # Huangdan2060 CC BY 3.0
SZ18 = "commons:Skyline of Futian District in 2018.5.jpg"                         # Sparktour CC BY-SA 4.0
SZPANO = "commons:The panorama of Futian Shenzhen.jpg"
SZCOURT = "commons:深圳市中级人民法院大楼.jpg"                                      # Lhzss8 CC BY-SA 4.0
SZCOURT2 = "commons:深圳市中级人民法院，刑事审判区.jpg"                             # Lhzss8 CC BY-SA 4.0
INSIG = "commons:P.R.C Court Insignia.svg"                                        # パブリックドメイン
CROOM = "commons:China court room.jpg"                                            # Ptrump16 CC BY-SA 4.0
MEDI = "commons:China court family mediation room.jpg"                            # Ptrump16 CC BY-SA 4.0
WIPOGD = "commons:WIPO Arbitration and Mediation Center and the Guangdong High People’s Court Sign Cooperation Agreement.jpg"  # WIPO CC BY 2.0
WIPO = "commons:WIPO Headquarters in Autumn.jpg"                                  # Emmanuel Berrod CC BY-SA 4.0
GZ = "commons:Guangzhou Skyline 20210522-01.jpg"                                  # 中少 CC BY-SA 4.0
TIANHE = "commons:Tianhe CBD.jpg"                                                 # CC BY-SA 4.0
KHOR = "commons:Khorgas gate.jpg"                                                 # Voidvector CC BY-SA 4.0
SZSE = "commons:Shenzhen Stock Exchange 2014.jpg"                                 # Jay Sterling Austin CC BY 2.0
JIANGYIN = "commons:望江楼眺望江阴市区 2017冬.jpg"                                   # 白色瑰宝 CC BY-SA 4.0
CJOY = "commons:2013 ChinaJoy Entrance queue.JPG"                                 # JuneAugust CC BY-SA 4.0
HQB = "commons:Huaqiangbei July 2024 (1).jpg"
SUBWAY = "commons:Passenger waiting at L19 Ping'anli Station with smartphone (20220730114354).jpg"
HUAWEI = "commons:Huawei AppGallery.svg"                                          # パブリックドメイン
APPST = "commons:App Store icon.webp"                                             # CC0
TENCENT = "commons:Tencent Seafront Tower in Dec2020.jpg"                         # Charlie fong CC BY-SA 4.0
TENLOGO = "commons:Tencent Logo.svg"                                              # パブリックドメイン
HKHUB = "commons:Pokemon Hub HK TST 20180316.jpg"                                 # Achanhk CC BY-SA 4.0
HKHUB2 = "commons:Pokemon Hub HK TST 20171215.jpg"                                # Achanhk CC BY-SA 4.0
CHATER = "commons:HK Chater Garden Plaza.jpg"                                     # WiNG CC BY 3.0
DS = "commons:Nintendo-3DS-AquaOpen.jpg"                                          # Evan-Amos パブリックドメイン
ALOLA = "commons:Alola Map.png"                                                   # CC0
COPY = "commons:Copyright.svg"                                                    # パブリックドメイン
GAVEL = "commons:Legal Gavel (27571702173).jpg"                                   # Blogtrepreneur CC BY 2.0
RMB = "commons:RMB3-5yuan-A.jpg"                                                  # パブリックドメイン
PCMEGA = "commons:Mega Tokyo Pokémon Center 1.jpg"                                # Maplestrip CC BY 3.0
CDAILY = "commons:China Daily logo.jpg"                                           # パブリックドメイン

REL_SUE = ("rel:P=" + PCMEGA + "|株式会社ポケモン@0.17,0.42;C=" + SZCOURT + "|深セン市　中級人民法院@0.83,0.42;P>C:訴えた（2021年12月）")
REL_DEF = ("rel:M=" + GZ + "|広州の麦馳　（作った会社）@0.17,0.2;F=" + KHOR + "|ホルゴスの方馳　（子会社）@0.5,0.2;Z=" + SZ18
           + "|深センの値尚互動　（配信の会社）@0.83,0.2;J=" + JIANGYIN + "|中南文化　（値尚互動の親会社）@0.83,0.78;J>Z:8.7億元で買った")
REL_JUDGE = ("rel:C=" + SZCOURT2 + "|深センの裁判所@0.5,0.17;M=" + TIANHE + "|麦馳@0.17,0.75;O=" + HQB + "|ほかの3社@0.83,0.75;C>M:1.07億元を払え;C>O:一部を一緒に払え")
REL_UP = ("rel:A=" + SZCOURT + "|一審　深センの裁判所@0.17,0.42;B=" + WIPOGD + "|二審　広東省の高級人民法院@0.83,0.42;A>B:2社が控訴")
ROW_RULE = "row:art:25|ピカチュウの絵＝守られる;sil:art:25|捕まえて戦う遊び方＝ルール"

# ---- つかみ ----
S("m", "normal", "ポケモンそっくりのスマホのゲームが、\n中国で、何年も配信されていたの。", STORE_AD,
  sec="ポケモン雑学採掘場", label="実際のゲームの宣伝画像")
S("m", "normal", "宣伝の言葉は、高度に再現、\nそして、正式なライセンス。", STORE_TOP, label="正版授権＝正式なライセンス")
S("z", "surprise", "本物の、\nポケモンなのだ？", "sil:art:25", label="本物？")
S("m", "normal", "うそよ。株式会社ポケモンが訴えて、\n裁判所が命じた賠償は、約23億円。", D345M, label="株式会社ポケモンの発表（2024年9月）", ans=True)
S("z", "shock", "23億円！？", "art:35", label="23億円")
L.append({"type": "op", "w": "m", "t": "ポケモンの深い雑学を掘り出す、\nポケモン雑学採掘場。",
          "say": "ポケモンの深い雑学を掘り出す、ポケモン雑学さいくつじょう。"})

# ---- 導入 ----
S("m", "normal", "ずんだもん、ポケモンGOって、\n世界のどこでも遊べると思う？", LONDON,
  sec="導入　ポケモンGOが無い国", label="ポケモンGOに集まる人（ロンドン、2016年7月）")
S("z", "happy", "どこでもなのだ。\nボクのスマホにも、入ってるのだ。", GO, label="ポケモンGO")
S("m", "normal", "それが、中国では、\n今も配信されていないの。", RELMAP, label="ポケモンGOが配信されている国と地域")
S("z", "surprise", "人がいちばん多い国の\nひとつなのに、なのだ？", BJ, label="北京の中心部")
S("m", "normal", "その本物が無い場所で、\nそっくりのゲームが、何年も稼いでいた。\n今日はその裁判の話よ。", STORE + "@crop=0.3,0.4,0.66,0.9", label="そっくりのゲームの画面")
T("本日の採掘", "偽物のポケモンは、いくら稼ぎ、いくら払ったのか？", font="mincho")

# ---- 第一層 ----
T("第一層", "ポケモンGOが来なかった国", sec="第一層　ポケモンGOが来なかった国", font="dot",
  x={"head": "ポケモンGOは\n中国で配信されていない\n理由は「地図」", "img": [GMAP], "bubble": "地図が問題なのだ？", "who": "z",
     "post": "ポケモンGOは、今も中国本土では配信されていません。2016年には「アメリカと日本が中国の軍事基地を探るためのゲームだ」といううわさがネットで広まり、2017年には、中国のゲームの業界団体が、地理情報の安全を理由にARゲームの審査をしばらく止めると発表しました。"})
S("m", "normal", "ポケモンGOが世界で始まったのは、\n2016年の7月。", SETA, label="ポケモンGOの公園（東京・世田谷、2016年）")
S("m", "normal", "ポケモンGOは、場所を調べるのに、\nグーグルの地図の仕組みを使っていたわ。", GMAP, label="グーグルの地図")
S("m", "normal", "でも中国では、グーグルのサービスが\n国の仕組みで止められているの。", GFW, label="中国のネットの検閲の仕組み（図）")
S("z", "think", "じゃあ、中国の人は、\n遊べなかったのだ？", SUBWAY, label="中国の人は？")
S("m", "normal", "遊ぶには、外国のネットにつなぐ仕組みや、\n位置をごまかすアプリが要ったそうよ。", VPN, label="外国のネットにつなぐ仕組み（VPN）")
S("m", "normal", "しかも、ちょうどそのころ、中国のSNSで、\nあるうわさが広まったの。", REUTERS, label="ロイター通信が伝えた（2016年7月）")
S("m", "normal", "ポケモンGOは、アメリカと日本が、\n中国の秘密の軍事基地を探すための\nゲームだ、って。", "sil:" + GO, label="ネットで広まったうわさ", big="軍事基地を探すゲーム", bf="mincho")
S("m", "normal", "戦争になったら、ゲームで集めた場所に\nミサイルを撃ち込まれる、という\n書き込みまで出回ったそうよ。", "commons:Google Maps icon (2020).svg", label="SNSの書き込み（ロイターの報道）")
S("z", "shock", "ゲームで、基地を\n探すのだ！？", "art:54", label="基地を探す？")
S("m", "normal", "外国の記者に聞かれた中国の外務省は、\n報道は知らない、こういうゲームに\n興味はない、と答えただけだった。", "commons:Skyline of Beijing CBD from the southeast (20210907094201).jpg", label="中国の外務省の答え（北京）")
S("m", "normal", "でも2017年の1月、中国のゲームの業界団体が、\n現実の景色に重ねるARのゲームの審査を、\nしばらく止めると発表したわ。", SZPANO, label="2017年1月　ARゲームの審査を止める")
S("m", "normal", "理由は、地理の情報の安全と、\n道路や遊ぶ人の安全だったの。", SZ5, label="理由は地理の情報の安全")
S("z", "think", "本物が入れないなら、\nだれかが、まねするのだ……。", "art:570", label="だれかがまねする？")
S("m", "normal", "そのとおり。2016年の7月、\n中国のアイフォンの無料ゲームの1位は、\n城市精霊GOという、別のゲームだった。", APPST, label="中国のApp Storeの無料1位（2016年7月）")
S("z", "think", "名前にまで、\nGOがついてるのだ。", "art:353", label="名前にもGO")
S("m", "normal", "深センの会社が作った、\n地図の上で怪物を捕まえて育てるゲームよ。\nアイコンは、黄色いネズミみたいなキャラ。", "sil:art:172", label="アイコンは黄色いキャラ")
S("m", "normal", "遊ぶ人が一気に増えて、\n会社は、サーバーを\n10倍ほどに増やしたそうよ。", "commons:Huaqiangbei&Shennan Cross2021.jpg", label="深センの華強北")
S("m", "normal", "作った人は、任天堂の大ファンで、\n弁護士から手紙が来ても構わないと\n答えていたわ。", "art:571", label="作った人の答え")
S("z", "shock", "開き直ってるのだ！", "art:79", label="開き直り")
S("m", "normal", "2019年には、中国でいちばん大きい\nゲームの会社、テンセントまで、\nよく似たゲームを出したわ。", TENCENT, label="テンセントの本社（深セン）")
S("m", "normal", "一起来捉妖、みんなで妖怪を捕まえよう、\nという名前で、海外のメディアには、\nほとんど全部まねしていると書かれたの。", TENLOGO, label="テンセント「一起来捉妖」（2019年）")
S("z", "think", "大きい会社まで、\nまねするのだ……。", "art:202", label="大きい会社まで")
S("m", "normal", "でも、今日の本題は、これより\nずっと大胆なゲームよ。", HQB, label="もっと大胆なゲーム")

# ---- 第二層 ----
T("第二層", "正式ライセンスのうそ", sec="第二層　正式ライセンスを名乗ったゲーム", font="deco",
  x={"head": "中国のスマホゲーム\n「口袋妖怪 復刻」は\nサトシまで出てきた", "img": [STORE_AD], "bubble": "そのまんまなのだ", "who": "z",
     "post": "中国のスマホゲーム「口袋妖怪：复刻」は2015年7月から配信されました。宣伝の言葉は「高度に再現」「正式なライセンス」。アプリストアの宣伝画像には、サトシ、ピカチュウ、ミジュマル、ポカブ。もちろん株式会社ポケモンの許しはありませんでした。"})
S("m", "normal", "ゲームの名前は、口袋妖怪、復刻。\n口袋妖怪は、昔、中国のファンが\nよく使っていたポケモンの呼び名よ。", STORE + "@crop=0.0,0.0,1.0,0.12", label="口袋妖怪＝ポケットの妖怪")
S("z", "think", "復刻って、\nどういう意味なのだ？", "art:137", label="復刻とは？")
S("m", "normal", "昔の名作を、作り直して\nもう一度出す、という意味よ。\n本物の続きのような名前ね。", "art:233", label="復刻＝昔の名作を作り直す")
S("m", "normal", "配信が始まったのは、2015年の7月。\nあとで会社が出した、謝罪の声明に\nそう書いてあるわ。", JA_START, label="謝罪声明の参考訳（株式会社ポケモンのサイト）")
S("m", "normal", "これが、アプリのお店に出ていた\n実際の宣伝の画像。", STORE, label="アプリのお店の画面（179万回ダウンロード）")
S("m", "normal", "上の数字を見て。ダウンロードは179万回。\nこれは、このお店1つだけの数字よ。", STORE + "@crop=0.15,0.08,0.75,0.15", label="ダウンロード179万回", mark=[0.3, 0.5, 0.2])
S("z", "surprise", "サトシとピカチュウなのだ！\nそれに、ミジュマルとポカブ。\nBWの御三家なのだ！", "row:art:501|ミジュマル;art:25|ピカチュウ;art:498|ポカブ", label="宣伝画像にいたポケモン")
S("m", "normal", "ゲームの中も、こうよ。\nサトシと、カスミと、オーキド博士。", G_ASH, label="ゲームの中の画面")
S("m", "normal", "博士が、男の子か、女の子かを\n聞いてくるところまで、本物そっくりなの。", G_ASH + "@crop=0.3,0.65,1.0,1.0", label="「男の子かな？女の子かな？」")
S("z", "think", "ルビサファの博士も、\n同じことを聞いてきたのだ……。", "art:255", label="ルビサファの始まりと同じ")
S("m", "normal", "対戦の画面も、ほら。\nシゲルが、ゼニガメを出してくる。", G_BATTLE, label="「小茂（シゲル）はゼニガメを出した」")
S("m", "normal", "別の画面には、いろんな地方の\n御三家が、ずらりと並んでいたわ。", G_GACHA, label="フシギダネ、チコリータ、キモリ…")
S("z", "happy", "キモリがいるのだ。\nボク、ルビサファは\nキモリで始めたのだ。", "art:252", label="キモリ")
S("m", "normal", "フシギダネも、キモリも、ツタージャも。\n地方のちがう御三家が、\nひとつの画面に並んでいるのよ。", G_GACHA + "@crop=0.0,0.25,1.0,0.8", label="地方のちがう御三家が並ぶ")
S("m", "normal", "宣伝の言葉は、名作を復刻、\n高度に再現、それに、正式なライセンス。", "art:150", label="復刻経典、高度還原、正版授権")
S("z", "think", "正式なライセンスって、\n株式会社ポケモンが、\n許したってことなのだ？", PCMEGA, label="株式会社ポケモンが許した？")
S("m", "normal", "許していないわ。\nだから、これが後で、\n大きな問題になるの。", COPY, label="許していない", ans=True)

# ---- 第三層 ----
T("第三層", "偽物は、いくら稼いだのか", sec="第三層　偽物は、いくら稼いだのか", font="train",
  x={"head": "偽物のポケモンゲーム\n1か月の売り上げが\n3000万元を超えた", "img": [SZSE], "bubble": "本物みたいに稼いだのだ", "who": "z",
     "post": "中国の報道によると、ポケモンそっくりのゲーム「口袋妖怪：复刻」は、2016年12月の1か月だけで3000万元以上を売り上げ、配信から1年余りで累計3億元を超えました。配信していた会社は、上場企業に8.7億元で買われています。"})
S("z", "think", "でも、偽物なんて、\nだれも遊ばないのだ？", CJOY, label="だれも遊ばない？")
S("m", "normal", "それが、中国の報道によると、\n2016年の12月の1か月だけで、\n3000万元以上を売り上げたの。", RMB, label="1か月で3000万元以上")
S("m", "normal", "当時のお金で、約5億円ね。\n配信から1年あまりで、\n売り上げは3億元を超えた。", SZ18, label="1年あまりで3億元超", big="1か月で約5億円", bf="mincho")
S("z", "shock", "それはもう、\n大ヒットなのだ！", "art:143", label="大ヒット")
S("m", "normal", "このゲームを配信していた深センの会社は、\n値尚互動。2016年の4月、\nこの会社が丸ごと買われたの。", "commons:Commercial area of futian to east2020.jpg", label="深センの福田区")
S("m", "normal", "買ったのは、深センの証券取引所に\n株を出している、中南文化という会社。\n値段は、8.7億元よ。", SZSE, label="深セン証券取引所")
S("z", "surprise", "8.7億元って、\n日本円だと、いくらなのだ？", "art:236", label="8.7億元は？")
S("m", "normal", "当時のお金で、約140億円。\nその会社の売り上げの多くを、\nこのポケモンの偽物が稼いでいたのよ。", "commons:Shenzhen Stock Exchange in Shenzhen GuangDong China.jpg", label="約140億円", big="約140億円", bf="mincho")
S("z", "think", "偽物のポケモンで稼ぐ会社に、\nそんな値段がついたのだ……。", JIANGYIN, label="中南文化の本社がある江蘇省の江陰")
S("m", "normal", "2017年、値尚互動の利益は1億2200万元。\n親の中南文化の利益の、\n4割以上をひとりで稼いでいたわ。", REL_DEF, label="会社どうしの関係")
S("m", "normal", "2018年になっても、このゲームだけで、\n8494万元を売り上げていたわ。", "commons:Marketplace at Huaqiangbei, Shenzhen — 1.jpg", label="2018年も8494万元")
S("m", "normal", "でもその後、値尚互動の株は、\n2019年の終わりに、\n裁判所の競売にかけられたの。", "commons:Shenzhen Stock Exchange 2.jpg", label="2019年末　値尚互動の株が競売に")
S("z", "surprise", "偽物で稼いだ会社が、\n先に売りに出されたのだ。", "art:52", label="先に売りに出された")
S("m", "normal", "ちなみに、作った会社の子会社は、\nカザフスタンとの国境の町、\nホルゴスにあったの。", KHOR, label="ホルゴスの国境の門（新疆ウイグル自治区）")
S("z", "think", "どうして、\nそんな遠くの町なのだ？", "commons:Chinese-Kazakh Khorgas border.jpg", label="中国とカザフスタンの国境")
S("m", "normal", "ホルゴスは、当時、税金がとても安い町で、\n映画やネットの会社が、\nたくさん籍を置いていたの。", "commons:G30 map.svg", label="ホルゴス＝中国の西の端")

# ---- 第四層 ----
T("第四層", "ルールか、表現か", sec="第四層　ルールは守られない？", font="reggae",
  x={"head": "偽物のポケモンゲーム\n「遊び方のルールは\n著作権で守られない」", "img": [CROOM], "bubble": "言い訳なのだ？", "who": "z",
     "post": "株式会社ポケモンは2021年12月、中国の6社を訴えました。被告の会社は「ゲームの遊び方のルールは著作権では守られない」と反論。裁判所は、キャラクターや主人公、マップが一つずつ対応し、数値の体系まで同じだとして、著作権の侵害と不正競争を認めました。"})
S("m", "normal", "株式会社ポケモンが訴えたのは、\n2021年の12月3日。\n深センの裁判所よ。", REL_SUE, label="訴え（2021年12月3日）")
S("z", "think", "中級人民法院って、\nなんなのだ？", INSIG, label="中級人民法院とは？")
S("m", "normal", "中国の裁判所は、下から、基層、中級、\n高級、最高の4段。大きな事件は、\n2段目の中級から始まることがあるの。", SZCOURT + "@crop=0.0,0.25,1.0,0.75", label="中級は下から2段目")
S("m", "normal", "相手は、作った会社や配信した会社など\n6社。求めた賠償は、5億元。\n判決のころのお金で、約110億円よ。", SZCOURT, label="深セン市中級人民法院", big="請求5億元", bf="mincho")
S("z", "happy", "そっくりなんだから、\nすぐに勝てるのだ。", "art:7", label="すぐ勝てる？")
S("m", "normal", "それが、被告の会社は、こう言い返したの。\nゲームの遊び方のルールは、\n著作権では守られない。", CROOM, label="中国の法廷（イメージ）")
S("z", "think", "ルールって、\nどういうことなのだ？", "art:63", label="中国の裁判所の紋章")
S("m", "normal", "モンスターを捕まえて、育てて、戦わせる。\nこういう遊び方そのものは、\nだれでも使っていいアイデアなの。", ROW_RULE, label="絵は守られる、遊び方は自由")
S("m", "normal", "だから、遊び方が似ているだけなら、\nまねにはならない、という言い分ね。", "art:134", label="遊び方が似ているだけ？")
S("z", "think", "でも、サトシとピカチュウが\n出てきたら、遊び方どころじゃ\nないのだ。", "art:6", label="サトシとピカチュウまで")
S("m", "normal", "裁判所も、そう見たわ。キャラクターも、\n主人公も、マップも、本物と\n一つずつ対応している。", G_BATTLE + "@crop=0.0,0.0,0.6,1.0", label="一つずつ対応している")
S("m", "normal", "強さの数字の組み立てまで同じ。\nそれは、ルールではなく、物語の表現を\nまねしたものだと判断したの。", "art:149", label="数字の組み立てまで同じ")
S("m", "normal", "それに、正式なライセンスと書いて\n人を呼んだのは、ずるい競争、\nつまり不正競争にもなる、とされたの。", STORE + "@crop=0.0,0.06,1.0,0.14", label="うその宣伝は不正競争")
S("m", "normal", "判決は、2024年の7月12日。", GAVEL, label="一審判決（2024年7月12日）")
S("m", "normal", "作った会社に、1億700万元の\n賠償を命じたわ。\n約23億4000万円よ。", REL_JUDGE, label="判決が命じたこと", ans=True)
S("z", "shock", "5億元の請求の、\n2割くらいなのだ。\nそれでも、23億円なのだ！", "art:25", label="請求の約2割", big="賠償 23億円", bf="mincho")
S("m", "normal", "株式会社ポケモンは、この判決を、\n9月に日本語でも発表したわ。", D345, label="株式会社ポケモンの発表（2024年9月13日）")
S("z", "happy", "日本の会社が、中国の裁判所で、\nちゃんと勝ったのだ。", "art:248", label="中国の裁判所で勝った")

# ---- 最深層 ----
T("最深層", "本物より先に来た偽物", sec="最深層　本物より先に来た偽物", font="mincho",
  x={"head": "偽物のポケモンゲームは\n本物の中国語版より\n1年以上早かった", "img": [DS], "bubble": "偽物が先なのだ", "who": "z",
     "post": "偽物のポケモンゲーム「口袋妖怪：复刻」の配信は2015年7月。本物のポケモンのゲームが初めて中国語に対応したのは、2016年11月の『サン・ムーン』でした。中国語の正式な名前が決まったのも2016年。偽物のほうが、1年以上早く中国語で遊ばれていたのです。"})
S("z", "think", "でも、どうして偽物が、\nそんなに売れたのだ？", HKHUB2, label="どうして売れた？")
S("m", "normal", "ここに、もうひとつ\n大事な日付があるの。", "art:251", label="大事な日付")
S("m", "normal", "本物のポケモンのゲームが、初めて\n中国語に対応したのは、2016年の11月。\nサン・ムーンよ。", ALOLA, label="サン・ムーンのアローラ地方")
S("z", "surprise", "偽物は、2015年の7月から\n配信されていたのだ。", DS, label="本物の中国語版は2016年11月", big="偽物が先", bf="mincho")
S("m", "normal", "そう。偽物のほうが、\n1年以上も早く、\n中国語で遊ばれていたの。", "row:" + STORE_TOP + "|偽物　2015年7月>" + ALOLA + "|本物の中国語版　2016年11月", label="偽物が先だった", ans=True)
S("m", "normal", "中国語の正式な名前も、\n2016年の2月に、やっと決まったわ。\n精霊、宝可夢、という書き方ね。", "art:722", label="正式な名前は「精霊宝可夢」")
S("m", "normal", "香港では、ピカチュウの呼び名が\n北京の発音に合わせて変わることに、\n抗議の行進まで起きたの。", CHATER, label="香港の遮打花園（行進の出発点）")
S("m", "normal", "それまでの香港の呼び名は、ベイカーチウ。\n広東語で、ピカチュウに近い読み方よ。", "art:26", label="香港の呼び名はベイカーチウ")
S("m", "normal", "2016年の5月、20人ほどが、日本の総領事館まで\n歩いて、名前を変えないでと訴えたわ。", "commons:HK Central Chater Garden Umbrella a.jpg", label="遮打花園から日本の総領事館へ")
S("z", "sad", "ピカチュウの名前で、\nデモまで起きたのだ。", "art:25^art:26", label="名前でデモ")
S("z", "think", "名前が決まる前から、\n偽物が稼いでいたのだ……。", HKHUB, label="香港のポケモンの店（2018年）")
S("m", "normal", "本物が来る前の、空いていた場所に、\n偽物が先に住みついていたのよ。", "art:200", label="空いていた場所に偽物")

# ---- 最深層（つづき）判決のあと ----
S("m", "normal", "話を裁判に戻すわ。\n作った会社たちは、判決を不服として、\n上の裁判所に控訴したの。", REL_UP, label="控訴", sec="最深層　判決のあと")
S("m", "normal", "控訴したのは、ゲームを作った広州の麦馳と、\nホルゴスにある子会社の、2社よ。", D345A, label="2社が控訴（株式会社ポケモンの発表）")
S("m", "normal", "2024年12月18日の二審では、\n広東省の高級人民法院の院長、\nつまり裁判所のトップが、裁判長を務めたわ。", WIPOGD, label="広東省高級人民法院とWIPOの協力の調印式")
S("m", "normal", "二審の裁判所は、両方の会社に、\n別のゲームの裁判の判決を、\n参考として見せたそうよ。", "commons:Courtroom One Gavel - Flickr - Joe Gratz.jpg", label="別の裁判の判決を見せた")
S("m", "normal", "ルールだけなら著作権では守られない。\nでも、見た目だけ替えたゲームは、\n不正競争の法律で裁く、という判決よ。", "art:132", label="見た目だけ替えたゲームは不正競争")
S("z", "think", "メタモンみたいに、\n見た目だけ替えても、\nだめってことなのだ。", "sil:art:132", label="見た目だけ替えてもだめ")
S("m", "normal", "話し合いには、スイスのジュネーブにある\n世界知的所有権機関、WIPOから、\n調停をする人まで呼ばれたの。", WIPO, label="世界知的所有権機関（ジュネーブ）")
S("z", "think", "世界の機関まで\n出てきたのだ。", MEDI, label="中国の裁判所の調停室（イメージ）")
S("m", "normal", "そして2025年の2月、調停、\nつまり話し合いでの決着が成立したわ。", D352, label="株式会社ポケモンの発表（2025年2月19日）")
S("m", "normal", "作った会社は、中国の新聞の法治日報と、\nニュースサイトのザ・ペーパーに、\n謝罪の声明を出したの。", CN_TOP, label="謝罪声明の中国語の原本")
S("m", "normal", "ポケモンの知名度と評判に便乗したと、\n自分たちで認めているわ。", JA_BIN, label="謝罪声明の参考訳")
S("m", "normal", "そして、ゲームは全ての配信を止めて、\n運営も終えたと書いているわ。", JA_OWABI, label="全ての配信を停止し、運営を終了")
S("z", "think", "じゃあ、23億円は、\n払われたのだ？", CN_SEAL, label="2社の判子")
S("m", "normal", "調停でいくらになったかは、\n発表されていないの。", "sil:" + RMB, label="調停の金額は非公表")
S("z", "think", "わからないのだ……。", "art:96", label="わからない")
S("m", "normal", "ただ、謝罪の声明には、\n巨額の経済的な代償を払ったと\n書かれているわ。", JA_SIGN, label="謝罪声明（2025年2月12日）")
S("m", "normal", "広東省の裁判所は、この件を、\nポケモンの中国での権利を守る、\n初めての裁判だと紹介したの。", CDAILY, label="中国の報道")

# ---- まとめ ----
S("m", "think", "今日の話をまとめると、偽物のポケモンは、\n本物が中国語を話す前に、\n中国で稼ぎ始めていた。", STORE_AD + "^" + STORE, label="今日のまとめ", sec="まとめ")
S("m", "normal", "それを止めるのに、\n訴えてから3年以上かかったのよ。", "commons:Wooden hourglass 3.jpg", label="訴えてから3年以上")
S("z", "think", "ボク、正式なライセンスって\n書いてあるゲームを見つけたら、\nまず疑うのだ。", "art:132^art:25", label="まず疑う")
S("m", "normal", "あら、ずんだもんのスマホの\nポケモンGOは、大丈夫？", "art:570^art:25", label="ずんだもんのスマホは？")
S("z", "happy", "……ちゃんと、本物の\nアイコンだったのだ。", "commons:Pokémon GO Plus.svg", label="本物でした")
S("z", "normal", "今日の採掘はここまでなのだ。\nチャンネル登録も、よろしくなのだ。", "art:133", label="今日の採掘はここまで")
L.append({"type": "ed"})

KANA = {
 "当時のお金で、約140億円": "ト'オジノ/オカネデ'、ヤ'ク/ヒャクヨンジュウオ'クエン、ソノ'/カイシャノ'/ウリアゲノ'/オ'オクオ、コノ'/ポケモンノ'/ニセモノガ'/カセ'イデイタノヨ",
 "買ったのは、深センの証券取引所に": "カッタノワ'、シンセンノ'/ショオケントリヒキショ'ニ/カブオ'/ダ'シテイル、チュウナンブ'ンカト/イウ'/カイシャ'、ネダンワ'、ハッテンナナオ'クゲンヨ",
 "8.7億元って": "ハッテンナナオ'クゲンッテ、ニホンエンダト'、イ'クラナノダ？",
 "相手は、作った会社や配信した会社など": "アイテ'ワ、ツク'ッタ/カイシャヤ'/ハイシンシタ'/カイシャナ'ド/ロク'シャ、モトメ'タ/バイショオワ'、ゴオクゲン'、ハンケツノ'/コ'ロノ/オカネデ'、ヤ'ク/ヒャクジュウオ'クエンヨ",
}
# 中国語の名前などの読み（2026-12-06 の読みの確認で直した）
SAY = {"口袋妖怪": "こうたいようかい", "値尚互動": "ちしょうごどう", "中南文化": "ちゅうなんぶんか", "広州の麦馳": "こうしゅうの、マイチー",
       "一起来捉妖": "イーチーライジュオヤオ", "精霊、宝可夢": "ジンリン、バオコーモン", "比卡超": "ベイカーチウ", "アメリカと日本が": "アメリカとにほんが"}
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
    "no": 26,
    "title": "「正式ライセンス」を名乗った中国の偽ポケモンゲーム、賠償23億円の判決。",
    "neta": "中国ではポケモンGOのパクリゲームが生まれた",
    "thumb": {"file": "thumbnail.jpg", "layout": "v2", "pre": "中国の偽ポケモン", "big": ["賠償", "23億円"], "hl": 1, "hl_color": "red",
              "fonts": ["potta", "mincho"], "pre_font": "maru", "pre_size": 62, "back": SZ5,
              "photo": STORE_AD, "photo_label": "偽物の宣伝画像", "chara": None, "big_w": 600},
    "lines": L,
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(script, open(os.path.join(here, "script.json"), "w"), ensure_ascii=False, indent=1)
n = sum(len(l.get("t", "").replace("\n", "")) for l in L)
print(len(L), "行", n, "字")
