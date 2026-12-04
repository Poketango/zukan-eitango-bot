import json, os
# 第024回 台本（コロナの支援金でリザードンのカードを買った男は、「判事に嫌われた」と控訴した。）
# 2026-12-05 定期作業で作成。ネタ帳「コロナの支援金でリザードンのカードを買った男が禁錮3年になり、控訴でも負けた」（新しく足した）。
# SNS実験記録（採掘場の横動画）の追加の実験：12/1〜12/14公開分は「事件・裁判・禁止・処分」に関わる現実の出来事 → 有罪・控訴の話。
# 裏取り（判決文と司法省の発表は原文を直接読んだ）：
#   31歳、ジョージア州ダブリン、ローレンス郡：司法省 2021-10-29・2022-03-07、WSB-TV、NBC、AJC
#   2020年7月ごろから申請、entertainment services、従業員10人、売上23万5000ドル：司法省、AJC、Global News、KOMO
#   8万5000ドル、2020年8月4日に入金：司法省（日付は司法省だけ。台本では「2020年8月」）、AJC
#   5万7789ドルでポケモンカード1枚、「Charizard」を没収：司法省 2022-03-07、控訴審判決文、NBC、Kotaku、Fortune
#   通信詐欺1件、禁錮36か月、罰金1万ドル、賠償8万5000ドル、保護観察3年、連邦に仮釈放なし：司法省、AJC、Global News
#   目安（量刑ガイドライン）8〜14か月、法定刑の上限240か月：第11巡回控訴裁判所 判決 No. 22-10924（2023-01-18、published）、Justia、CourtListener
#   地裁の判事の言葉（national benevolence、demonstrate to the world）、控訴の主張（嫌われた、支援は終わった）、bears to honey、脚注3、AFFIRMED：判決文
#   moths to the flame、trivial collectible items：司法省 2022-03-07、WSB-TV、AJC、Global News
#   EIDL：CARES Act（2020-03-27）、自己申告で審査、前払い最大1万ドル：SBA OIG 報告書 21-02、23-09
#   不正の可能性2000億ドル超・17％以上：SBA OIG 23-09（2023-06-27）、NPR。SBA自身の見積もり約360億ドル：NPR
#   2020年10月、初版リザードン PSA10 が約18万ドル：Kotaku、Hypebeast。PSA の受付停止 2021年3月：TMZ、Pre-War Cards
#   フロリダの男がPPPの390万ドルでランボルギーニ、6年以上：司法省、Yahoo
# 使っていないもの：カードの版や鑑定の点数（報道の推測だけ）、本人の名前（出さない）、裁判が開かれた建物（未確認）、EIDLの内訳1360億ドル（報告書だけ）。
L = []
def S(w, face, t, img=None, **kw):
    d = {"w": w, "face": face, "t": t}
    if img: d["img"] = img
    d.update(kw); L.append(d)
def T(sub, t, sec=None, **kw):
    L.append({"type": "title", "sub": sub, "t": t, **({"sec": sec} if sec else {}), **kw})

# コモンズ（2026-12-05 に内蔵ブラウザで実在と中身を確かめた）
DUB_CH = "commons:Dublin City Hall, Dublin.jpg"
DUB_AIR = "commons:Air view, Dublin, Georgia (8367048603).jpg"
DUB_ST = "commons:Jackson Street, Dublin, Georgia (8367048827).jpg"
DUB_CARD = "commons:Greetings from Dublin, Georgia - Large Letter Postcard (14257926757).jpg"
DUB_MALL = "commons:Dublin Mall Exterior 2023.jpg"
CT_DUB = "commons:Federal Building and US Courthouse, Dublin, GA, US.jpg"
GA_MAP = "commons:Map of Georgia highlighting Laurens County.svg"
GA_LOC = "commons:USA Georgia location map.svg"
SBA = "commons:Seal of the United States Small Business Administration.svg"
SBA_OIG = "commons:Seal of the US Small Business Administration Office of Inspector General.svg"
SBA_LOGO = "commons:US-SmallBusinessAdmin-Logo.svg"
CAP = "commons:US Capitol July 2020.jpg"
CLOSED = "commons:Businesses closed in Portland because of Coronavirus .jpeg"
CLOSED2 = "commons:Euphorbia Kava Bar closed New Orleans March 2020 - sign in door.jpg"
VIRUS = "commons:SARS-CoV-2 (CDC-23312).png"
MONEY = "commons:Money - Flickr - Tracy O.jpg"
BILL = "commons:U.S. hundred dollar bill, 1999.jpg"
LAMBO = "commons:Lamborghini Huracan Evo, GIMS 2019, Le Grand-Saconnex (GIMS1010).jpg"
GAVEL = "commons:Courtroom One Gavel - Flickr - Joe Gratz.jpg"
TUTTLE = "commons:Elbert-P-Tuttle-US-Courthouse-01.jpg"
CELL = "commons:Cell Alcatraz Federal Prison.JPG"
MOTH = "commons:Moth Flame Wiki.jpg"
BEAR = "commons:Honey bear in the zoo.jpg"
PCOLL = "commons:Pokemon collection.jpg"
PBATTLE = "commons:POKEMON card battle.jpg"
PTCG = "commons:Pyrkon 2022 Pokemon Trading Card Game.jpg"
FIRSTED = "commons:Pokémon TCG First Edition symbol.png"
PCENTER = "commons:Mega Tokyo Pokémon Center 2.jpg"
# ポケモン
CHARI = "art:6"
CHARI_CARD = "web:https://images.pokemontcg.io/base1/4_hires.png^art:6"
BASE_LOGO = "web:https://images.pokemontcg.io/base1/logo.png^" + FIRSTED
# 判決文（第11巡回控訴裁判所 No. 22-10924 の PDF から切り出し、引用に黄色の印）
D_CAP = "doc_caption.png"
D_RANGE = "doc_range.png"
D_LEVEL = "doc_level.png"
D_BENEV = "doc_benev.png"
D_WORLD = "doc_world.png"
D_LIKE = "doc_like.png"
D_FN3 = "doc_fn3.png"
D_ENDED = "doc_ended.png"
D_BEARS = "doc_bears.png"
D_NOTS = "doc_notsurp.png"
D_AFF = "doc_affirmed.png"
D_CALC = "doc_calc.png"
D_CULP = "doc_culp.png"
D_NONARG = "doc_nonarg.png"
# 司法省（ジョージア州南部地区連邦検事局）の発表 2022-03-07
J_TITLE = "doj_title.png"
J_LEAD = "doj_lead.png"
J_CHARI = "doj_charizard.png"
J_MOTH = "doj_moths.png"
J_TRIV = "doj_trivial.png"
J_36 = "doj_36.png"

# ---- コールドオープン ----
S("m", "normal", "コロナの時期に、国から借りた支援金で、\nリザードンのカードを1枚買った男がいるの。", CHARI_CARD,
  sec="ポケモン雑学採掘場", label="リザードンのカード（例）")
S("z", "shock", "支援金で、\nリザードンなのだ！？", CHARI, label="リザードン")
S("m", "normal", "男は、禁錮3年。\nしかも、刑の目安の、\n2倍を超える重さだったの。", J_36, label="アメリカ司法省の発表",
  big="目安の 2倍超", bf="mincho")
S("m", "normal", "男は、判事に嫌われたから重くなったと、\n控訴したわ。", D_LIKE, label="控訴の判決文「判事は彼を嫌った」")
S("z", "surprise", "嫌われたから、\nなのだ！？", GAVEL, label="判事に嫌われた？")
L.append({"type": "op", "w": "m", "t": "ポケモンの深い雑学を掘り出す、\nポケモン雑学採掘場。",
          "say": "ポケモンの深い雑学を掘り出す、ポケモン雑学さいくつじょう。"})

# ---- 導入 ----
S("z", "happy", "めたん、見てほしいのだ。\nおこづかいで、ポケモンカードの\nパックを買ってきたのだ。", PBATTLE, sec="導入　カード1枚の値段",
  label="ポケモンカード")
S("m", "normal", "いいわね。自分のおこづかいなら、\nだれにも文句は言われないわ。", PCOLL, label="ポケモンカードの山")
S("z", "think", "なんだか、\n引っかかる言い方なのだ。", PCOLL, label="引っかかる言い方？")
S("m", "normal", "アメリカで、人のお金で、\nカードを1枚買った男がいたのよ。", BILL, label="アメリカの100ドル札")
S("m", "normal", "使ったのは、国が、困っている会社に\n貸したお金。\nコロナの時期の、支援金よ。", SBA, label="アメリカ中小企業庁（SBA）の紋章")
S("z", "surprise", "国のお金で、\nカードを買ったのだ！？", SBA, label="国のお金でカード？")
S("m", "normal", "しかもその男は、刑が重すぎるって、\n上の裁判所まで争ったの。\nその判決文に、ポケモンカードが出てくるわ。", D_FN3, label="判決文の脚注「ポケモンカードとは」")
T("本日の採掘", "リザードンを買った男の刑は、なぜ目安より重かったのか？", font="mincho")

# ---- 第一層 ----
T("第一層", "誰でも借りられた支援金", "第一層　コロナと支援金", font="deco",
  x={"head": "コロナの支援金は\n自己申告だけで\n借りられた",
     "img": [SBA], "bubble": "書いた分だけ？", "who": "z",
     "post": "2020年、アメリカの中小企業庁はコロナで困った会社に、災害のときの貸付を広げました。急いで配るため、創業日や売上は申請者の自己申告で認められ、納税の書類も要りませんでした。のちに監察総監は、支援金全体のうち2000億ドルを超える額が不正だった可能性があると報告します。"})
S("m", "normal", "2020年の春、アメリカでも\nコロナが広がって、\nたくさんの店が閉まったわ。", CLOSED, label="閉まった店（2020年 アメリカ）")
S("m", "normal", "2020年3月27日、アメリカの議会は、\nコロナで困った人と会社を助ける\n大きな法律を作ったの。", CAP, label="アメリカの議会（連邦議会議事堂）")
S("m", "normal", "その中の1つが、小さな会社を助ける役所、\n中小企業庁の、災害のときの貸付よ。", SBA_LOGO, label="中小企業庁（SBA）")
S("z", "think", "貸付ってことは、\nあとで返すお金なのだ？", SBA_LOGO, label="あとで返すお金")
S("m", "normal", "そうよ。でも、最大1万ドルの前払いは、\n貸付が断られても、\n返さなくてもいいお金だったわ。", MONEY, label="前払いは最大1万ドル")
S("m", "normal", "この貸付の総額は、4000億ドルを超えたわ。\n給料のための、もう1つの支援金と合わせると、\n約1兆2千億ドルよ。", MONEY, label="2つの支援金で約1兆2千億ドル",
  kana="コノ'/カシツケノ'/ソ'オガクワ、ヨンセンオ'クドルオ/コエタ'ワ、キュ'ウリョオノ/タメ'ノ、モ'オ/ヒト'ツノ/シエン'キント/アワセ'ルト、ヤ'ク/イッチョオニセンオ'クドルヨ")
S("z", "surprise", "1兆なんて、\n想像もつかないのだ。", CAP, label="1兆2千億ドル")
S("m", "normal", "とにかく急いで配るために、\n審査は、申請した人の\n自己申告に頼ったの。", VIRUS, label="新型コロナウイルス（アメリカ疾病予防管理センターの図）")
S("m", "normal", "会社の売上や、働く人の数は、\n書いた人の言うとおりに、\n受け付けられたのよ。", CLOSED2, label="売上も人数も、書いたとおり")
S("m", "normal", "税金の申告書を出すことも、\n求められなかったの。", BILL, label="税金の申告書もいらなかった")
S("z", "shock", "それは、うそを書いても\nわからないのだ！", CLOSED2, label="うそを書いても？")
S("m", "normal", "中小企業庁を見張る役所も、\n不正を防ぐ柵を、低くしてしまった、\nと書いているわ。", SBA_OIG, label="中小企業庁の監察総監室",
  say="中小企業庁を見張る役所も、不正を防ぐさくを、低くしてしまった、と書いているわ。")

# ---- 第二層 ----
T("第二層", "ダブリンの男の申請", "第二層　10人の会社とリザードン", font="dot",
  x={"head": "従業員10人の会社と\nうその申請をして\nリザードンのカードを買った",
     "img": [CHARI_CARD], "bubble": "1枚で5万ドル超", "who": "z",
     "post": "ジョージア州ダブリンの31歳の男は、従業員10人・売上23万5000ドルの娯楽サービスの会社がある、とうその申請をして、コロナの支援金8万5000ドルを受け取りました。そのうち5万7789ドルで買ったのは、ポケモンカード1枚。司法省は、そのカードをリザードンと発表しています。"})
S("m", "normal", "舞台は、アメリカの南東の、\nジョージア州よ。", GA_LOC, label="ジョージア州")
S("m", "normal", "その真ん中あたりの、ダブリンという町に、\n31歳の男が住んでいたの。\nアイルランドの首都と同じ名前の町よ。", GA_MAP, label="ローレンス郡（赤）とダブリン", mark=[0.56, 0.43, 0.07])
S("m", "normal", "ローレンス郡の役所がある、\n小さな町ね。", DUB_CH, label="ダブリンの市役所")
S("m", "normal", "2020年の7月ごろ、男は、\n中小企業庁に、支援金を申し込んだの。", DUB_AIR, label="ダブリンの町（古い絵はがき）")
S("m", "normal", "申込書には、こう書いたわ。\n娯楽サービスの会社をしていて、\n働く人は10人。", J_CHARI, label="司法省の発表「従業員10人」")
S("m", "normal", "コロナの前の1年の売上は、\n23万5千ドル。", J_CHARI, label="売上23万5000ドル")
S("m", "normal", "ちなみに、返さなくていい前払いは、\n働く人1人につき1000ドルで、\n上限は10人分だったの。", MONEY, label="前払いは1人1000ドル、10人まで")
S("z", "surprise", "10人って、\nちょうど上限の人数なのだ。", MONEY, label="ちょうど10人")
S("m", "normal", "そうなの。なぜ10人と書いたのかは、\n発表には書かれていないけれどね。", J_CHARI, label="理由は書かれていない")
S("z", "think", "それが本当なら、\nけっこう大きな会社なのだ。", DUB_ST, label="ダブリンの通り（古い絵はがき）")
S("m", "normal", "でも、司法省は、その申込書は\nうそだったと発表しているわ。", J_LEAD, label="司法省の発表の書き出し")
S("m", "normal", "2020年8月、男の口座に、\n8万5千ドルが振り込まれたの。\n当時のレートで、約900万円よ。", BILL, label="8万5000ドル（約900万円）")
S("m", "normal", "そのうち、5万7789ドルで、\n男は、ポケモンカードを1枚買ったわ。", CHARI_CARD, label="5万7789ドルでカード1枚", ans=True,
  big="カード1枚 5万7789ドル", bf="reggae")
S("z", "shock", "1枚で、\n600万円以上なのだ！？", CHARI_CARD, label="1枚で600万円以上")
S("m", "normal", "司法省は、そのカードの名前も\n書いているの。リザードンよ。", J_CHARI, label="司法省の発表「Charizard」")
S("m", "normal", "ただ、どの年の、どんな状態の\nリザードンかは、発表されていないわ。", CHARI, label="どのリザードンかは非公表")
S("z", "happy", "リザードンのカードは、\nボクが子どものころから、\nいちばんのあこがれだったのだ。", CHARI_CARD, label="初代の基本セットのリザードン")
S("m", "normal", "初代の基本セットのリザードンは、\n昔から、高値で取り引きされてきた\nカードの代表ね。", CHARI_CARD, label="高値のカードの代表")
S("m", "normal", "ちょうどこのころ、\nポケモンカードの値段が、\n跳ね上がっていたの。", BASE_LOGO, label="初代の基本セット")
S("m", "normal", "2020年10月には、\n初版のリザードンのいちばん良い状態の1枚が、\n約18万ドルで落札されたわ。", FIRSTED, label="初版の印（1st EDITION）",
  kana="ニセンニジュ'ウネン/ジュウガツ'ニワ、ショハンノ'/リザ'アドンノ/イチ'バン/ヨ'イ/ジョオタイノ'/イチ'マイガ、ヤ'ク/ジュウハチマ'ンドルデ/ラクサツサレタ'ワ")
S("m", "normal", "初版というのは、最初に印刷された分だけに\n付いている、この印のことよ。", FIRSTED, label="初版の印")
S("m", "normal", "2021年3月には、カードの状態を\n鑑定する大手の会社が、\n受け付けを止めたほどよ。", PTCG, label="カードブーム")
S("z", "think", "その鑑定の会社には、\nカードが届きすぎたのだ？", PTCG, label="届きすぎた？")
S("m", "normal", "ええ。3日で、それまでの3か月分より\n多いカードが届いた、と書いているわ。\nスポーツのカードも合わせての数ね。", PCOLL, label="3日で3か月分")

# ---- 第三層 ----
T("第三層", "目安は8〜14か月", "第三層　禁錮3年の判決", font="reggae",
  x={"head": "支援金でリザードンを買った男\n刑の目安は8〜14か月\n判決は禁錮36か月",
     "img": [GAVEL], "bubble": "目安の2倍超なのだ", "who": "z",
     "post": "コロナの支援金8万5000ドルをだまし取り、5万7789ドルでポケモンカードを買った男。連邦の刑の目安は8〜14か月でしたが、判事は「国の善意からお金を盗んだ」として禁錮36か月を言い渡しました。罰金1万ドル、全額の賠償、カードは没収。連邦の刑務所に仮釈放はありません。"})
S("m", "normal", "男は、アメリカの国の検事に、\n通信詐欺の罪で訴えられたの。", J_TITLE, label="司法省の発表")
S("z", "think", "通信詐欺って、\n電話でだます罪なのだ？", J_TITLE, label="通信詐欺とは？")
S("m", "normal", "電話だけじゃないの。\nネットや電信を使った詐欺の罪よ。\n申し込みが、ネットだったからね。", J_TITLE, label="ネットを使った詐欺も含む")
S("m", "normal", "2021年10月、男は罪を認めたわ。", CT_DUB, label="ダブリンの連邦の建物と裁判所")
S("m", "normal", "調べたのは、FBIと、\n中小企業庁を見張る役所よ。", SBA_OIG, label="FBIと監察総監室が捜査")
S("m", "normal", "罪を認めたので、\n陪審が有罪か無罪かを決める裁判は、\n開かれなかったの。残るのは、刑の重さだけ。", CT_DUB, label="残るのは刑の重さ")
S("m", "normal", "アメリカの国の裁判には、\n刑の重さの目安を決める、\n表があるの。", D_LEVEL, label="判決文　目安の計算")
S("m", "normal", "罪の重さは11、\n前の罪の記録は、いちばん軽い区分。\nそこから出る目安は、8か月から14か月。", D_LEVEL, label="罪の重さ11　前科の区分I")
S("z", "normal", "1年くらいの刑\nってことなのだ。", D_RANGE, label="目安は8〜14か月")
S("m", "normal", "でも、2022年3月の判決は、\n禁錮36か月。3年よ。", J_36, label="禁錮36か月", ans=True,
  big="禁錮 36か月", bf="fude")
S("z", "shock", "目安のいちばん上の、\n2倍よりも重いのだ！", J_36, label="目安の上限14か月の2倍超")
S("m", "normal", "目安より重くするのは、許されているの。\nただし、判事は、その理由を、\n法廷ではっきり言わないといけないわ。", D_RANGE, label="目安を超えるなら理由を言う")
S("m", "normal", "罰金は1万ドル。\n借りた8万5千ドルは、全額返すこと。\nカードは、国に没収よ。", J_36, label="罰金1万ドル　賠償8万5000ドル")
S("m", "normal", "それに、アメリカの国の刑務所には、\n途中で出られる仮釈放がないの。", CELL, label="刑務所の独房（写真はアルカトラズ）")
S("m", "normal", "判事は、重くした理由を、\nこう言ったわ。", D_BENEV, label="判決文に残った判事の言葉")
S("m", "normal", "この男は、教育も能力もあるのに、\nそれを使って、国の善意から\nお金を盗んだ。", D_BENEV, label="「国の善意から盗んだ」",
  big="国の善意から 盗んだ", bf="mincho")
S("m", "normal", "支援金が必要だった人たちと、\nそのお金を払った人たちを、\nまるで気にかけていない、ともね。", D_BENEV, label="必要な人と払った人")
S("m", "normal", "年も若く、教育も、育ちもあるからこそ、\nかえって責任は重い、とも言ったわ。", D_CULP, label="「年齢、教育、育ち」")
S("m", "normal", "そして、同じことをするとどうなるか、\n世の中に見せるための刑だと、\n言ったの。", D_WORLD, label="「世の中に見せるため」")
S("m", "normal", "検事も、こう言ったわ。\nこういう詐欺師は、\n炎に寄ってくる蛾のようだ。", J_MOTH, label="連邦検事「炎に寄る蛾」")
S("z", "think", "蛾は、明るい所に\n集まってくるのだ。", MOTH, label="「炎と蛾」（1915年の映画）")
S("m", "normal", "FBIの人も、支援金は、\nささいな収集品に使うための\nお金ではない、と言ったわ。", J_TRIV, label="FBI「ささいな収集品」")
S("z", "sad", "リザードンは、\nささいじゃないのだ。", CHARI, label="ささいな収集品？")
S("m", "normal", "気持ちはわかるけど、\nそこは今日の争点じゃないわ。", CHARI, label="争点はそこではない")

# ---- 最深層 ----
T("最深層", "判事に嫌われた？", "最深層　控訴審の判決", font="train",
  x={"head": "「判事に嫌われたから重い」\nと訴えた男に\n控訴裁判所が書いたこと",
     "img": [D_NOTS], "bubble": "嫌われても当然なのだ", "who": "z",
     "post": "支援金でポケモンカードを買い禁錮36か月になった男は、「判事は自分を嫌って刑を重くした」と控訴しました。2023年1月、連邦の控訴裁判所は「ポケモンカードを買うために支援金をだまし取った人を、判事が好きでなくても驚かない」と書き、刑をそのままにしました。"})
S("m", "normal", "男は、刑が重すぎると、\nさらに上の裁判所に訴えたの。", TUTTLE, label="第11巡回区控訴裁判所（アトランタ）")
S("m", "normal", "ジョージア州の事件の控訴は、\nアトランタにある、\n第11巡回区の控訴裁判所が受け持つわ。", TUTTLE, label="ジョージア、フロリダ、アラバマの控訴を受け持つ")
S("m", "normal", "この控訴は、法廷で話し合う日を開かずに、\n書面だけで決められたの。", D_NONARG, label="口頭の弁論なし（Non-Argument）")
S("m", "normal", "控訴裁判所は、まず、地裁の判事が、\n目安を超えた理由を、きちんと説明したかを\n確かめたの。", D_RANGE, label="理由の説明は十分か")
S("m", "normal", "答えは、説明は十分。\nそれに男は、刑を言い渡された日には、\nその説明に異議を唱えていなかったわ。", D_RANGE, label="その場では異議なし")
S("z", "think", "その場で言わずに、\nあとから言ったのだ。", D_RANGE, label="あとから言った")
S("m", "normal", "男の言い分は、2つ。\n1つめは、支援金の制度は\nもう終わっている、ということ。", D_ENDED, label="言い分1「支援はもう終わった」")
S("z", "think", "もう同じ詐欺はできないから、\n見せしめはいらない\nってことなのだ？", D_ENDED, label="見せしめはいらない？")
S("m", "normal", "そうよ。でも裁判所は、\nこれから先にも、何十億ドルもの\n国の制度はできる、と答えたの。", D_BEARS, label="判決文「はちみつに寄るクマ」",
  kana="ソオヨ'、デ'モ/サイバンショ'ワ、コレカラ'/サキニモ'、ナンジュウオ'クドルモノ/クニノ'/セ'エドワ/デキ'ルト/コタ'エタノ")
S("m", "normal", "お金の犯罪は、かっとなってする罪と違って、\nもうけと損を、計算してするもの。", D_CALC, label="判決文「計算してする罪」")
S("m", "normal", "刑が軽いと、捕まっても、\nだまし取ったお金の一部を返すだけで、\n自由はほとんど失わない、と思われてしまう。", D_CALC, label="軽い刑の困ったところ")
S("z", "think", "だから、見せしめが、\n効く罪なのだ。", D_CALC, label="見せしめが効く罪")
S("m", "normal", "そう。しかも、見せしめは、\n同じ支援金の詐欺だけじゃなく、\nほかの知能犯にも効く、と書いたわ。", D_BEARS, label="ほかの知能犯にも効く")
S("m", "normal", "そして、こう書いたわ。\nはちみつに寄ってくるクマのように、\n知能犯は、大きな国の制度に寄ってくる。", BEAR, label="はちみつに寄るクマ",
  big="はちみつに 寄るクマ", bf="mincho")
S("z", "surprise", "検事は蛾で、\n裁判所はクマなのだ。", BEAR, label="蛾とクマ")
S("m", "normal", "この一文は、同じ控訴裁判所が、\n2022年に、国の医療の制度をねらった\n詐欺の裁判で書いた言葉の、引用なの。", D_BEARS, label="2022年の医療の詐欺の判決から引用")
S("m", "normal", "2つめの言い分は、\n判事が自分を嫌っていたということ。", D_LIKE, label="言い分2「判事に嫌われた」")
S("m", "normal", "男の考えでは、嫌われた理由は、\n支援金で、ポケモンカードを\n1枚買ったから。", D_LIKE, label="5万7789ドルでカード1枚")
S("m", "normal", "この判決文には、脚注で、\nポケモンカードとは何かの説明まで\n書いてあるの。", D_FN3, label="脚注3「ポケモンカードとは」")
S("m", "normal", "ポケモンカードは、トレーディングカードゲームで\n使う、集めるためのカードである。", D_FN3, label="「集めるためのカード」")
S("z", "happy", "裁判官が、ポケモンカードを\n説明しているのだ。", PBATTLE, label="ポケモンカードの対戦")
S("m", "normal", "それで、裁判所の答えはこうよ。", D_NOTS, label="控訴裁判所の答え")
S("m", "normal", "判事が嫌っていたという証拠は、\n記録のどこにもない。", D_NOTS, label="嫌った証拠はない")
S("m", "normal", "でも、5万7789ドルのポケモンカードを\n買うために、国の制度からお金を\nだまし取った人を、好きでなくても驚かない。", D_NOTS, label="「好きでなくても驚かない」", ans=True,
  big="好きでなくても 驚かない", bf="fude")
S("z", "shock", "裁判所が、\nそれを書くのだ！？", GAVEL, label="裁判所の本音？")
S("m", "normal", "大事なのは、その次よ。\nお金を何に使ったかは、\n罪の中身の1つとして、見てよいの。", D_NOTS, label="使い道も罪の中身")
S("m", "normal", "判事の好き嫌いとは、\n関係なくね。", D_NOTS, label="好き嫌いとは関係なく")
S("m", "normal", "それに、この罪の刑の上限は、\n240か月、20年。\n36か月は、それよりずっと軽いわ。", D_LEVEL, label="法定刑の上限は240か月")
S("m", "normal", "2023年1月18日、判決は、\nたった1語。\n前の判決はそのまま、という意味よ。", D_AFF, label="AFFIRMED（原判決を維持）")
S("m", "normal", "この判決は、ほかの裁判でも\n先例として使える判決として、\n公表されたわ。", D_CAP, label="第11巡回区控訴裁判所の判決（公表）")
S("z", "think", "ほかの支援金の事件とくらべると、\nどうなのだ？", LAMBO, label="ほかの支援金の事件は？")
S("m", "normal", "フロリダでは、別の支援金を\n390万ドルもだまし取って、\nランボルギーニを買った男がいたわ。", LAMBO, label="ランボルギーニ・ウラカン（写真は展示車）")
S("m", "normal", "その男の刑は、6年あまり。\n金額は45倍以上でも、\n刑は2倍ほどなのよ。", CELL, label="390万ドルで6年あまり")
S("z", "think", "金額のわりに、\nこっちの3年は重いのだ。", LAMBO, label="金額のわりに重い")
S("m", "normal", "刑は、金額だけでは\n決まらないということね。", GAVEL, label="刑は金額だけで決まらない")
S("m", "normal", "中小企業庁を見張る役所は、\n2つの支援金のうち、2000億ドルを超える額が、\n不正だったかもしれない、と報告したの。", SBA_OIG, label="監察総監室「2000億ドル超」",
  kana="チュウショオキギョ'オチョオオ/ミハル'/ヤクショ'ワ、フタツ'ノ/シエン'キンノ/ウチ'、ニセンオ'クドルオ/コエル'/ガクガ'、フセエダッタ'カモ/シレナイト'/ホオコクシタ'ノ")
S("m", "normal", "中小企業庁は、多すぎると反論して、\n自分たちでは、\n約360億ドルと見ているわ。", SBA_LOGO, label="中小企業庁の見方は約360億ドル",
  kana="チュウショオキギョ'オチョオワ、オオスギ'ルト/ハンロンシテ'、ジブン'タチデワ、ヤ'ク/サンビャクロクジュウオ'クドルト/ミ'テイルワ")

# ---- まとめ ----
S("m", "think", "今日の答え。刑が重かったのは、\n判事に嫌われたからではないの。", CHARI_CARD, label="今日の答え", sec="まとめ")
S("m", "normal", "困った会社のためのお金を、\nうそで借りて、\nカードに使ったこと。\nその使い道が、罪の重さとして見られたの。", J_CHARI, label="使い道が、罪の重さに")
S("z", "think", "リザードンは、\n悪くないのだ。", CHARI, label="リザードンは悪くない")
S("m", "normal", "そうね。そのリザードンは、\n国に没収されたわ。", CHARI_CARD, label="カードは国に没収")
S("z", "think", "そのカードは、\nそのあと、どうなったのだ？", CHARI_CARD, label="カードのその後は？")
S("m", "normal", "そこまでは、発表されていないの。\n司法省の発表には、没収を、資産を取り戻す係が\n受け持ったとだけ、書いてあるわ。", J_CHARI, label="カードの没収に同意（司法省の発表）")
S("z", "happy", "ボクのカードは、\nおこづかいで、買うのだ。", PBATTLE, label="カードはおこづかいで")
S("m", "normal", "最後に1つ。あなたが判事なら、\nお金を何に使ったかで、\n刑を重くする？", GAVEL, label="あなたが判事なら？")
S("z", "think", "うーん、\nボクは迷うのだ。\nコメントで教えてほしいのだ。", GAVEL, label="コメントで教えて")
S("z", "normal", "今日の採掘はここまでなのだ。\nチャンネル登録も、よろしくなのだ。", DUB_CARD, label="ジョージア州ダブリン（古い絵はがき）")
L.append({"type": "ed"})

script = {
    "no": 24,
    "title": "コロナの支援金でリザードンのカードを買った男は、「判事に嫌われた」と控訴した。",
    "neta": "コロナの支援金でリザードンのカードを買った男が禁錮3年になり、控訴でも負けた",
    "thumb": {"layout": "v2", "pre": "コロナの支援金で", "big": ["リザードン", "禁錮3年"], "hl": 1, "hl_color": "red",
              "fonts": ["potta", "mincho"], "pre_font": "maru", "pre_size": 62, "back": MONEY,
              "photo": GAVEL, "photo_label": "連邦の裁判所", "chara": None,
              "sticker": {"img": "art:6", "h": 260, "x": 1030, "y": 330}, "big_w": 620},
    "lines": L,
}
BIGPHOTO = {J_36: CELL, D_BENEV: CT_DUB, D_NOTS: GAVEL, CHARI_CARD: PCOLL, D_LEVEL: GAVEL}
for l in L:   # 大きい一言は文字の画像（判決文・発表）に重ねると読めないので、写真の行にする（第008回・第012回の教訓）
    if l.get("big") and l.get("img") in BIGPHOTO: l["img"] = BIGPHOTO[l["img"]]
here = os.path.dirname(os.path.abspath(__file__))
json.dump(script, open(os.path.join(here, "script.json"), "w"), ensure_ascii=False, indent=1)
n = sum(len(l.get("t", "").replace("\n", "")) for l in L)
print("行数", len(L), "字幕の字数", n)
