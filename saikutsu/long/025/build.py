import json, os
# 第025回 台本（【ポケモンGO裁判】庭に押しかけられた住人は11万円、弁護士は4億円）
# 2026-12-05 プロデューサーとの会話で作成（台本案 第2版をもとに、別のAIの校閲を元の記事と照らして直した）。
# 裏取り：
#   マーダー（ニュージャージー州ウェストオレンジ）、スマホを写真を撮るように掲げる人、少なくとも5人がノック、2016-07-29 提訴、最初の民事：CBS、ABC、Fortune、NBC、PCWorld
#   被告ナイアンティック・任天堂・株式会社ポケモン、訴えの「flagrant disregard」：CBS、ABC、IOL
#   墓地・ホロコースト記念博物館：PCWorld（訴えの記述）
#   フロリダ州ハリウッドのVillas of Positano、明け方、何百人、ゾンビのよう：Hollywood Reporter 2019-02
#   ニュージャージー・ミシガン・フロリダの住人、ドナート判事の500万ドルの問い（2017-07-27）：Law.com、Law360
#   ナイアンティックの主張（スマホに表示されるだけ）：Hollywood Reporter 2017
#   2018年の却下申し立ての退け、「open questions and closing the courtroom door do not go together」：Law360
#   和解：40m・95%を15日以内・レイド10人超の注意・自治体の求めで公園の時間・3年の監査：Variety、Hollywood Reporter
#   原告12人に1000ドル（2500ドルを下げた）、100m以内はお金なし、800万ドルの請求・2500時間、400万ドル：The Register、Hollywood Reporter、Law360、NYU JIPEL
L = []
def S(w, face, t, img=None, **kw):
    d = {"w": w, "face": face, "t": t}
    if img: d["img"] = img
    d.update(kw); L.append(d)
def T(sub, t, sec=None, **kw):
    L.append({"type": "title", "sub": sub, "t": t, **({"sec": sec} if sec else {}), **kw})

# コモンズ（2026-12-05 に内蔵ブラウザで実在と作者・ライセンスを確かめた）
GO = "commons:Pokémon GO logo.svg"
PL_MEX = "commons:Pokemon GO players in México City.jpg"
PL_ANC = "commons:Pokémon Go players in Anchorage, Alaska.jpg"
PL_ONE = "commons:Pokemon Go Player (28492023276).jpg"
STOP = "commons:Pokestop bern 1.jpg"
RAID = "commons:Tuesday evening Pokemon Go Ex-Raid at Rayola Park in Owasso, OK (32421596537).jpg"
AR = "commons:App-augmented-reality-game-gps-163042.jpg"
WO = "commons:West Orange Municipal Building, New Jersey.jpg"
WO_MAP = "commons:Essex County New Jersey incorporated and unincorporated areas West Orange highlighted.svg"
NJ = "commons:USA New Jersey location map.svg"
YARD = "commons:Backyard of New Jersey suburban house in Autumn 20121021 152943.jpg"
DOOR = "commons:A Delivery Driver Knocking on a Door to Deliver Packages.jpg"
HOLO = "commons:United States Holocaust Memorial Museum.jpeg"
POSI = "commons:Vilas of Positano Condominium (50818870131).jpg"
FL = "commons:USA Florida location map.svg"
MI = "commons:USA Michigan location map.svg"
COURT = "commons:Phillip Burton Federal Building & United States Courthouse.jpg"
NIN = "commons:Nintendo Headquarters in Kyoto.jpg"
NOTR = "commons:Posted - No Trespassing sign, US.jpg"
POOL = "commons:Portree Community Swimming Pool - geograph.org.uk - 978002.jpg"
GAVEL = "commons:Courtroom One Gavel - Flickr - Joe Gratz.jpg"
MONEY = "commons:Money - Flickr - Tracy O.jpg"
BILL = "commons:U.S. hundred dollar bill, 1999.jpg"
FEST = "commons:Pokemon go fest.jpg"
# 広島の苦情：J-CAST 2016-08-06、博物館のポケストップ3つ：GamesRadar、行き止まりの私道：ClickOnDetroit
# 2026-12-05 第2版で足した画像（同じ写真の使い回しをやめるため。すべて作者・ライセンスを確かめた）
HANN = "commons:Callinstraße Ecke Hahnenstraße in Hannover, Pokémon Go-Spielende.jpg"        # Bernd Schwabe CC BY-SA 4.0
HANN2 = "commons:Callinstraße Ecke Hahnenstraße in Hannover, Pokémon Go-Spielende (61855).jpg"  # Bernd Schwabe CC BY-SA 4.0
LONDON = "commons:Pokémon GO - London Massive Lure Party - July 23, 2016 01.jpg"              # Jwslubbock CC BY-SA 4.0
LONDON12 = "commons:Pokémon GO - London Massive Lure Party - July 23, 2016 12.jpg"            # Jwslubbock CC BY-SA 4.0
MOSCOW = "commons:Moscow Pokemon GO lure point (27902119964).jpg"                            # Artem Svetlov CC BY 2.0
SETA = "commons:Pokemon Go Setagaya Park Tokio.jpg"                                          # Brian Miller CC BY 2.0
YK_MIME = "commons:Pokémon Go players gathering at Mr.Mime spawn point in Pokémon GO PARK (Yokohama, 2017).jpg"  # kkairri CC BY-SA 3.0
NOPHONE = "commons:Sign that Don't Use Smartphones while Walking in Pokémon GO PARK, Yokohama (2017).jpg"        # kkairri CC BY-SA 3.0
LUST = "commons:Triple Lure Pokemon Go at Lustgarten (28792147036).jpg"                      # Alper Çuğun CC BY 2.0
STOP2 = "commons:Berliner Stadtbibliothek Pokestop (28822923555).jpg"                        # Alper Çuğun CC BY 2.0
STOP_OH = "commons:PokeStop sign Ohio.jpg"                                                   # Ron Bailey CC BY 2.0
STANG = "commons:Pokemon go stang alar.jpg"                                                  # G.Mannaerts CC BY-SA 4.0
MIRA = "commons:Pokemon Go in Praia de Mira. The guys who hold this gym at... (28365077731).jpg"  # miguelb CC BY 2.0
FEST4 = "commons:Pokemon Go Fest - 07-22-2017 - Photo 04 (36116084351).jpg"                  # Jim Trottier CC BY-SA 2.0
FEST10 = "commons:Pokemon Go Fest - 07-22-2017 - Photo 10 (36116078921).jpg"                 # Jim Trottier CC BY-SA 2.0
FEST33 = "commons:Pokemon Go Fest - 07-22-2017 - Photo 33 (36116087921).jpg"                 # Jim Trottier CC BY-SA 2.0
GOPLUS = "commons:Pokémon GO Plus.svg"                                                       # パブリックドメイン
APPST = "commons:Download on the App Store Badge.svg"                                        # パブリックドメイン
TPC = "commons:The Pokémon Company International logo.svg"                                   # パブリックドメイン
NIN_LOGO = "commons:Nintendo logo.svg"                                                       # パブリックドメイン
HOLO_LOGO = "commons:United States Holocaust Memorial Museum logo.svg"                       # パブリックドメイン
HOLO2 = "commons:The United States Holocaust Memorial Museum (USHMM) (53831937253).jpg"       # ajay_suresh CC BY 2.0
HOLO_IN = "commons:United States Holocaust Memorial Museum interior.JPG"                     # AgnosticPreachersKid CC BY-SA 3.0
HALL = "commons:HallOfRemembrance.jpg"                                                       # パブリックドメイン
DOME = "commons:A-Bomb Dome.jpg"                                                             # Dan Smith CC BY-SA 2.5
CHILD = "commons:Children's Peace Monument - Hiroshima - Japan - Sarah Stierch.jpg"          # Sarah Stierch CC BY 4.0
CENO = "commons:Hiroshima Peace Memorial Park cenotaph.jpg"                                  # TimMilesWright CC0
CENO2 = "commons:Peace Memorial Park and Cenotaph, Hiroshima, South view 20190417 1.jpg"     # DXR CC BY-SA 4.0
CERE = "commons:Hiroshima Peace Ceremony (20265969699).jpg"                                  # CTBTO CC BY 2.0
MI_MAC = "commons:Map of Michigan highlighting Macomb County.svg"                            # パブリックドメイン
SCS = "commons:Shore Club Apartment Tower Saint Clair Shores Michigan.jpeg"                  # donbada CC BY-SA 4.0
STREET = "commons:DSC 6624 Quiet residential street under a cloudy sky with low-town houses and parked cars lining the road.jpg"  # PattayaPatrol CC BY-SA 4.0
BLINDS = "commons:Peeking Through Blinds (Unsplash LdHwBux6 mc).jpg"                         # CC0
PRIV = "commons:Private Property Sign - Buena Park.jpg"                                      # Ant1234567 CC BY-SA 4.0
RING = "commons:Ring video doorbell.jpg"                                                     # Ring CC BY-SA 4.0
CR1 = "commons:Courtroom, Thomas F. Eagleton U.S. Courthouse (2012).png"                     # パブリックドメイン
CR_HAN = "commons:Courtroom, Hannibal Federal Building and U.S. Courthouse (2013).jpg"       # パブリックドメイン
CR_EN = "commons:En Banc Courtroom, Thomas F. Eagleton U.S. Courthouse (2014).jpg"           # パブリックドメイン
JUST = "commons:Statua Iustitiae.jpg"                                                        # Deval Kulshrestha CC BY-SA 4.0
CONTRACT = "commons:Legal Contract & Signature - Warm Tones.jpg"                             # Blogtrepreneur CC BY 2.0
HAND = "commons:Business agreement handshake at coffee shop.jpg"                             # rawpixel CC0
HOUR = "commons:Wooden hourglass 3.jpg"                                                      # S Sepp CC BY-SA 3.0
STOPW = "commons:Stopwatch.jpg"                                                              # Srini297 CC BY-SA 4.0
CALC = "commons:Citizen SLD-100NR calculator.jpg"                                            # LoMit CC BY-SA 4.0
COINS = "commons:Pile of coins.jpg"                                                          # Quiorm（自由利用）
LAWF = "commons:Walkers law firm (BVI) (2).jpg"                                              # パブリックドメイン
ZOMB = "commons:Beware of smartphone zombies.svg"                                            # CC0
TEXT = "commons:Texting While Walking (218065947).jpeg"                                      # Francisco Anzola CC BY 3.0
PHONE = "commons:Black smartphone in hand (Unsplash).jpg"                                    # CC0
HOLLY = "commons:Hollywood Beach, Hollywood, FL 33019, USA - panoramio (12).jpg"             # Rick Shu CC BY-SA 3.0
FERRY = "commons:Ferry Building at night.jpg"                                                # Dllu CC BY-SA 4.0
NEWS = "commons:A stack of newspapers.jpg"                                                  # Daniel R. Blume CC BY-SA 2.0
PRICE = "commons:2021-06-28 E-ink price tag in Sydney supermarket.jpg"                       # Maksym Kozlenko CC BY-SA 4.0
SCALE = "commons:Balance scale IMGP9755.jpg"                                                 # Nikodem Nijaki CC BY-SA 3.0
LAWBOOKS = "commons:Books on shelf at the Ghalib Chamber Law Library.jpg"                    # Linason Blessing CC BY-SA 4.0
CDOOR = "commons:Madison Parish Courthouse door 01.jpg"                                      # Ktkvtsh CC BY 4.0
QMARK = "commons:Question mark road sign, Australia.jpg"                                     # Colin Kinner CC BY 2.0
LEAGUE = "commons:Pokemon Go League Logo.png"                                                # パブリックドメイン
GYM_YK = "commons:Real Gym in Pokémon GO PARK (Yokohama, 2017).jpg"                          # kkairri CC BY-SA 3.0
REAL_STOP = "commons:Real PokéStop in Pokémon GO PARK (Yokohama, 2017).jpg"                  # kkairri CC BY-SA 3.0
AKA = "commons:Pokémon Go players in Aka Renga Park in Pokémon GO PARK 1 (Yokohama, 2017).jpg"  # kkairri CC BY-SA 3.0
CUP = "commons:Pokémon Go players in CupNoodles Museum Park in Pokémon GO PARK (Yokohama, 2017).jpg"  # kkairri CC BY-SA 3.0
SIGNPOST = "commons:Signpost at road junction - geograph.org.uk - 1569772.jpg"               # Dave Spicer CC BY-SA 2.0
EMAIL = "commons:E-mail-symbol.png"                                                          # mrangjunboon2017 CC BY-SA 4.0
PARKCL = "commons:Millennium Park is now closed (2461330111).jpg"                            # Quinn Dombrowski CC BY-SA 2.0
CPA = "commons:Commerce March 2017 032 (Kenneth A. Foust Certified Public Accountant).jpg"   # Michael Barera CC BY-SA 4.0
OBV = "commons:Obverse of the series 2009 $100 Federal Reserve Note.jpg"                     # パブリックドメイン
YEN = "commons:10000 yen note.JPG"                                                           # パブリックドメイン
WALLET = "commons:The Empty Wallet.jpg"                                                      # James Inskipp CC BY 4.0
WALLET2 = "commons:Cartoon Woman Checking Her Empty Wallet For Money.svg"                    # Free Clip Art CC BY-SA 4.0
LAWYER = "commons:PLUMB, GLENN EDWARD. LAWYER. AT DESK LCCN2016870337.jpg"                   # パブリックドメイン
BRIEF = "commons:ANTORINI Executive Leather Briefcase.jpg"                                   # Antorini CC BY-SA 4.0
POCKETW = "commons:Pocket watch with chain.jpg"                                              # CC BY-SA 3.0
BILLS_HAND = "commons:Left hand holding several $100 bills.jpg"                              # Fanti Salms CC BY-SA 4.0
CALC2 = "commons:Sharp Scientific Calculator.jpg"                                            # Matti Blume CC BY-SA 2.0
CR_WEB = "commons:William H. Webster Courtroom, Thomas F. Eagleton U.S. Courthouse (2011).jpg"  # パブリックドメイン
COINS2 = "commons:Stack of coins 0214.jpg"                                                   # パブリックドメイン
DOLLAR = "commons:Dollar Sign.svg"                                                           # パブリックドメイン
PIKA = "art:25"

# 関係の図（2026-12-05 プロデューサーの依頼「裁判の話は関係性が複雑。対応図を作れると見やすい」）
REL_SUE = ("rel:P=" + NJ + "|原告　マーダー@0.5,0.17;N=" + GO + "|ナイアンティック@0.17,0.75;T=" + NIN_LOGO + "|任天堂@0.5,0.75;C=" + TPC
           + "|株式会社ポケモン@0.83,0.75;P>N:;P>T:訴えた;P>C:")
REL_ONE = ("rel:A=" + NJ + "|ニュージャージー@0.17,0.17;B=" + MI + "|ミシガン@0.5,0.17;C=" + FL + "|フロリダ@0.83,0.17;D=" + COURT
           + "|サンフランシスコの　連邦裁判所@0.5,0.75;A>D:;B>D:;C>D:")
REL_HOLO = "rel:N=" + GO + "|ナイアンティック@0.17,0.42;H=" + HOLO_LOGO + "|ホロコースト　記念博物館@0.83,0.42;N>H:サポートから申し込んで"
ROW_WHO = "row:" + STOP + "|会社が置いた目印>" + STANG + "|集まるプレイヤー>" + YARD + "|人の庭"
REL_ASK = "rel:D=" + SCS + "|ミシガンの夫婦@0.17,0.42;N=" + GO + "|ナイアンティック@0.83,0.42;D>N:消して（何度も）"
REL_ASK2 = "rel:D=" + SCS + "|ミシガンの夫婦@0.17,0.42;N=" + GO + "|ナイアンティック@0.83,0.42;D>N:消して（何度も）;N>D:決まった文の返事"
REL_FIX = "rel:D=" + SCS + "|苦情を出した住人@0.17,0.42;N=" + GO + "|ナイアンティック@0.83,0.42;D>N:苦情;N>D:95%に15日以内で答える"
REL_100 = "rel:P=" + REAL_STOP + "|ポケストップ@0.17,0.42;H=" + RING + "|まわりの家@0.83,0.42;P>H:100メートル以内"
REL_SUE2 = "rel:R=" + DOOR + "|お金がほしい住人@0.17,0.42;C=" + COURT + "|裁判所@0.83,0.42;R>C:自分でもう一度訴える"
REL_MONEY = ("rel:S=" + HAND + "|和解@0.5,0.17;A=" + RING + "|名前を出した　住人12人@0.17,0.75;B=" + STREET + "|100メートル以内の　ほかの住人@0.5,0.75;C=" + LAWF
             + "|住人の側の　弁護士事務所@0.83,0.75;S>A:1人1000ドル;S>B:0円;S>C:400万ドル")

# ---- つかみ ----
S("m", "normal", "ポケモンGOのせいで、\n家の庭に知らない人が押しかけた。", HANN,
  sec="ポケモン雑学採掘場", label="ポケモンGOに集まる人たち（ドイツ・ハノーファー）")
S("m", "normal", "そう訴えた住人たちが、裁判で\n受け取ったお金は、1人約11万円。", BILL, label="住人は1人約11万円",
  big="住人 1人11万円", bf="mincho")
S("z", "think", "11万円……。まあ、\nもらえただけ、いいのだ？", COINS, label="もらえただけいい？")
S("m", "normal", "同じ裁判で、住人の側の\n弁護士に払われたのは、約4億円よ。", MONEY, label="弁護士には約4億円",
  big="弁護士 4億円", bf="mincho")
S("z", "shock", "桁が3つも\n違うのだ！？", CALC, label="桁が3つ違う")
L.append({"type": "op", "w": "m", "t": "ポケモンの深い雑学を掘り出す、\nポケモン雑学採掘場。",
          "say": "ポケモンの深い雑学を掘り出す、ポケモン雑学さいくつじょう。"})

# ---- 導入 ----
S("z", "happy", "めたん、ぼくは引っ越すなら、\n目の前がポケストップの家がいいのだ。", STOP_OH,
  sec="導入　家の前がポケストップだったら", label="ポケストップの看板（アメリカ・オハイオ州）")
S("z", "happy", "寝ながら、\n道具がもらえるのだ。", GOPLUS, label="寝ながら道具")
S("m", "normal", "便利よね。でも、それを迷惑だと思って、\nポケモンGOの会社を訴えた人たちがいるの。", GO, label="ポケモンGO")
S("z", "think", "ポケストップが近いのが、\n迷惑なのだ？", STOP, label="ポケストップ（スイス・ベルン）")
S("m", "normal", "ポケストップだけじゃないわ。\nポケモンを探す人が、家の庭にまで\n入ってこようとしたのよ。", MOSCOW, label="ポケモンを探す人たち（モスクワ）")
T("本日の採掘", "画面の中のポケモンで、会社は訴えられるのか？", font="mincho")

# ---- 第一層 ----
T("第一層", "裏庭に入れてくれ", sec="第一層　裏庭に入れてくれと頼まれた男", font="deco",
  x={"head": "ポケモンGOの配信の週\n知らない5人が\n裏庭に入れてと頼んだ", "img": [NJ], "bubble": "怖いのだ", "who": "z",
     "post": "2016年7月、ポケモンGOがアメリカで始まった週から、ニュージャージー州の男の家の前に、スマホを掲げた知らない人が集まり始めました。少なくとも5人がドアをノックし、ポケモンを捕まえたいから裏庭に入れてくれと頼んだといいます。男は7月29日、ゲームの会社を訴えました。"})
S("m", "normal", "ポケモンGOがアメリカで始まったのは、\n2016年の7月。", LONDON, label="ポケモンGOに集まる人（ロンドン、2016年7月）")
S("m", "normal", "その週から、ニュージャージー州の\nある男の家の前に、\n知らない人が集まり始めたの。", WO_MAP, label="ニュージャージー州ウェストオレンジ（赤）")
S("m", "normal", "訴えによると、みんなスマホを掲げて、\nまるで写真を撮っているみたい\nだったそうよ。", PL_ANC, label="スマホを掲げるプレイヤー（イメージ）")
S("z", "think", "家の前に、\nなにかがいたのだ。", PIKA, label="家の前に、なにか")
S("m", "normal", "しかも、少なくとも5人が、\n玄関のドアをノックして、\nこう頼んだの。", DOOR, label="玄関のノック（イメージ）")
S("m", "normal", "裏庭に入れてくれ。\nポケモンを捕まえたいから。", YARD, label="裏庭に入れてくれ", big="裏庭に入れてくれ", bf="mincho")
S("z", "shock", "知らない人に、\n裏庭を貸すのは怖いのだ。", RING, label="知らない人に裏庭を？")
S("m", "normal", "男の名前は、ジェフリー・マーダー。\nニュージャージー州の、\nウェストオレンジに住んでいたわ。", WO, label="ウェストオレンジの町役場")
S("m", "normal", "配信から1か月もたたない7月29日に、\nカリフォルニアの連邦裁判所に\n訴えを出したの。", COURT, label="サンフランシスコの連邦裁判所の建物")
S("m", "normal", "ポケモンGOをめぐる民事の裁判では、\nこれが最初の1件と報じられたわ。", NEWS, label="最初の民事裁判")
S("z", "think", "訴えた相手は、\nだれなのだ？", JUST, label="訴えた相手は？")
S("m", "normal", "ゲームを作ったナイアンティック、\nそれに任天堂と、株式会社ポケモンよ。", REL_SUE, label="原告と被告")
S("m", "normal", "訴えの中には、こんな言葉があるわ。\n持ち主の許しを得ずに、現実の世界を\n仮想のポケモンでいっぱいにした。", AR, label="訴えの言葉（1）")
S("m", "normal", "その結果起きることを、\nあからさまに無視している。", HANN2, label="訴えの言葉（2）")

# ---- 第二層 ----
T("第二層", "1軒だけじゃなかった", sec="第二層　困っていたのは1軒だけじゃなかった", font="dot",
  x={"head": "ポケモンを探す人は\nホロコースト記念博物館にも\n明け方のマンションにも", "img": [HOLLY], "bubble": "ゾンビなのだ", "who": "z",
     "post": "ポケモンGOの迷惑を訴えた集団訴訟には、墓地やワシントンのホロコースト記念博物館の例も書かれていました。フロリダ州の海沿いのマンションでは、住人が明け方に目を覚ますと、何百人ものプレイヤーがゾンビのように敷地を歩き回っていたといいます。"})
S("z", "think", "でも、それはその家の場所が、\nたまたま悪かっただけなのだ？", LONDON12, label="たまたま悪かった？")
S("m", "normal", "それが、そうでもないの。\nマーダーは、集団訴訟という形で\n訴えていたのよ。", CR1, label="集団訴訟")
S("z", "think", "集団訴訟って、\nなんなのだ？", LUST, label="集団訴訟とは？")
S("m", "normal", "同じ被害を受けた人たちを、\nまとめて代表して訴える仕組みよ。", PL_MEX, label="同じ被害の人をまとめて代表する")
S("m", "normal", "勝てば、名前を出していない人たちにも\n効き目があるの。", SETA, label="名前を出していない人にも効く")
S("m", "normal", "訴えには、ほかの例も書かれていたわ。\n墓地や、ワシントンの\nホロコースト記念博物館にまで。", HOLO, label="アメリカ・ホロコースト記念博物館（ワシントン）")
S("z", "think", "ホロコースト記念博物館って、\nなんなのだ？", HOLO2, label="ホロコースト記念博物館")
S("m", "normal", "第二次世界大戦の時代に、\nナチス・ドイツに殺されたユダヤ人たちを\n悼む博物館よ。", HALL, label="博物館の追悼の間")
S("m", "normal", "博物館の中には、ポケストップが3つもあって、\nスマホを向けてポケモンを探す人がいたの。", TEXT, label="スマホでポケモン探し（イメージ）")
S("z", "sad", "それは、さすがに\n場所を選んでほしいのだ……。", NOPHONE, label="場所を選んで")
S("m", "normal", "博物館も、ゲームから外してほしいと\n動いたわ。このゲームは、追悼の場には\nまったく合わないって。", HOLO_IN, label="博物館はゲームから外してほしい")
S("m", "normal", "ナイアンティックの答えは、\nおかしな場所は、サポートのサイトから\n申し込んでください、だったの。", REL_HOLO, label="ナイアンティックの答え")
S("m", "normal", "ミシガンやフロリダの住人も、\nあとから訴えに加わったわ。", "row:" + MI + "|ミシガン州;" + FL + "|フロリダ州", label="ミシガン州とフロリダ州")
S("m", "normal", "フロリダの、海沿いのマンションでは、\n住人が明け方に目を覚ますと……", POSI, label="ヴィラズ・オブ・ポジターノ（フロリダ州ハリウッド）")
S("m", "normal", "何百人ものプレイヤーが、\n敷地を歩き回っていたそうよ。", FEST10, label="何百人ものプレイヤー（イメージ）")
S("m", "normal", "住人の言い方だと、ゾンビみたいに\n歩き回って、物にぶつかっていた。", ZOMB, label="ゾンビのよう、と住人", big="ゾンビのよう", bf="mincho")
S("z", "think", "画面を見ながら歩くと、\nそうなるのだ……。", PL_ONE, label="画面を見ながら歩くと")
S("m", "normal", "こういう訴えは、最後に\nサンフランシスコの連邦裁判所で、\nひとつの裁判にまとめられたの。", REL_ONE, label="ひとつの裁判にまとめられた")

# ---- 第三層 ----
T("第三層", "画面の中の不法侵入", sec="第三層　画面の中のポケモンは不法侵入なのか", font="reggae",
  x={"head": "画面の中のポケモンを\n人の家に置いたら\n不法侵入？", "img": [PRIV], "bubble": "本物じゃないのだ", "who": "z",
     "post": "ポケモンもポケストップも、スマホの画面の中にしかありません。それを人の家に置いたことは不法侵入なのか。ナイアンティックは、スマホに表示されるだけで、どこへ歩くかはプレイヤーが決めると主張しました。2017年、判事は住人の側に、被害がどうして500万ドルを超えるのかと問いただしています。"})
S("z", "think", "でも、庭に入ったのはプレイヤーなのだ。\nゲームの会社が、悪いのだ？", YK_MIME, label="悪いのはだれ？")
S("m", "normal", "そこが、この裁判の\nいちばん大事なところよ。", ROW_WHO, label="だれの責任？")
S("m", "normal", "ポケモンもポケストップも、\nスマホの画面の中にしかない。", MIRA, label="ジムのある像（ポルトガル）　ジムは画面の中だけ")
S("m", "normal", "それを人の家に置いたことは、\n不法侵入になるのか。", NOTR, label="不法侵入になるのか？", big="画面の中の不法侵入", bf="mincho")
S("z", "think", "本物のポケモンが、\n入ったわけじゃないのだ。", "sil:art:25", label="本物じゃない")
S("m", "normal", "ナイアンティックも、そう言ったわ。\n場所を決めても、それは、プレイヤーの\nスマホに道具が表示されるだけ。", PHONE, label="スマホに表示されるだけ")
S("m", "normal", "どこへ歩くかを決めるのはプレイヤーで、\n利用規約でも、\n私有地に入るのは禁じている。", CONTRACT, label="利用規約で私有地は立ち入り禁止")
S("z", "think", "たしかに、ぼくが勝手に庭に入っても、\nゲームのせいには、できないのだ。", FEST4, label="歩く場所を決めるのはプレイヤー")
S("m", "normal", "住人の側は、こう考えたわ。\n人が集まる目印を勝手に置けば、\n人が入ってくるのは、わかっていたはずだ。", STOP2, label="目印を置けば人は来る")
S("m", "normal", "それに住人たちは、消してほしいと頼んでも、\nなかなか消してもらえなかったの。", STOPW, label="頼んでも消えない")
S("m", "normal", "ミシガン州の夫婦の家の向かいの公園には、\nジムがひとつと、ポケストップが\n少なくとも7つ置かれていたわ。", MI_MAC, label="ミシガン州マコーム郡（赤）")
S("m", "normal", "毎日、何百人ものプレイヤーが集まって、\n夫婦の家がある行き止まりの道に車を止めて、\n出入り口までふさいだそうよ。", STREET, label="家の前の道に車（イメージ）")
S("m", "normal", "窓をのぞき込んだり、\n植え込みを踏み荒らしたり、\n夫婦に悪態をついたりもしたって。", BLINDS, label="窓をのぞき込む（イメージ）")
S("z", "shock", "それは、怒るのも\nわかるのだ。", SCS, label="夫婦の町（ミシガン州セントクレアショアーズ）")
S("m", "normal", "夫婦は、ナイアンティックのサイトの\n申し込みフォームから、消してほしいと\n何度も頼んだ。社長にまでメールしたわ。", REL_ASK, label="消してほしいと何度も頼んだ")
S("m", "normal", "でも、返ってきたのは、\n決まった文の返事ばかりだったと、\n訴えに書いているの。", REL_ASK2, label="決まった文の返事ばかり")
S("m", "normal", "日本でも、同じようなことが起きていたわ。\n広島の、平和記念公園よ。", DOME, label="原爆ドーム（広島）")
S("m", "normal", "原爆の子の像や慰霊碑など、\n公園の中の30か所以上が、\nポケストップやジムになっていたの。", CHILD, label="原爆の子の像（ポケストップになっていた）")
S("m", "normal", "市には、訪れにくくなった、\n異様な雰囲気だ、という苦情も\nたくさん寄せられていたそうよ。", "commons:20181111 Atomic Bomb Dome-5.jpg", label="訪れにくいという苦情")
S("z", "sad", "そこは、ゲームをする場所じゃ\nないのだ。", CENO, label="原爆死没者慰霊碑")
S("m", "normal", "広島市は7月26日に、8月6日の式典までに\n全部消してほしいと、\nナイアンティックにメールで頼んだわ。", CENO2, label="平和記念公園")
S("m", "normal", "市の担当者によると、話し合おうにも、\nナイアンティックの窓口は、\n問い合わせのフォームしかなかったそうよ。", EMAIL, label="窓口はフォームだけ")
S("m", "normal", "ポケストップとジムは、式典の2日前に\n消えたけど、ポケモンは、\nまだ出てきていたの。", "art:1", label="ポケモンは、まだ出ていた")
S("m", "normal", "対応したというメールが届いたのは、\n8月6日の午前2時前。\n式典が始まる、6時間前だったわ。", "commons:Lantern Floating Ceremony in Hiroshima; 2016.jpg", label="原爆の日の灯籠流し（広島、2016年）")
S("z", "shock", "ぎりぎり\nなのだ！", HOUR, label="ぎりぎり")
S("m", "normal", "頼めば、消してもらえることもある。\nでも、いつ、どう答えるかは、\nナイアンティックしだいだったのよ。", "commons:WMUK office - clocks.jpg", label="いつ答えるかは会社しだい")
S("m", "normal", "それに、ミシガンの夫婦は、\nポケモンGOの売り上げの一部を、\n住人に払えとも求めていたわ。", APPST, label="売り上げの一部を住人に")
S("z", "think", "庭を使わせたんだから、\n場所代を払えってことなのだ？", "art:52", label="場所代を払え？")
S("m", "normal", "訴えによると、ポケモンGOはダウンロードが\n3000万回を超えて、3500万ドル以上を\n稼いでいたそうよ。", FEST, label="3000万ダウンロード・3500万ドル以上（訴えより）")
S("z", "think", "どっちの言うことも、\nわかる気がするのだ。", CR_HAN, label="どっちもわかる")
S("m", "normal", "この裁判、一度は止まりかけたの。\n2017年の夏、担当の、ドナート判事が、\n住人の側の弁護士に問いただしたのよ。", CR_EN, label="2017年7月　ドナート判事")
S("m", "normal", "アメリカの連邦裁判所で集団訴訟をするには、\n争う金額が、500万ドルを\n超えていないといけない。", "commons:Gold coins in a stack jo 01.svg", label="集団訴訟は500万ドル超から")
S("m", "normal", "判事は、迷惑や不法侵入の被害に、\nひとつも値段がついていないじゃないか、\nと言ったの。", PRICE, label="被害に値段がついていない", big="500万ドルを超えるのか", bf="mincho")
S("z", "think", "庭をノックされた被害が、\nいくらになるのか、ってことなのだ？", SCALE, label="ノックの被害はいくら？")
S("m", "normal", "そう。このときは訴えがいったん退けられて、\n住人の側は、訴えを書き直したわ。", LAWBOOKS, label="訴えを書き直す")
S("m", "normal", "そして2018年、ナイアンティックが\n訴えをやめさせようとしたとき、\n判事は、それを認めなかった。", GAVEL, label="2018年　訴えは続く")
S("m", "normal", "仮想の不法侵入は、新しい問題。\n答えの出ていない問いがあるのに、\n裁判所の扉を閉めるべきではない。", CDOOR, label="判事の言葉")
S("z", "happy", "じゃあ、とうとう\n答えが出るのだ？", QMARK, label="答えが出る？")
S("m", "normal", "それが、出ないまま終わったの。\n2019年に、話し合いで決着したのよ。\n和解ね。", HAND, label="2019年　和解")

# ---- 第四層 ----
T("第四層", "和解で決まったこと", sec="第四層　和解で決まったこと", font="train",
  x={"head": "ポケモンGOの和解\n家から40メートル以内の\nポケストップは消せる", "img": [LEAGUE], "bubble": "住人の勝ちなのだ", "who": "z",
     "post": "2019年の和解で、ナイアンティックは非を認めないまま、ゲームの仕組みを変えると約束しました。一戸建ての家から40メートル以内のポケストップやジムは頼めば消す、苦情の95%に15日以内に答える、レイドに10人を超える人が集まると注意を出す、などです。"})
S("m", "normal", "ナイアンティックは、自分たちが悪いとは\n認めなかったわ。でも、ゲームの仕組みを\n変えると約束したの。", GO, label="非は認めず、仕組みを変える")
S("m", "normal", "ひとつ目。一戸建ての家から\n40メートル以内のポケストップやジムは、\n持ち主が頼めば消す。", GYM_YK, label="家から40メートル以内は消せる", big="40メートル", bf="mincho")
S("z", "think", "40メートルって、\nどれくらいなのだ？", SIGNPOST, label="40メートルは？")
S("m", "normal", "学校のプールの長さの、\n1倍半くらいね。", POOL, label="プールの長さの1倍半くらい")
S("m", "normal", "ふたつ目。苦情が来たら、毎年、\n苦情の95パーセントに、\n15日以内に答えを出す。", REL_FIX, label="苦情の95%に15日以内")
S("z", "happy", "返事を待つのに、\n期限ができるのだ。", "commons:WallCalendar.jpg", label="返事に期限ができる")
S("m", "normal", "みっつ目。レイドバトルに、\n10人より多いプレイヤーが集まると、\n周りに気を配るよう、画面に注意が出る。", RAID, label="レイドに集まるプレイヤー（オクラホマ州）")
S("z", "surprise", "レイドで人が集まりすぎると、\nゲームが注意してくれるのだ？", "art:150", label="ゲームが注意する")
S("m", "normal", "それに、市や郡が頼めば、\n公園の中のポケストップやジムは、\n公園が開いている時間しか使えなくする。", PARKCL, label="公園は開いている時間だけ")
S("m", "normal", "約束を守っているかは、3年間、\n外の人が調べる。\nその費用も、ナイアンティックが払うの。", CPA, label="3年間、外の人が調べる（イメージ）")
S("z", "happy", "住人の言うことが、\nほとんど通ったのだ。\n住人の勝ちなのだ。", "commons:Pokémon Go players in Aka Renga Park in Pokémon GO PARK 3 (Yokohama, 2017).jpg", label="住人の勝ち？")

# ---- 最深層 ----
T("最深層", "お金はだれのところへ", sec="最深層　お金はだれのところへ行ったのか", font="mincho",
  x={"head": "ポケモンGO裁判\n住人12人は1人1000ドル\n弁護士は400万ドル", "img": [LAWF], "bubble": "桁が違うのだ", "who": "z",
     "post": "ポケモンGOの迷惑を訴えた集団訴訟で、名前を出した住人12人が受け取ったのは1人1000ドル。ほかの住人はお金をもらえませんでした。一方、住人の側の弁護士事務所には400万ドルが認められました。2017年に判事が「被害は500万ドルを超えるのか」と問いただした裁判です。"})
S("m", "normal", "それが、お金の話になると\n変わるの。", DOLLAR, label="お金の話")
S("m", "normal", "名前を出して訴えた住人は、12人。\n住人の側は、1人2500ドルを\n求めていたわ。", OBV, label="1人2500ドルを求めた")
S("m", "normal", "でも判事は、そこまで高くする理由はない\nとして、1人1000ドルに下げたの。\n当時のお金で、約11万円よ。", YEN, label="1人1000ドル（約11万円）", big="1人1000ドル", bf="mincho")
S("z", "think", "冒頭の11万円なのだ。\nほかの住人は、\nいくらもらえたのだ？", HOLLY, label="ほかの住人は？")
S("m", "normal", "ポケストップから100メートル以内に\n住んでいる人は、みんな、\nこの裁判の仲間に入っていたわ。", REL_100, label="100メートル以内の住人みんな")
S("m", "normal", "でも、受け取れたのは、\nさっきの仕組みの変更だけ。\nお金は、0円よ。", WALLET, label="お金は0円", big="0円", bf="mincho")
S("z", "sad", "0円……。\nそれで、4億円の弁護士は？", LAWYER, label="4億円の弁護士は？")
S("m", "normal", "住人の側の弁護士事務所は、\n最大800万ドルを求めていたわ。\n2500時間以上を、この裁判に使ったって。", POCKETW, label="最大800万ドルを請求")
S("m", "normal", "認められたのは、400万ドル。\n当時のお金で、約4億円よ。", BILLS_HAND, label="400万ドル（約4億円）", big="400万ドル", bf="mincho")
S("z", "shock", "住人12人を全部足しても、\n約130万円なのだ……。", CALC2, label="12人で約130万円")
S("m", "normal", "2017年に判事が聞いたこと、覚えてる？\n住人の被害は、500万ドルを超えるのかって。", CR_WEB, label="500万ドルを超えるのか？")
S("z", "surprise", "あっ。", "art:54", label="あっ")
S("m", "normal", "結局、住人に払われたのは、\n12人で合わせて、1万2000ドル。", REL_MONEY, label="お金の行き先")
S("m", "normal", "500万ドルに近かったのは、\n弁護士への支払いのほうだったわ。", BRIEF, label="500万ドルに近かったのは弁護士")
S("z", "think", "訴えた本人より、弁護士のほうが、\nずっともらったのだ。", "art:53", label="弁護士のほうがずっと")
S("m", "normal", "ただ、この和解は、もともと\nお金を配るためではなく、\nゲームの仕組みを変えるためのものだったの。", AKA, label="仕組みを変えるための和解")
S("m", "normal", "お金がほしい人は、自分でもう一度\n訴えないといけない。\nそういう和解だったのよ。", REL_SUE2, label="お金は自分で訴える")

# ---- まとめ ----
S("m", "think", "今日の話をまとめると、庭にポケモンを置かれた\n住人たちは、ポケストップを消してもらう権利を\n勝ち取った。", CUP, label="今日のまとめ", sec="まとめ")
S("m", "normal", "でも、お金は、ほとんど\n弁護士のところへ行った。", COINS2, label="お金は弁護士へ")
S("z", "think", "ぼく、目の前がポケストップの家は、\nやめるのだ。", "art:143", label="ポケストップの家はやめる")
S("m", "normal", "あら、どうして？", "sil:" + REAL_STOP, label="どうして？")
S("z", "sad", "知らない人に、裏庭に入れてくれって\n言われても、訴えてぼくがもらえるのは、\n0円なのだ。", "commons:Cartoon Guy Throwing His Empty Wallet In Anger.svg", label="訴えても0円")
S("m", "normal", "12人の側に入れば、11万円よ。", "commons:Briefcase and phone.jpg", label="12人なら11万円")
S("z", "happy", "……それなら、ポケストップで\n道具をもらい続けたほうが、得なのだ。", "art:143^art:25", label="道具をもらい続けるほうが得")
S("z", "normal", "今日の採掘はここまでなのだ。\nチャンネル登録も、よろしくなのだ。", "art:133", label="今日の採掘はここまで")
L.append({"type": "ed"})

# 読みとアクセントの直し（2026-12-05 読みの確認で、数字の割れ・句の割れ・頭高の誤りを見つけた行）
KANA = {
 "そう訴えた住人たちが": "ソオ'/ウッタ'エタ/ジュウニン'タチガ、サ'イバンデ/ウケト'ッタ/オカネワ'、_ヒト'リ/ヤ'ク/ジュウイチマ'ンエン",
 "ゲームを作ったナイアンティック": "ゲ'エムオ/_ツク'ッタ/ナイアンティ'ック、ソレニ'/ニンテンドオト'、カブ_シキガ'イシャ/ポケモンヨ'",
 "判事は、迷惑や不法侵入の被害に": "ハ'ンジワ、メ'エワクヤ/フホオシ'ンニュウノ/ヒ'ガイニ、_ヒト'ツモ/ネダンガ'/ツ'イテ/イナイジャナイ'カ、トイッタ'ノ",
 "それを人の家に置いたことは": "ソレオ'/_ヒトノ'/イエ'ニ/オイタ'/コト'ワ、フホオシ'ンニュウニ/ナ'ルノカ",
 "仮想の不法侵入は、新しい問題": "カソオノ'/フホオシ'ンニュウワ、アタラシ'イ/モンダイ'、コタ'エノ/デ'テイナイ/トイガ'/ア'ルノニ、サイバンショ'ノ/トビラオ'/シメ'ルベキデワナイ",
 "みっつ目。レイドバトルに": "ミッツ'メ、レイドバ'トルニ、ジュ'ウニンヨリ/オ'オイ/プレ'イヤアガ/アツマ'ルト、マワリニ'/キオ'/クバ'ル/ヨ'オ、ガメンニ'/チュ'ウイガ/デ'ル",
 "でも判事は、そこまで高くする": "デ'モ/ハ'ンジワ、ソコマ'デ/タカ'_クスル/リユウワ'/ナ'イト/_シテ'、_ヒト'リ/セ'ンドルニ/サゲ'タノ、ト'オジノ/オカネデ'、ヤ'ク/ジュウイチマ'ンエンヨ",
 "でも、受け取れたのは": "デ'モ、ウケトレ'タノワ、サ'ッキノ/_シクミノ'/ヘンコオダケ'、オカネワ'、ゼ'ロエンヨ",
 "0円……。": "ゼ'ロエン、ソレデ'、ヨンオク'エンノ/ベンゴ'シワ？",
 "知らない人に、裏庭に入れてくれって": "シラナイ'/_ヒトニ'、ウラニワニ'/イレテクレッテ'/イワレテモ'、ウッタ'エテ/ボ'クガ/モラエルノワ'、ゼ'ロエンナノダ",
 "住人12人を全部足しても": "ジュウニン'/ジュウニ'ニンオ/ゼ'ンブ/タ_シテモ'、ヤ'ク/ヒャクサンジュウマ'ンエンナノダ",
}
for l in L:
    for k, v in KANA.items():
        if l.get("t", "").replace("\n", "").startswith(k): l["kana"] = v

script = {
    "no": 25,
    "title": "【ポケモンGO裁判】庭に押しかけられた住人は11万円、弁護士は4億円",
    "neta": "ポケモンGOで庭に押しかけられた住人の集団訴訟（新規）",
    "thumb": {"file": "thumbnail.png", "layout": "v2", "pre": "ポケモンGO裁判", "big": ["住人 11万円", "弁護士 4億円"], "hl": 1, "hl_color": "red",
              "fonts": ["potta", "mincho"], "pre_font": "maru", "pre_size": 62, "back": MONEY,
              "photo": HANN, "photo_label": "ポケモンGOに集まる人たち", "chara": None,
              "sticker": {"img": GO, "h": 200, "x": 1030, "y": 360}, "big_w": 640},
    "lines": L,
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(script, open(os.path.join(here, "script.json"), "w"), ensure_ascii=False, indent=1)
n = sum(len(l.get("t", "").replace("\n", "")) for l in L)
print(len(L), "行", n, "字")
