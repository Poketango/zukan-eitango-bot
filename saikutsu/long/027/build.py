import json, os
# 第027回 台本（ポケモンGOの位置偽装を売った集団は、5億円を払い、ポケモンGOも禁止された。）
# 2026-12-07 定期作業で作成。ネタ帳に合う題材が無かったので自分で探した（ネタ帳に新規で足して「動画にした」にした）。
# 12/1〜12/14 公開分は「事件・裁判・禁止・処分」の題材の実験（SNS実験記録）。
# 裏取り（2つ以上の出典で照合）：
#   提訴 2019-06-14、カリフォルニア北部地区連邦地裁（オークランド支部、Tigar 判事）、事件番号 19-cv-03425：判決 PDF、Justia、Skadden、UniCourt
#   被告 Global++、Ryan Hunt（ElliotRobot、リーダー）、Alen Hundur（iOS n00b、YouTube で宣伝）：Business Insider、Engadget、AUTOMATON、判決 PDF
#   のちに IT Haven、HLP Tech（ミズーリ州の会社）、Matthew Johnson が加わる：判決 PDF、TorrentFreak 2021
#   PokeGo++、Ingress++、Potter++（Unite++）、位置偽装・自動歩行：判決 PDF、Pokémon GO Hub、AUTOMATON、TorrentFreak
#   Potter++ は魔法同盟のベータ（2019年4月、ニュージーランド）から1か月もたたずに：VICE、Business Insider
#   有料の会員（Patreon）：AUTOMATON、VICE。数十万人に売ったという訴えの主張：Business Insider、VICE
#   元のコードの最大99%を使った（Niantic の主張）：TorrentFreak 2019・2021、AUTOMATON 2021
#   被告は「チートではなく調整版」と主張：Business Insider、AUTOMATON
#   提訴の直後にサイトと Discord を閉じた：TorrentFreak 2019、Engadget、Impress
#   和解 2021-01-07、判決 2021-01-12、500万ドル（約5億2000万円）、被告が著作権侵害・CFAA などを認めた：判決 PDF、TorrentFreak 2021、AUTOMATON 2021、Hypebeast
#   差止めの中身（App Store 経由でも入手禁止、個人の目的でも使用禁止、座標の収集禁止）：判決 PDF（原本）。TorrentFreak 2021 も「幅広い行為の禁止」と報道
#   3ストライク制度 2018年7月：TechCrunch、Engadget
#   Pokévision などの追跡サイトが 2016年8月に止まった、サーバーの負担：TechCrunch 2016-08-01・08-02、Kotaku、GameSpot
#   千葉県警が改造したポケモンGOプラスを売った男を商標法違反の疑いで逮捕（2018年7月）：千葉日報、弁護士ドットコム、Nintendo Life
L = []
def S(w, face, t, img=None, **kw):
    d = {"w": w, "face": face, "t": t}
    if img: d["img"] = img
    d.update(kw); L.append(d)
def T(sub, t, sec=None, **kw):
    L.append({"type": "title", "sub": sub, "t": t, **({"sec": sec} if sec else {}), **kw})

# 判決の原本（2021年1月12日、事件番号 4:19-cv-03425-JST、文書139）から切り出した（台本と同じフォルダ）
D_TITLE = "doc_title.png"; D_PROGS = "doc_progs.png"; D_POI = "doc_poi.png"; D_COPY = "doc_copy.png"
D_STIP = "doc_stip.png"; D_CFAA = "doc_cfaa.png"; D_MONEY = "doc_money.png"; D_CHEAT = "doc_cheat.png"
D_STORE = "doc_store.png"; D_REV = "doc_reverse.png"; D_F = "doc_f.png"; D_SCRAPE = "doc_scrape.png"
D_USE = "doc_use.png"; D_SIGN = "doc_sign.png"
# コモンズ（2026-12-07 に Chrome のコモンズのタブで実在と作者・ライセンスを確かめた）
GO = "commons:Pokémon GO logo.svg"                                                   # パブリックドメイン
DELLUMS = "commons:Ronald Dellums Federal Building.jpg"                               # V Smoothe CC BY 2.0
OAKFB = "commons:Oakland Federal Building.jpg"                                        # Urbanist471 CC BY-SA 4.0
PLUS1 = "commons:Nintendo-Niantic-Pokemon-Go-Plus-wStrap.jpg"                         # Evan-Amos パブリックドメイン
PLUS2 = "commons:Pokémon Go Plus.jpg"                                                 # Gieson Cacho CC BY 2.0
INGRESS = "commons:Ingress Logo vector.svg"                                           # パブリックドメイン
INGRESS_P = "commons:Ingress Prime.webp"                                              # CC BY-SA 3.0
PATREON = "commons:Patreon logo (2023).svg"                                           # パブリックドメイン
DISCORD = "commons:Discord Color Text Logo No Padding.svg"                            # パブリックドメイン
GPSC = "commons:GPS satellite constellation.jpg"                                      # NOAA パブリックドメイン
JB1 = "commons:Jailbreak iPhone.jpg"                                                  # Fede420 CC BY-SA 4.0
JB2 = "commons:MobileTerminal Jailbreak iPhone.jpeg"                                  # パブリックドメイン
CHIBA = "commons:Headquarters of Chiba Prefectural Police.jpg"                        # 掬茶 CC BY-SA 3.0
RACK = "commons:Racks Amravati Data Center.jpg"                                       # PiDatacenters CC BY-SA 4.0
HANKE = "commons:John Hanke by Gage Skidmore.jpg"                                     # Gage Skidmore CC BY-SA 3.0
NAVI1 = "commons:Olkhon Island, GPS navigation, Smartphone, Lake Baikal, Russia.jpg"  # Vyacheslav Argenberg CC BY 4.0
NAVI2 = "commons:Smartphone with navigation map app.jpg"                              # Santeri Viinamäki CC BY-SA 4.0
EMU = "commons:Android Emulator 10.png"                                               # Userdamo CC BY-SA 4.0
USD = "commons:United States one-hundred-dollar bill.jpg"                             # CC BY 4.0
MAPMO = "commons:Map of USA MO.svg"                                                   # CC BY 2.0
SF = "commons:San Francisco skyline of April 2017 seen from Treasure Island.jpg"     # Dllu CC BY-SA 4.0
SF2 = "commons:San Francisco from Treasure Island (2).jpg"                            # The wub CC BY 4.0
FEST1 = "commons:Pokemon go fest.jpg"                                                 # Jim Trottier CC BY-SA 2.0
FEST33 = "commons:Pokemon Go Fest - 07-22-2017 - Photo 33 (36116087921).jpg"          # Jim Trottier CC BY-SA 2.0
FEST04 = "commons:Pokemon Go Fest - 07-22-2017 - Photo 04 (36116084351).jpg"          # Jim Trottier CC BY-SA 2.0
FEST34 = "commons:Pokemon Go Fest - 07-22-2017 - Photo 34 (35445202953).jpg"          # Jim Trottier CC BY-SA 2.0
YT = "commons:YouTube Logo 2017.svg"                                                  # パブリックドメイン
MIRA = "commons:Pokemon Go in Praia de Mira. The guys who hold this gym at... (28365077731).jpg"   # miguelb CC BY 2.0
YOKO = "commons:Real Gym in Pokémon GO PARK (Yokohama, 2017).jpg"                    # kkairri CC BY-SA 3.0
STANG = "commons:Pokemon go stang alar.jpg"                                           # G.Mannaerts CC BY-SA 4.0
NZ = "commons:Lake Clearwater, Canterbury, New Zealand 02.jpg"                        # Michal Klajban CC BY-SA 4.0
BRAZIL = "commons:IBPA 22396 - Segundo dia do Pokemon Go Safari Zone. O evento internacional - 2019-01-26 - Maria Ana Krack-PMPA.jpg"
SETA = "commons:Pokemon Go Setagaya Park Tokio.jpg"                                   # Brian Miller CC BY 2.0
LONDON = "commons:Pokémon GO - London Massive Lure Party - July 23, 2016 01.jpg"      # Jwslubbock CC BY-SA 4.0
PLAYER = "commons:Pokemon Go Player (28492023276).jpg"
TURIN = "commons:Pokémon Go Turin July 2016.jpg"
PGO = "commons:Pokemon Go (28446147981).jpg"
LILLO = "commons:Lillo - Pokémon Go (28965425156).jpg"
GAVEL = "commons:Legal Gavel (27571702173).jpg"                                       # Blogtrepreneur CC BY 2.0
COPY = "commons:Copyright.svg"                                                        # パブリックドメイン
HP = "commons:The Making of Harry Potter 29-05-2012 (7375578638).jpg"
JP1 = "commons:Pokémon GO Fever in Japan (28387760021).jpg"
JP2 = "commons:Pokémon GO Fever in Japan (27850244983).jpg"
JP3 = "commons:Pokémon GO Fever in Japan (27850246023).jpg"
TOKYO = "commons:Shinjuku skyline, Tokyo - Sony A7R (11831328835).jpg"
D_CONTRACT = "doc_contract.png"; D_PAGE4 = "doc_page4.png"

REL_SUE = ("rel:N=" + SF + "|ナイアンティック　（ポケモンGOの運営）@0.17,0.42;C=" + DELLUMS
           + "|オークランドの　連邦裁判所@0.83,0.42;N>C:訴えた（2019年6月）")
REL_WHO = ("rel:G=" + JB1 + "|グローバル　プラスプラス@0.5,0.17;R=" + EMU + "|リーダー　エリオットロボット@0.17,0.75;A=" + YT
           + "|宣伝係　iOS n00b@0.83,0.75;G>R:;G>A:")
REL_MONEY = ("rel:G=art:53|ズルを売った側@0.17,0.42;N=" + SF2 + "|ナイアンティック@0.83,0.42;G>N:500万ドル")
ROW_APPS = "row:" + GO + "|公式のポケモンGO>sil:" + GO + "|改造版　PokeGo++"
ROW_STRIKE = "row:art:35|1回目　警告>art:36|2回目　30日停止>art:93|3回目　追放"

# ---- つかみ ----
S("m", "normal", "家から一歩も出ずに、\nポケモンGOで遠くの町を歩く。", NAVI2,
  sec="ポケモン雑学採掘場", label="地図の上の自分の位置")
S("m", "normal", "そんなズルを売った人たちが、当時\nポケモンGOを動かしていた会社に、\n訴えられたの。", D_TITLE, label="アメリカの連邦裁判所の判決")
S("z", "surprise", "ズルを売ったら、\n訴えられるのだ？", "sil:art:25", label="売ったらどうなる？")
S("m", "normal", "払うことになったのは、500万ドル。\n日本円で、約5億円よ。", D_MONEY, label="判決「500万ドル」", ans=True)
S("z", "shock", "ズルで、5億円！？", "art:54", label="5億円", big="5億円", bf="mincho")
S("m", "normal", "しかも判決には、もう一つ、\nとても厳しい決まりが書いてあったの。", D_SIGN, label="判決の日付（2021年1月12日）と判事の署名")
L.append({"type": "op", "w": "m", "t": "ポケモンの深い雑学を掘り出す、\nポケモン雑学採掘場。",
          "say": "ポケモンの深い雑学を掘り出す、ポケモン雑学さいくつじょう。"})

# ---- 導入 ----
S("z", "think", "めたん、採掘場の外は\n寒すぎるのだ。", "art:361",
  sec="導入　家から出ないポケモンGO", label="外は寒い")
S("z", "happy", "今日は、こたつに入ったまま、\nポケモンGOをするのだ。", PGO, label="ポケモンGOを遊ぶ人")
S("m", "normal", "ポケモンGOは、歩いて遊ぶゲームよ。\nこたつの中には、ポケモンは来ないわ。", PLAYER, label="歩いて遊ぶゲーム")
S("z", "think", "スマホの中の位置だけ、\n遠くに飛ばせたら、いいのに。", NAVI1, label="位置だけ飛ばせたら？")
S("m", "normal", "それを本当にできるようにして、\nお金を取って売っていた人たちがいたの。", "sil:art:137", label="位置を飛ばすアプリ")
S("m", "normal", "今日は、その人たちが、\nアメリカの裁判で負けるまでの話よ。", GAVEL, label="アメリカの裁判")
T("本日の採掘", "ズルを売った人たちは、何を禁止されたのか？", font="mincho")

# ---- 第一層 ----
T("第一層", "位置をごまかすズル", sec="第一層　位置をごまかすズル", font="dot",
  x={"head": "ポケモンGOの位置偽装\nスマホの中の自分だけが\n遠くの町へ飛ぶ", "img": [NAVI2], "bubble": "こたつで遊べるのだ？", "who": "z",
     "post": "ポケモンGOのズルの代表が「位置偽装」です。スマホが空の衛星から受け取る位置を、アプリでうその場所に書きかえ、家にいながら遠くの町を歩いたことにします。運営は2018年に、ズルを見つけたら警告、30日の停止、追放と進む3段階の決まりを発表しました。"})
S("m", "normal", "ポケモンGOは、スマホの位置で、\n今いる場所を見ているわ。", GO, label="ポケモンGO")
S("m", "normal", "その位置を出しているのが、空を回る\nGPSの衛星。スマホは、その電波を\n受け取って、自分の位置を計算するの。", GPSC, label="GPSの衛星の並び（図）")
S("z", "think", "その位置を、\nうそにするのだ？", "art:132", label="位置をうそに？")
S("m", "normal", "そう。スマホの中で、位置の数字を\n書きかえる。これが、位置偽装よ。", "commons:Pokémon GO Fever in Japan (27850245443).jpg", label="位置偽装＝位置の数字を書きかえる")
S("z", "think", "そんなこと、\n簡単にできるのだ？", "art:100", label="簡単にできる？")
S("m", "normal", "アンドロイドのスマホには、もともと、\nアプリを試す人のために、うその位置を\n入れる設定があるの。", JP2, label="うその位置を入れる設定（開発する人向け）")
S("m", "normal", "ゲームの側から見ると、本物の位置か、\nうその位置か、見分けるのは\n簡単じゃないのよ。", JP3, label="本物か、うそか")
S("m", "normal", "家にいながら、ニューヨークや東京を\n歩いたことにできてしまうの。", SETA, label="東京のポケモンGOの公園（2016年）")
S("z", "happy", "便利なのだ……。", "art:143", label="便利？")
S("m", "normal", "便利よね。でも、それで\n困る人たちがいるの。", "art:122", label="困る人がいる")
S("m", "normal", "ジムやレイドは、その町で\n歩いて遊ぶ人たちと、取り合うものよ。", YOKO, label="本物のジム（横浜、2017年）")
S("m", "normal", "家から飛んできた人に、\n近所のジムを全部取られたら、どう？", MIRA, label="ジムを守るプレイヤー（ポルトガル）")
S("z", "sad", "それは、\nとっても、いやなのだ。", "art:79", label="とってもいや")
S("m", "normal", "だから、ポケモンGOの規約では、\n位置偽装は、はっきり禁止されているの。", STANG, label="ポケモンGOで遊ぶ人（ベルギー）")
S("m", "normal", "2018年の7月、運営のナイアンティックは、\nズルへの罰を、3段階で決めたわ。", ROW_STRIKE, label="3段階の罰（2018年7月）")
S("m", "normal", "1回目は警告。2回目は、30日の停止。\n3回目で、アカウントを追放。", "art:94", label="3回目は追放")
S("m", "normal", "1回目の警告のあいだは、およそ1週間、\n珍しいポケモンが出なくなるそうよ。", "art:147", label="1回目　珍しいポケモンが出なくなる")
S("z", "think", "遊ぶ人への罰は、\nそれでわかったのだ。", "art:448", label="遊ぶ人への罰")
S("z", "think", "でも、ズルの道具を\n作る人は、どうなるのだ？", "art:474", label="作る人は？")
S("m", "normal", "そこが、今日の本題。ズルの道具は、\nゲームが始まってすぐに生まれていたの。", LONDON, label="ポケモンGOに集まる人（ロンドン、2016年7月）")
S("m", "normal", "2016年の夏には、近くのポケモンを\n地図に出すサイトが、大人気だったわ。", TURIN, label="ポケモンGOを遊ぶ人（イタリア・トリノ、2016年7月）")
S("z", "happy", "そのサイトなら、\nボクも見たかったのだ。", "art:417", label="見たかった")
S("m", "normal", "そのころは、近くのポケモンを\n足あとの数で示す表示が、\nうまく働いていなかったの。", "art:16", label="近くのポケモンの足あとの表示")
S("m", "normal", "だから、地図のサイトに\n人が集まったのよ。", "art:19", label="地図のサイトに人が集まった")
S("m", "normal", "でもそのサイトは、サーバーに\nたくさん問い合わせて、データを\n吸い出していたの。", RACK, label="ゲームを動かすサーバー（イメージ）")
S("m", "normal", "ナイアンティックは、2016年の8月に、\nそういうサイトを締め出したわ。\nサーバーの負担になる、って。", HANKE, label="ナイアンティックのジョン・ハンケ社長")
S("z", "think", "サイトを作った人は、\n訴えられなかったのだ？", "art:63", label="訴えられた？")
S("m", "normal", "このときは、締め出しだけ。\n裁判にまでなったのは、\nもっと後の、お金を取って売った人たちよ。", "art:203", label="裁判は、もっと後")

# ---- 第二層 ----
T("第二層", "ズルを売る人たち", sec="第二層　ズルを売る人たち", font="deco",
  x={"head": "ポケモンGOの改造版を\n有料の会員に売った集団\nその名もグローバル++", "img": [D_PROGS], "bubble": "名前が強そうなのだ", "who": "z",
     "post": "「グローバル++」という集団は、ポケモンGOの公式アプリを改造した「PokeGo++」を作り、位置偽装や自動で歩く機能を付けて、有料の会員に売っていました。ナイアンティックの別のゲーム、Ingressやハリー・ポッター魔法同盟の改造版まで出していました。"})
S("m", "normal", "そして、今日の主役の\nズルの道具が、これよ。", D_PROGS + "@crop=0,0,1,0.6", label="判決の文に並んだ名前")
S("m", "normal", "ポケゴープラスプラス。\nポケモンGOの公式のアプリを、\nまるごと改造したものなの。", ROW_APPS, label="公式のアプリを改造")
S("z", "think", "プラスプラスって、\nなんなのだ？", "art:81", label="プラスプラスとは？")
S("m", "normal", "プログラムの言葉で、1つ足す、という\n記号よ。作った集団の名前も、\nグローバルプラスプラスだったの。", D_TITLE + "@crop=0,0.42,0.5,0.6", label="集団の名前「Global++」")
S("m", "normal", "位置を好きな場所に飛ばす。\n歩かなくても、自動で歩いたことにする。\nそんな機能が入っていたわ。", JP1, label="ポケモンGOで遊ぶ人（日本）")
S("z", "surprise", "本物のアプリと、\nほとんど同じなのだ？", "art:151", label="ほとんど同じ？")
S("m", "normal", "ナイアンティックは、改造版は、\n元のプログラムを最大で99%\nそのまま使っている、と訴えたわ。", COPY, label="ナイアンティックの主張「最大99%」")
S("z", "think", "それをタダで\n配っていたのだ？", "art:52", label="タダで？")
S("m", "normal", "無料の版もあったけど、機能の多い版は\n有料の会員向けよ。支援者からお金を\n集めるサイトで、会員を集めていたわ。", PATREON, label="会員を集めたサイト（パトレオン）")
S("m", "normal", "ナイアンティックの訴えでは、\n売った相手は、数十万人。", BRAZIL, label="ポケモンGOのイベント（ブラジル、2019年）",
  big="数十万人", bf="mincho")
S("z", "shock", "そんなに、\nズルする人がいたのだ！？", "art:567", label="数十万人")
S("m", "normal", "宣伝もしていたわ。ユーチューブで、\n改造版を紹介する動画を出す男がいたの。", "art:121", label="ユーチューブで宣伝")
S("m", "normal", "しかも、ポケモンGOだけじゃないの。\nナイアンティックの最初のゲーム、\nイングレスの改造版も作っていた。", INGRESS, label="Ingress（イングレス）")
S("m", "normal", "イングレスは、2012年から遊ばれている\n陣取りのゲームよ。ポケストップの多くは、\nこのゲームの目印から生まれたの。", INGRESS_P, label="ポケストップの元になったゲーム")
S("m", "normal", "それに、2019年に始まった\nハリー・ポッターのゲーム、\n魔法同盟の改造版まで。", HP, label="ハリー・ポッターの杖（映画の撮影所の展示）")
S("m", "normal", "魔法同盟は、2019年の4月に、まず\nニュージーランドで試しの配信が\n始まったの。", NZ, label="ニュージーランド")
S("m", "normal", "改造版が出たのは、それから\n1か月もたたないうちだったそうよ。", "art:96", label="1か月もたたずに改造版")
S("z", "think", "ゲームを作る会社は、\nたまったものじゃないのだ。", "art:105", label="たまったものじゃない")
S("z", "shock", "ゲームが世界に出る前に、\nもうズルが売られていたのだ！", "art:68", label="出る前にズル")

# ---- 第三層 ----
T("第三層", "ついに訴えた", sec="第三層　ナイアンティックが訴えた", font="train",
  x={"head": "ポケモンGOの運営が\n改造版の集団を訴えた\n2019年6月14日", "img": [DELLUMS], "bubble": "ついに来たのだ", "who": "z",
     "post": "2019年6月14日、ナイアンティックはカリフォルニア州の連邦裁判所に、改造版を売っていた集団グローバル++を訴えました。理由は著作権の侵害、許しなくサーバーに入ったこと、規約の違反など。集団はすぐにサイトとチャットのサーバーを閉じました。"})
S("m", "normal", "2019年の6月14日。ナイアンティックは、\nこの集団を、アメリカの連邦裁判所に\n訴えたわ。", REL_SUE, label="訴え（2019年6月14日）")
S("m", "normal", "魔法同盟が、アメリカやイギリスで\n配信されたのは、その1週間後。\n大事な新作の、すぐ前だったの。", "art:196", label="魔法同盟の配信（2019年6月21日）の1週間前")
S("m", "normal", "裁判所は、カリフォルニア州の\nオークランド。サンフランシスコの\n湾の向かいにある町よ。", OAKFB, label="オークランドの連邦の建物")
S("z", "think", "だれを訴えたのだ？\n名前もわからないのだ。", "art:202", label="だれを訴えた？")
S("m", "normal", "リーダーとされたのは、\nエリオットロボットと名乗る男。\nもう1人は、ユーチューブで宣伝した男よ。", REL_WHO, label="訴えられた人たち")
S("m", "normal", "のちに、ミズーリ州の会社や、\nほかの男たちも、裁判に加えられたわ。", MAPMO, label="アメリカ・ミズーリ州")
S("z", "think", "でも、ズルって、\n法律で罰せられるのだ？", "art:199", label="ズルは法律違反？")
S("m", "normal", "ナイアンティックが言った理由は、\n大きく3つ。まずは、著作権よ。", D_COPY, label="訴えの1つ目「著作権の侵害」")
S("m", "normal", "公式のアプリを、許しなく\nまるごと写して作り変えたから、\n作った人の権利を侵している。", "art:235", label="アプリを写して作り変えた")
S("z", "think", "ゲームのプログラムにも、\n著作権があるのだ？", "art:376", label="プログラムにも著作権？")
S("m", "normal", "あるわ。絵や音楽と同じで、\nプログラムも、作った人の作品として\n守られているのよ。", "art:479", label="プログラムも守られる")
S("m", "normal", "2つ目は、許しなく、人の\nコンピューターに入ることを禁じる\nアメリカの法律よ。", D_CFAA, label="コンピューター詐欺・不正利用防止法")
S("z", "think", "どこに、\n入ったのだ？", "art:233", label="どこに入った？")
S("m", "normal", "ナイアンティックのサーバーよ。\n改造版は、公式のアプリのふりをして、\nサーバーとやり取りしていたの。", "art:599", label="サーバーにアプリのふりで入る")
S("m", "normal", "3つ目は、遊ぶ人が最初に同意する\n約束、つまり規約を破らせた、ということ。", "commons:Pokémon GO Fever in Japan (27850241813).jpg", label="規約を破らせた")
S("m", "normal", "会員になった人は、規約を破るしかない。\nその人たちに破らせて、\nお金を取ったという訴えね。", "art:302", label="破らせて、お金を取った")
S("z", "think", "相手は、\nなんて言い返したのだ？", FEST04, label="相手の言い分は？")
S("m", "normal", "自分たちのアプリは、ズルではなく、\n調整した版にすぎない、と言ったそうよ。", "art:150", label="ズルではなく調整版？")
S("z", "sad", "それは、ちょっと\n苦しいのだ。", "art:194", label="苦しい言い分")
S("m", "normal", "でも、訴えられてすぐ、集団は\nサイトと、仲間と話すチャットの\nサーバーを閉じたわ。", DISCORD, label="集まりに使っていたチャット（ディスコード）")
S("m", "normal", "配信は止まり、会員だった人たちは、\nズルの道具を失ったの。", FEST33, label="ポケモンGOのイベント（シカゴ、2017年）")
S("z", "think", "店を閉めたら、\n逃げ切れるのだ？", "art:43", label="逃げ切れる？")
S("m", "normal", "逃げ切れないわ。店を閉めても、\nそれまでに売ったことは消えない。\n裁判は、そのまま続いたの。", "art:340", label="裁判は続いた")

# ---- 第四層 ----
T("第四層", "500万ドルの判決", sec="第四層　500万ドルの判決", font="reggae",
  x={"head": "ポケモンGOのズルを\n売った集団の判決は\n500万ドル", "img": [D_MONEY], "bubble": "約5億円なのだ", "who": "z",
     "post": "2021年1月、改造版を売っていた集団グローバル++とナイアンティックの裁判は和解で終わりました。判決で、集団は500万ドル、約5億円を払うことに。著作権の侵害、サーバーへの不正なアクセス、規約の違反などを、自分たちで認める形でした。"})
S("m", "normal", "裁判は、1年半ほど続いたわ。\nそして2021年の1月、\n両方が話し合いで合意したの。", D_STIP, label="「両方の合意にもとづき」")
S("m", "normal", "1月12日、裁判官が、\nその合意を判決にしたわ。", "commons:Courtroom One Gavel - Flickr - Joe Gratz.jpg", label="判決（2021年1月12日）")
S("z", "think", "合意って、\nどういうことなのだ？", "art:39", label="合意とは？")
S("m", "normal", "両方が中身に合意して、\nそれを判決にしてもらうの。\n集団の側は、負けを認める形よ。", "art:40", label="負けを認めて終わる")
S("m", "normal", "著作権の侵害も、サーバーへの\n不正なアクセスも、規約の違反も、\n判決にそのまま並んだわ。", D_CONTRACT, label="認めた訴え（規約という約束の違反）")
S("m", "normal", "払うお金は、500万ドル。\n当時のお金で、約5億2000万円よ。", REL_MONEY, label="判決が命じたお金", ans=True)
S("z", "shock", "ズルを売った代わりに、\n5億円なのだ！", USD, label="500万ドル", big="500万ドル", bf="mincho")
S("m", "normal", "集団がいくら稼いでいたのかは、\n判決には書かれていないわ。", "art:126", label="稼いだ額は書かれていない")
S("m", "normal", "それに、判決には、これからしては\nいけないことが、12個も並んでいたの。", D_CHEAT, label="これからしてはいけないこと")
S("m", "normal", "ズルの道具を作るのも、売るのも、\nお金を受け取るのもだめ。", D_F, label="「ズルをする、させる」のも禁止")
S("m", "normal", "公式のアプリを分解して、\n中身を調べるのもだめ。", D_REV, label="分解して調べるのも禁止")
S("m", "normal", "ポケストップや、ポケモンが出る場所の\n正確な座標を集めるのも、だめ。", D_POI, label="「正確な座標」")
S("z", "think", "座標を集めるのも、\nだめなのだ？", "art:201", label="座標もだめ？")
S("m", "normal", "どこに何が出るかの情報は、\n会社の大事な財産だから。\n最初の地図のサイトの話と同じね。", D_SCRAPE, label="データを吸い出すのも禁止")
S("m", "normal", "12個めは、ほかの人にやらせるのも、\n手伝うのもだめ、という決まり。", "art:439", label="ほかの人にやらせるのもだめ")
S("m", "normal", "しかも、この判決のことを、今まで\n一緒にやった仲間の全員に、\n知らせなさい、とまで書いてあるの。", "art:441", label="仲間の全員に知らせる")
S("z", "surprise", "自分で、ズルの仲間に\n負けたって言うのだ？", "art:422", label="仲間に知らせる？")
S("m", "normal", "そう。弁護士の費用は、\nそれぞれが自分で払うことになったわ。", "art:427", label="弁護士の費用はそれぞれ")

# ---- 最深層 ----
T("最深層", "二度と遊べない", sec="最深層　二度と遊べない", font="mincho",
  x={"head": "ズルを売った集団は\nApp Storeから\nポケモンGOを入れるのも禁止", "img": [D_STORE], "bubble": "もう遊べないのだ", "who": "z",
     "post": "改造版を売っていた集団への判決には、ナイアンティックのアプリを手に入れることを、App Storeのような正規の入り口でも禁じる決まりがありました。個人の目的でも、ナイアンティックのゲームを使ってはいけない。ズルを売った人たちは、ふつうに遊ぶこともできなくなったのです。"})
S("m", "normal", "そして、冒頭で言った、\nいちばん厳しい決まり。それが、これ。", D_PAGE4, label="判決の4ページ目")
S("m", "normal", "ナイアンティックのアプリを、\n手に入れてはいけない。\nアップルの公式のお店からでも。", D_STORE, label="「正規の入り口（App Storeなど）」", ans=True)
S("z", "surprise", "公式のアプリも、\n入れちゃだめなのだ！？", "art:7", label="公式もだめ？", big="公式のお店もだめ", bf="mincho")
S("m", "normal", "さらに、ナイアンティックのゲームを、\nどんな目的でも使ってはいけない。\n個人の楽しみでも、と書いてあるわ。", D_USE, label="「どんな目的でも」「個人の目的でも」")
S("z", "think", "ポケモンGOだけじゃなく、\nイングレスもなのだ？", "art:144", label="イングレスも？")
S("m", "normal", "ナイアンティックのゲームは、全部よ。\n作る側どころか、\n遊ぶ側にも戻れないの。", "art:145", label="ナイアンティックのゲームは全部")
S("z", "sad", "ズルを売った人は、\nふつうに遊ぶことも、\nできなくなったのだ……。", FEST34, label="ポケモンGOのイベント（シカゴ、2017年）", v="namida")
S("m", "normal", "ズルの道具を売るのは、\nただの遊びでは済まない。\nそれが、この判決の重さね。", FEST1, label="ポケモンGOの祭り（シカゴ、2017年）")
S("z", "think", "もし、こっそり\n遊んだら、どうなるのだ？", "art:92", label="こっそり遊んだら？")
S("m", "normal", "この判決を守らせるのは、\nあの裁判所の仕事だ、と書いてあるの。\n破れば、裁判所の命令に背くことになる。", "doc_juris.png", label="「判決を守らせる力は、この裁判所に残る」")
S("z", "think", "規約の追放とは、\n重さがちがうのだ……。", "art:355", label="規約の追放とはちがう")
S("m", "normal", "ズルを売ってもうけた人たちが、\n遊ぶ場所そのものを失った。\nそれが、この裁判の終わり方よ。", "art:385", label="遊ぶ場所を失った")
S("z", "think", "日本でも、こういう\nことは起きているのだ？", TOKYO, label="日本では？")
S("m", "normal", "日本では、2018年の7月に、\n千葉県の警察が、男を逮捕したわ。", CHIBA, label="千葉県警察本部")
S("m", "normal", "ポケモンGOプラスという道具を改造して、\nボタンを押さなくても、自動で\nポケモンを捕まえるようにしていたの。", PLUS1 + "@crop=0.15,0.1,0.85,0.9", label="ポケモンGOプラス（改造される前の本物）")
S("m", "normal", "疑いは、商標法の違反。\n本物の商標が付いたまま、\n中身を変えた品を売ったからよ。", PLUS2 + "@crop=0.1,0.1,0.9,0.9", label="疑いは商標法の違反")
S("z", "think", "アメリカは著作権で、\n日本は商標なのだ。", "row:" + COPY + "|アメリカ　著作権など;art:25|日本　商標法", label="アメリカと日本")
S("m", "normal", "アメリカの裁判は、お金を払わせる\n民事の裁判。日本のほうは、\n警察が動く刑事の事件ね。", "art:303", label="アメリカは民事、日本は刑事")
S("m", "normal", "使った法律は違っても、\nズルの道具を売った人が\n罰せられた点は同じね。", LILLO, label="ポケモンGOで遊ぶ人（ベルギー・リロ）")

# ---- まとめ ----
S("m", "think", "今日の話をまとめると、ポケモンGOの\nズルを売った集団は、5億円を払い、\nポケモンGOそのものも禁じられた。", D_TITLE + "@crop=0,0,1,0.3", label="今日のまとめ", sec="まとめ")
S("m", "normal", "歩いて遊ぶ人を守るために、\n会社は、裁判までしたのね。", "art:108", label="歩いて遊ぶ人を守る")
S("z", "think", "ボク、こたつから出て、\nちゃんと歩いて遊ぶのだ。", "art:446", label="ちゃんと歩く")
S("m", "normal", "えらいわ。じゃあ、採掘場の\n入り口まで、歩いてみましょう。", "art:113", label="入り口まで歩く")
S("z", "happy", "……ポケストップが、\n1個もないのだ。", "art:206", label="ポケストップがない")
S("z", "normal", "今日の採掘はここまでなのだ。\nチャンネル登録も、よろしくなのだ。", "art:133", label="今日の採掘はここまで")
L.append({"type": "ed"})

KANA = {}
SAY = {"PokeGo++": "ポケゴープラスプラス", "iOS n00b": "アイオーエス・ヌーブ", "Global++": "グローバルプラスプラス"}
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
    "no": 27,
    "title": "ポケモンGOの位置偽装を売った集団は、5億円を払い、ポケモンGOも禁止された。",
    "neta": "ポケモンGOの改造版を売った集団が5億円の判決（新規）",
    "thumb": {"file": "thumbnail.jpg", "layout": "v2", "pre": "ポケモンGOのズルを売って", "big": ["賠償", "5億円"], "hl": 1, "hl_color": "red",
              "fonts": ["potta", "mincho"], "pre_font": "maru", "pre_size": 58, "back": OAKFB,
              "photo": D_STORE, "photo_label": "判決の文", "chara": None, "big_w": 600},
    "lines": L,
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(script, open(os.path.join(here, "script.json"), "w"), ensure_ascii=False, indent=1)
n = sum(len(l.get("t", "").replace("\n", "")) for l in L)
print(len(L), "行", n, "字")
from collections import Counter
c = Counter(l.get("img") for l in L if l.get("img"))
print("重なり", [k for k, v in c.items() if v > 1])
