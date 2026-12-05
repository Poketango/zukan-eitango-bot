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
FEST = "commons:Pokemon go fest.jpg"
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
PIKA = "art:25"

# ---- つかみ ----
S("m", "normal", "ポケモンGOのせいで、\n家の庭に知らない人が押しかけた。", YARD,
  sec="ポケモン雑学採掘場", label="アメリカの家の庭（ニュージャージー州）")
S("m", "normal", "そう訴えた住人たちが、裁判で\n受け取ったお金は、1人約11万円。", BILL, label="住人は1人約11万円",
  big="住人 1人11万円", bf="mincho")
S("z", "think", "11万円……。まあ、\nもらえただけ、いいのだ？", BILL, label="もらえただけいい？")
S("m", "normal", "同じ裁判で、住人の側の\n弁護士に払われたのは、約4億円よ。", MONEY, label="弁護士には約4億円",
  big="弁護士 4億円", bf="mincho")
S("z", "shock", "桁が3つも\n違うのだ！？", MONEY, label="桁が3つ違う")
L.append({"type": "op", "w": "m", "t": "ポケモンの深い雑学を掘り出す、\nポケモン雑学採掘場。",
          "say": "ポケモンの深い雑学を掘り出す、ポケモン雑学さいくつじょう。"})

# ---- 導入 ----
S("z", "happy", "めたん、ぼくは引っ越すなら、\n目の前がポケストップの家がいいのだ。", STOP,
  sec="導入　家の前がポケストップだったら", label="ポケストップ（スイス・ベルン）")
S("z", "happy", "寝ながら、\n道具がもらえるのだ。", STOP, label="寝ながら道具")
S("m", "normal", "便利よね。でも、それを迷惑だと思って、\nポケモンGOの会社を訴えた人たちがいるの。", GO, label="ポケモンGO")
S("z", "think", "ポケストップが近いのが、\n迷惑なのだ？", STOP, label="ポケストップが迷惑？")
S("m", "normal", "ポケストップだけじゃないわ。\nポケモンを探す人が、家の庭にまで\n入ってこようとしたのよ。", PL_MEX, label="ポケモンGOのプレイヤー（メキシコシティ）")
T("本日の採掘", "画面の中のポケモンで、\n会社は訴えられるのか？", font="mincho")

# ---- 第一層 ----
T("第一層", "裏庭に入れてくれ", sec="第一層　裏庭に入れてくれと頼まれた男", font="deco",
  x={"head": "ポケモンGOの配信の週\n知らない5人が\n裏庭に入れてと頼んだ", "img": [YARD], "bubble": "怖いのだ", "who": "z",
     "post": "2016年7月、ポケモンGOがアメリカで始まった週から、ニュージャージー州の男の家の前に、スマホを掲げた知らない人が集まり始めました。少なくとも5人がドアをノックし、ポケモンを捕まえたいから裏庭に入れてくれと頼んだといいます。男は7月29日、ゲームの会社を訴えました。"})
S("m", "normal", "ポケモンGOがアメリカで始まったのは、\n2016年の7月。", GO, label="ポケモンGO（2016年7月）")
S("m", "normal", "その週から、ニュージャージー州の\nある男の家の前に、\n知らない人が集まり始めたの。", WO_MAP, label="ニュージャージー州ウェストオレンジ（赤）")
S("m", "normal", "訴えによると、みんなスマホを掲げて、\nまるで写真を撮っているみたい\nだったそうよ。", PL_ANC, label="スマホを掲げるプレイヤー（イメージ）")
S("z", "think", "家の前に、\nなにかがいたのだ。", PIKA, label="家の前に、なにか")
S("m", "normal", "しかも、少なくとも5人が、\n玄関のドアをノックして、\nこう頼んだの。", DOOR, label="玄関のノック（イメージ）")
S("m", "normal", "裏庭に入れてくれ。\nポケモンを捕まえたいから。", YARD, label="裏庭に入れてくれ", big="裏庭に入れてくれ", bf="mincho")
S("z", "shock", "知らない人に、\n裏庭を貸すのは怖いのだ。", YARD, label="知らない人に裏庭を？")
S("m", "normal", "男の名前は、ジェフリー・マーダー。\nニュージャージー州の、\nウェストオレンジに住んでいたわ。", WO, label="ウェストオレンジの町役場")
S("m", "normal", "配信から1か月もたたない7月29日に、\nカリフォルニアの連邦裁判所に\n訴えを出したの。", GAVEL, label="2016年7月29日に提訴")
S("m", "normal", "ポケモンGOをめぐる民事の裁判では、\nこれが最初の1件と報じられたわ。", GAVEL, label="最初の民事裁判")
S("z", "think", "訴えた相手は、\nだれなのだ？", GAVEL, label="訴えた相手は？")
S("m", "normal", "ゲームを作ったナイアンティック、\nそれに任天堂と、株式会社ポケモンよ。", NIN, label="任天堂の本社（京都）")
S("m", "normal", "訴えの中には、こんな言葉があるわ。\n持ち主の許しを得ずに、現実の世界を\n仮想のポケモンでいっぱいにした。", AR, label="訴えの言葉（1）")
S("m", "normal", "その結果起きることを、\nあからさまに無視している。", AR, label="訴えの言葉（2）")

# ---- 第二層 ----
T("第二層", "1軒だけじゃなかった", sec="第二層　困っていたのは1軒だけじゃなかった", font="dot",
  x={"head": "ポケモンを探す人は\nホロコースト記念博物館にも\n明け方のマンションにも", "img": [POSI], "bubble": "ゾンビなのだ", "who": "z",
     "post": "ポケモンGOの迷惑を訴えた集団訴訟には、墓地やワシントンのホロコースト記念博物館の例も書かれていました。フロリダ州の海沿いのマンションでは、住人が明け方に目を覚ますと、何百人ものプレイヤーがゾンビのように敷地を歩き回っていたといいます。"})
S("z", "think", "でも、それはその家の場所が、\nたまたま悪かっただけなのだ？", WO_MAP, label="たまたま悪かった？")
S("m", "normal", "それが、そうでもないの。\nマーダーは、集団訴訟という形で\n訴えていたのよ。", GAVEL, label="集団訴訟")
S("z", "think", "集団訴訟って、\nなんなのだ？", GAVEL, label="集団訴訟とは？")
S("m", "normal", "同じ被害を受けた人たちを、\nまとめて代表して訴える仕組みよ。", PL_MEX, label="同じ被害の人をまとめて代表する")
S("m", "normal", "勝てば、名前を出していない人たちにも\n効き目があるの。", PL_MEX, label="名前を出していない人にも効く")
S("m", "normal", "訴えには、ほかの例も書かれていたわ。\n墓地や、ワシントンの\nホロコースト記念博物館にまで。", HOLO, label="アメリカ・ホロコースト記念博物館（ワシントン）")
S("z", "think", "ホロコースト記念博物館って、\nなんなのだ？", HOLO, label="ホロコースト記念博物館")
S("m", "normal", "第二次世界大戦の時代に、\nナチス・ドイツに殺されたユダヤ人たちを\n悼む博物館よ。", HOLO, label="ナチス・ドイツに殺されたユダヤ人を悼む")
S("m", "normal", "そこで、スマホを向けて\nポケモンを探す人がいたの。", HOLO, label="博物館でポケモン探し")
S("z", "sad", "それは、さすがに\n場所を選んでほしいのだ……。", HOLO, label="場所を選んで")
S("m", "normal", "ミシガンやフロリダの住人も、\nあとから訴えに加わったわ。", FL, label="フロリダ州")
S("m", "normal", "フロリダの、海沿いのマンションでは、\n住人が明け方に目を覚ますと……", POSI, label="ヴィラズ・オブ・ポジターノ（フロリダ州ハリウッド）")
S("m", "normal", "何百人ものプレイヤーが、\n敷地を歩き回っていたそうよ。", POSI, label="何百人ものプレイヤー")
S("m", "normal", "住人の言い方だと、ゾンビみたいに\n歩き回って、物にぶつかっていた。", PL_ONE, label="ゾンビのよう、と住人", big="ゾンビのよう", bf="mincho")
S("z", "think", "画面を見ながら歩くと、\nそうなるのだ……。", PL_ONE, label="画面を見ながら歩くと")
S("m", "normal", "こういう訴えは、最後に\nサンフランシスコの連邦裁判所で、\nひとつの裁判にまとめられたの。", COURT, label="サンフランシスコの連邦裁判所")

# ---- 第三層 ----
T("第三層", "画面の中の不法侵入", sec="第三層　画面の中のポケモンは不法侵入なのか", font="reggae",
  x={"head": "画面の中のポケモンを\n人の家に置いたら\n不法侵入？", "img": [NOTR], "bubble": "本物じゃないのだ", "who": "z",
     "post": "ポケモンもポケストップも、スマホの画面の中にしかありません。それを人の家に置いたことは不法侵入なのか。ナイアンティックは、スマホに表示されるだけで、どこへ歩くかはプレイヤーが決めると主張しました。2017年、判事は住人の側に、被害がどうして500万ドルを超えるのかと問いただしています。"})
S("z", "think", "でも、庭に入ったのはプレイヤーなのだ。\nゲームの会社が、悪いのだ？", PL_ANC, label="悪いのはだれ？")
S("m", "normal", "そこが、この裁判の\nいちばん大事なところよ。", COURT, label="いちばん大事なところ")
S("m", "normal", "ポケモンもポケストップも、\nスマホの画面の中にしかない。", AR, label="画面の中にしかない")
S("m", "normal", "それを人の家に置いたことは、\n不法侵入になるのか。", NOTR, label="不法侵入になるのか？", big="画面の中の不法侵入", bf="mincho")
S("z", "think", "本物のポケモンが、\n入ったわけじゃないのだ。", PIKA, label="本物じゃない")
S("m", "normal", "ナイアンティックも、そう言ったわ。\n場所を決めても、それは、プレイヤーの\nスマホに道具が表示されるだけ。", AR, label="スマホに表示されるだけ")
S("m", "normal", "どこへ歩くかを決めるのはプレイヤーで、\n利用規約でも、\n私有地に入るのは禁じている。", NOTR, label="利用規約で私有地は立ち入り禁止")
S("m", "normal", "住人の側は、こう考えたわ。\n人が集まる目印を勝手に置けば、\n人が入ってくるのは、わかっていたはずだ。", STOP, label="目印を置けば人は来る")
S("z", "think", "どっちの言うことも、\nわかる気がするのだ。", COURT, label="どっちもわかる")
S("m", "normal", "この裁判、一度は止まりかけたの。\n2017年の夏、担当の、ドナート判事が、\n住人の側の弁護士に問いただしたのよ。", COURT, label="2017年7月　ドナート判事")
S("m", "normal", "アメリカの連邦裁判所で集団訴訟をするには、\n争う金額が、500万ドルを\n超えていないといけない。", MONEY, label="集団訴訟は500万ドル超から")
S("m", "normal", "判事は、迷惑や不法侵入の被害に、\nひとつも値段がついていないじゃないか、\nと言ったの。", GAVEL, label="被害に値段がついていない", big="500万ドルを超えるのか", bf="mincho")
S("z", "think", "庭をノックされた被害が、\nいくらになるのか、ってことなのだ？", DOOR, label="ノックの被害はいくら？")
S("m", "normal", "そう。このときは訴えがいったん退けられて、\n住人の側は、訴えを書き直したわ。", GAVEL, label="訴えをいったん退ける")
S("m", "normal", "そして2018年、ナイアンティックが\n訴えをやめさせようとしたとき、\n判事は、それを認めなかった。", COURT, label="2018年　訴えは続く")
S("m", "normal", "仮想の不法侵入は、新しい問題。\n答えの出ていない問いがあるのに、\n裁判所の扉を閉めるべきではない。", COURT, label="判事の言葉")
S("z", "happy", "じゃあ、とうとう\n答えが出るのだ？", GAVEL, label="答えが出る？")
S("m", "normal", "それが、出ないまま終わったの。\n2019年に、話し合いで決着したのよ。\n和解ね。", GAVEL, label="2019年　和解")

# ---- 第四層 ----
T("第四層", "和解で決まったこと", sec="第四層　和解で決まったこと", font="train",
  x={"head": "ポケモンGOの和解\n家から40メートル以内の\nポケストップは消せる", "img": [STOP], "bubble": "住人の勝ちなのだ", "who": "z",
     "post": "2019年の和解で、ナイアンティックは非を認めないまま、ゲームの仕組みを変えると約束しました。一戸建ての家から40メートル以内のポケストップやジムは頼めば消す、苦情の95%に15日以内に答える、レイドに10人を超える人が集まると注意を出す、などです。"})
S("m", "normal", "ナイアンティックは、自分たちが悪いとは\n認めなかったわ。でも、ゲームの仕組みを\n変えると約束したの。", GO, label="非は認めず、仕組みを変える")
S("m", "normal", "ひとつ目。一戸建ての家から\n40メートル以内のポケストップやジムは、\n持ち主が頼めば消す。", STOP, label="家から40メートル以内は消せる", big="40メートル", bf="mincho")
S("z", "think", "40メートルって、\nどれくらいなのだ？", POOL, label="40メートルは？")
S("m", "normal", "学校のプールの長さの、\n1倍半くらいね。", POOL, label="プールの長さの1倍半くらい")
S("m", "normal", "ふたつ目。苦情が来たら、毎年、\n苦情の95パーセントに、\n15日以内に答えを出す。", STOP, label="苦情の95%に15日以内")
S("m", "normal", "みっつ目。レイドバトルに、\n10人より多いプレイヤーが集まると、\n周りに気を配るよう、画面に注意が出る。", RAID, label="レイドに集まるプレイヤー（オクラホマ州）")
S("z", "surprise", "レイドで人が集まりすぎると、\nゲームが注意してくれるのだ？", RAID, label="ゲームが注意する")
S("m", "normal", "それに、市や郡が頼めば、\n公園の中のポケストップやジムは、\n公園が開いている時間しか使えなくする。", FEST, label="公園は開いている時間だけ")
S("m", "normal", "約束を守っているかは、3年間、\n外の人が調べる。\nその費用も、ナイアンティックが払うの。", GO, label="3年間の監査")
S("z", "happy", "住人の言うことが、\nほとんど通ったのだ。\n住人の勝ちなのだ。", YARD, label="住人の勝ち？")

# ---- 最深層 ----
T("最深層", "お金はだれのところへ", sec="最深層　お金はだれのところへ行ったのか", font="mincho",
  x={"head": "ポケモンGO裁判\n住人12人は1人1000ドル\n弁護士は400万ドル", "img": [MONEY], "bubble": "桁が違うのだ", "who": "z",
     "post": "ポケモンGOの迷惑を訴えた集団訴訟で、名前を出した住人12人が受け取ったのは1人1000ドル。ほかの住人はお金をもらえませんでした。一方、住人の側の弁護士事務所には400万ドルが認められました。2017年に判事が「被害は500万ドルを超えるのか」と問いただした裁判です。"})
S("m", "normal", "それが、お金の話になると\n変わるの。", MONEY, label="お金の話")
S("m", "normal", "名前を出して訴えた住人は、12人。\n住人の側は、1人2500ドルを\n求めていたわ。", BILL, label="1人2500ドルを求めた")
S("m", "normal", "でも判事は、そこまで高くする理由はない\nとして、1人1000ドルに下げたの。\n当時のお金で、約11万円よ。", BILL, label="1人1000ドル（約11万円）", big="1人1000ドル", bf="mincho")
S("z", "think", "冒頭の11万円なのだ。\nほかの住人は、\nいくらもらえたのだ？", BILL, label="ほかの住人は？")
S("m", "normal", "ポケストップから100メートル以内に\n住んでいる人は、みんな、\nこの裁判の仲間に入っていたわ。", STOP, label="100メートル以内の住人みんな")
S("m", "normal", "でも、受け取れたのは、\nさっきの仕組みの変更だけ。\nお金は、0円よ。", STOP, label="お金は0円", big="0円", bf="mincho")
S("z", "sad", "0円……。\nそれで、4億円の弁護士は？", MONEY, label="4億円の弁護士は？")
S("m", "normal", "住人の側の弁護士事務所は、\n最大800万ドルを求めていたわ。\n2500時間以上を、この裁判に使ったって。", MONEY, label="最大800万ドルを請求")
S("m", "normal", "認められたのは、400万ドル。\n当時のお金で、約4億円よ。", MONEY, label="400万ドル（約4億円）", big="400万ドル", bf="mincho")
S("z", "shock", "住人12人を全部足しても、\n約130万円なのだ……。", BILL, label="12人で約130万円")
S("m", "normal", "2017年に判事が聞いたこと、覚えてる？\n住人の被害は、500万ドルを超えるのかって。", GAVEL, label="500万ドルを超えるのか？")
S("z", "surprise", "あっ。", GAVEL, label="あっ")
S("m", "normal", "結局、住人に払われたのは、\n12人で合わせて、1万2000ドル。", BILL, label="住人には合わせて1万2000ドル")
S("m", "normal", "500万ドルに近かったのは、\n弁護士への支払いのほうだったわ。", MONEY, label="500万ドルに近かったのは弁護士")
S("z", "think", "訴えた本人より、弁護士のほうが、\nずっともらったのだ。", MONEY, label="弁護士のほうがずっと")
S("m", "normal", "ただ、この和解は、もともと\nお金を配るためではなく、\nゲームの仕組みを変えるためのものだったの。", GO, label="仕組みを変えるための和解")
S("m", "normal", "お金がほしい人は、自分でもう一度\n訴えないといけない。\nそういう和解だったのよ。", GAVEL, label="お金は個別に訴える")

# ---- まとめ ----
S("m", "think", "今日の話をまとめると、庭にポケモンを置かれた\n住人たちは、ポケストップを消してもらう権利を\n勝ち取った。", STOP, label="今日のまとめ", sec="まとめ")
S("m", "normal", "でも、お金は、ほとんど\n弁護士のところへ行った。", MONEY, label="お金は弁護士へ")
S("z", "think", "ぼく、目の前がポケストップの家は、\nやめるのだ。", STOP, label="ポケストップの家はやめる")
S("m", "normal", "あら、どうして？", STOP, label="どうして？")
S("z", "sad", "知らない人に、裏庭に入れてくれって\n言われても、訴えてぼくがもらえるのは、\n0円なのだ。", YARD, label="訴えても0円")
S("m", "normal", "12人の側に入れば、11万円よ。", BILL, label="12人なら11万円")
S("z", "happy", "……それなら、ポケストップで\n道具をもらい続けたほうが、得なのだ。", STOP, label="道具をもらい続けるほうが得")
S("z", "normal", "今日の採掘はここまでなのだ。\nチャンネル登録も、よろしくなのだ。", GO, label="今日の採掘はここまで")
L.append({"type": "ed"})

script = {
    "no": 25,
    "title": "【ポケモンGO裁判】庭に押しかけられた住人は11万円、弁護士は4億円",
    "neta": "ポケモンGOで庭に押しかけられた住人の集団訴訟（新規）",
    "thumb": {"layout": "v2", "pre": "ポケモンGO裁判", "big": ["住人 11万円", "弁護士 4億円"], "hl": 1, "hl_color": "red",
              "fonts": ["potta", "mincho"], "pre_font": "maru", "pre_size": 62, "back": MONEY,
              "photo": YARD, "photo_label": "押しかけられた庭", "chara": None,
              "sticker": {"img": GO, "h": 200, "x": 1030, "y": 360}, "big_w": 640},
    "lines": L,
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(script, open(os.path.join(here, "script.json"), "w"), ensure_ascii=False, indent=1)
n = sum(len(l.get("t", "").replace("\n", "")) for l in L)
print(len(L), "行", n, "字")
