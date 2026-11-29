import json, os
# 第019回 台本（ポケモンGOの1周年祭は、20ドルで2万人を集めて、遊べなかった。）
# 2026-11-30 定期作業で作成。ネタ帳「シカゴの1周年イベントは30分で完売したのにつながらなかった」。
# 裏取り（2つ以上の情報源で照合したものだけを使う）：
#   開催の発表と中身：Pokémon GO 公式（anniversary2017）、Mic、Serebii
#   20ドル：Mic、Serebii、Chicago Sun-Times、AP（WTOP）
#   売り切れ：Game Informer（30分以内）、Mic（約30分）、Business Insider（10分以内）、AP（数分） → 「30分もたたずに」
#   転売で400ドル：AP（WTOP）、CBS、Sun-Times
#   約2万人：CBS、TechCrunch、CNN.co.jp
#   ハンケCEOへのブーイング：AP、Engadget、CBS、Sun-Times。「Fix the game!」：Fortune、Business Insider
#   ハンケCEOが3つの携帯会社の名前を出した：AP、Sun-Times
#   補償（20ドルの返金、100ドル分のポケコイン、ルギア）：公式、TechCrunch、Engadget、Fortune、CBS、CNN.co.jp
#   公園から2マイルに広げる：公式、Sun-Times、Serebii
#   チャレンジの結果（ミスティックの勝ちでフリーザー、ルギアのレイド）：公式、TechCrunch
#   原因の説明（7月25日のブログ）：Niantic のブログ、9to5Google、GameSpot
#   集団訴訟（2017年7月27日、クックカウンティ巡回裁判所、カリフォルニアから来たジョナサン・ノートン）：Law360、Top Class Actions
#   和解（157万5000ドル、2018年3月に予備承認、旅費の補償、残りは寄付）：原告側弁護士の通知、TechCrunch、Anime News Network、Top Class Actions
#   ヨーロッパの延期：公式、Engadget。横浜（200万人）：Business Insider Japan、GetNavi
#   2018年のリンカーンパーク：公式、Macworld、Game Informer。2026年のグラントパーク：公式、Pokémon GO Hub
# 1つの出典でしか確かめられなかったこと（朝6時からの行列、何時にブーイング、「3000ドル払った」の叫び、
#   107ドルの領収書の線、弁護士費用、2026年の来場者数、配られたルギアの不具合）は使っていない。
L = []
def S(w, face, t, img=None, **kw):
    d = {"w": w, "face": face, "t": t}
    if img: d["img"] = img
    d.update(kw); L.append(d)
def T(sub, t, sec=None, **kw):
    L.append({"type": "title", "sub": sub, "t": t, **({"sec": sec} if sec else {}), **kw})

# 画像（コモンズのファイル名は 2026-11-30 に内蔵ブラウザで実在と中身を確かめた）
P = "commons:Pokemon Go Fest - 07-22-2017 - Photo "
WB = P + "01 (36250721805).jpg"        # 入場のリストバンド
PANO = P + "04 (36116084351).jpg"      # 会場（バッキンガム噴水と高層ビル）
C08 = P + "08 (36116080471).jpg"       # 会場の人混み
C09 = P + "09 (36250712555).jpg"
C10 = P + "10 (36116078921).jpg"
STAGE = P + "11 (36250710285).jpg"     # ステージ
KID = P + "13 (36116075551).jpg"       # スマホを見る参加者
TENT = P + "24 (36209049446).jpg"      # チームのテント（インスティンクト）
FIELD = P + "25 (35445239943).jpg"     # 芝生の広場
BOARD = P + "30 (36250728155).jpg"     # 会場のチャレンジの掲示
TRAIN = P + "32 (36250725195).jpg"     # 会場へ向かう電車（メトラ）
FOUNT = P + "34 (35445202953).jpg"     # バッキンガム噴水
CROWD = "commons:Pokemon go fest.jpg"
HANKE = "commons:John Hanke by Gage Skidmore.jpg"
DALEY = "commons:Daley Center Chicago.jpg"
COW = "commons:Verizon Cell on Wheels (COW).jpg"
COW2 = "commons:120 cell on wheels crank up tower.jpg"
YOKO = "commons:Pokémon Go players gathering at Mr.Mime spawn point in Pokémon GO PARK (Yokohama, 2017).jpg"
YOKO_GYM = "commons:Real Gym in Pokémon GO PARK (Yokohama, 2017).jpg"
YOKO_AKA = "commons:Pokémon Go players in Aka Renga Park in Pokémon GO PARK 1 (Yokohama, 2017).jpg"
LONDON = "commons:Pokémon GO - London Massive Lure Party - July 23, 2016 01.jpg"
PHONE = "commons:App-augmented-reality-game-gps-163042.jpg"
LINCOLN = "commons:Lincoln Park South Pond.JPG"
SKY = "commons:Chicago Loop Skyline from Grant Park, Chicago, Illinois (9181734934).jpg"
NIGHT = "commons:Chicago Grant Park night pano.jpg@crop=0.25,0,0.75,1"
GO = "wiki:en:Pokémon Go"
EBAY = "wiki:en:EBay^" + WB
LUGIA = "art:249"
BIRDS = "row:art:144|フリーザー（ミスティック）;art:146|ファイヤー（ヴァーラー）;art:145|サンダー（インスティンクト）"
GIFT = "row:" + WB + "|20ドルの返金;" + PHONE + "|100ドル分のポケコイン;art:249|ルギア"
CHAIN = "row:" + KID + "|2万人のスマホ>" + COW + "|携帯の電波塔>" + GO + "|ニアンティックのサーバー"
GGB = "commons:Golden Gate Bridge Yang Ming Line.jpg"
OHARE = "commons:Concourse B, Chicago O'Hare airport.jpg"
HOTEL = "commons:Bed in hotel room 2.jpg"
TRIP = "row:" + GGB + "|カリフォルニア州>" + OHARE + "|シカゴ（オヘア空港）"
COST = "row:" + OHARE + "|飛行機;" + HOTEL + "|ホテル"
CARRIERS = "row:wiki:en:AT&T^" + COW + "|AT&T;wiki:en:Sprint Corporation^" + COW + "|スプリント;wiki:en:Verizon^" + COW + "|ベライゾン"
EURO = "row:wiki:en:Copenhagen|コペンハーゲン;wiki:en:Prague|プラハ;wiki:en:Stockholm|ストックホルム;wiki:en:Amsterdam|アムステルダム"
CHICAGO_YOKO = "row:" + CROWD + "|シカゴ（7月）;" + YOKO + "|横浜（8月）"

# ---- コールドオープン ----
S("m", "normal", "2017年7月。アメリカのシカゴの公園で、\n集まった人たちが、こう叫んだの。", CROWD,
  sec="ポケモン雑学採掘場", label="シカゴ（2017年7月22日）")
S("m", "normal", "「ゲームを直せ！」", STAGE, label="実際に叫ばれた言葉",
  big="ゲームを直せ！", bf="reggae", ans=True)
S("z", "surprise", "ポケモンGOの、\nお祭りの会場で、なのだ！？", PANO, label="ポケモンGOの1周年の祭り")
S("m", "normal", "そう。しかも、その祭りのあと、\n運営は、裁判で大金を払うことになったの。", DALEY, label="そして裁判へ")
L.append({"type": "op", "w": "m", "t": "ポケモンの深い雑学を掘り出す、\nポケモン雑学採掘場。",
          "say": "ポケモンの深い雑学を掘り出す、ポケモン雑学さいくつじょう。"})

# ---- 導入 ----
S("z", "think", "今日の坑道は、\nスマホの電波が1本も立たないのだ。", PHONE, sec="導入　電波のない祭り", label="電波が立たない")
S("m", "normal", "地下だもの。ここで、\nポケモンGOは遊べないわね。", PHONE, label="ポケモンGO")
S("z", "sad", "ポケストップも回せないのだ。\nつまらないのだ。", PHONE, label="ポケストップが回せない")
S("m", "normal", "電波がなくて遊べなかった話なら、\nもっと大きな事件があるのよ。", CROWD, label="電波のない祭り")
S("z", "surprise", "坑道より、\nひどい場所があったのだ？", CROWD, label="2017年7月22日")
S("m", "normal", "ポケモンGOの、初めての\n公式のお祭りよ。2017年のシカゴ。", PANO, label="ポケモンGOフェスト（シカゴ）")
S("m", "normal", "お金を払って集まった人たちが、\nほとんど遊べなかったの。", C08, label="遊べなかった祭り")
S("z", "think", "お祭りで遊べないなんて、\nどうしてそんなことになるのだ？", C09, label="なぜ遊べなかった？")
S("m", "normal", "今日は、その1日と、そのあとの\n裁判まで、順に掘っていくわ。", DALEY, label="祭りから裁判まで")
T("本日の採掘", "ポケモンGOの1周年の祭りで、何が起きた？", font="reggae")

# ---- 第一層 ----
T("第一層", "1周年の祭り", "第一層　30分で売り切れたチケット", font="maru",
  x={"head": "ポケモンGOの\n最初の公式の祭りは\n30分もたたずに売り切れ",
     "img": [WB], "bubble": "チケットが争奪戦なのだ", "who": "z",
     "post": "2017年7月22日、シカゴの公園で、ポケモンGOの初めての公式の祭りが開かれました。チケットは20ドル。発売から30分もたたずに売り切れ、転売で400ドル払った人もいたと報じられました。約2万人が集まる予定でした。あなたなら、いくらまで出しますか？"})
S("m", "normal", "ポケモンGOが出たのは、2016年の7月。\n世界中で、大流行したわね。", LONDON, label="ロンドンの公園（2016年7月）")
S("z", "happy", "あの夏は、公園に\nスマホを持った人があふれていたのだ。", LONDON, label="2016年の夏")
S("m", "normal", "作ったのは、ニアンティックという\nアメリカの会社よ。", GO, label="ポケモンGO（ニアンティック）")
S("m", "normal", "もとはグーグルの中の1チームで、\n2015年に独立した会社なの。", GO, label="ニアンティック")
S("m", "normal", "その前に作ったのが、イングレスという\n陣取りのゲーム。", GO, label="イングレス（2013年）",
  say="その前に作ったのが、イングレスという、陣取りのゲーム。")
S("m", "normal", "ポケストップの場所の多くは、\nイングレスのデータから来ているのよ。", PHONE, label="ポケストップの場所のもと")
S("m", "normal", "社長は、ジョン・ハンケ。\nグーグルアースを作った1人よ。", HANKE, label="ジョン・ハンケ（ニアンティックの社長）")
S("m", "normal", "配信から1年。2017年6月に、\n1周年の祭りが発表されたわ。", PANO, label="1周年の祭り（2017年6月に発表）")
S("m", "normal", "場所は、シカゴのグラントパーク。\n湖のそばの、大きな公園よ。", SKY, label="グラントパーク（シカゴ）")
S("z", "think", "シカゴは、\nアメリカのどのあたりなのだ？", NIGHT, label="シカゴ（アメリカ）")
S("m", "normal", "アメリカの真ん中あたりの、北のほう。\nミシガン湖に面した、大きな町よ。", NIGHT, label="ミシガン湖のほとりの町")
S("m", "normal", "日にちは、2017年7月22日の土曜日。\nチケットは、20ドルだった。", WB, label="入場のリストバンド",
  kana="ヒニチワ、ニセンジュウナ'ナネン/シチガツ/ニジュウニ'ニチノ/ドヨオビ。チ'ケットワ、ニジュウ'ドルダッタ")
S("z", "happy", "20ドルなら、\n2000円ちょっとなのだ。", WB, label="20ドル（当時で2000円ほど）")
S("m", "normal", "そのチケットが、発売から30分もたたずに\n売り切れたの。", WB, label="30分もたたずに売り切れ", ans=True)
S("z", "surprise", "30分で、\n全部なくなったのだ！？", WB, label="売り切れ")
S("m", "normal", "すぐに転売も始まって、\nネットのオークションに並んだわ。", EBAY, label="ネットのオークション")
S("m", "normal", "400ドルで買った人もいた、\nと報じられているわ。", EBAY, label="転売で400ドル",
  kana="ヨンヒャク'ドルデ/カ'ッタ/ヒ'トモ/イタ'、ト/ホ'オジラレテ/イ'ルワ")
S("z", "surprise", "20ドルのチケットが、\n20倍なのだ！", EBAY, label="20ドル → 400ドル")
S("m", "normal", "集まる予定だったのは、\nおよそ2万人よ。", FIELD, label="およそ2万人")
S("m", "normal", "約束されていたのは、会場だけに出る\nポケモンや、特別なタマゴ。", "row:art:214|ヘラクロス;art:201|アンノーン", label="会場で出たポケモン")
S("m", "normal", "そして、世界中のプレイヤーと力を合わせる\nチャレンジよ。", BOARD, label="会場のチャレンジの掲示")
S("m", "normal", "会場で捕まえた数が多いほど、\nごほうびが増える仕組みだった。", BOARD, label="捕まえた数で、ごほうびが増える")
S("m", "normal", "いちばん上のごほうびは、\nまだ誰も手に入れていない伝説のポケモン。", "sil:art:144", label="まだ出ていない伝説のポケモン")
S("z", "happy", "ボクたちのころの、\n伝説の鳥なのだ！", BIRDS, label="伝説の鳥の3匹")
S("m", "normal", "当時のポケモンGOには、\n伝説のポケモンが1匹も出ていなかったの。", "sil:art:249", label="伝説のポケモンは、まだいなかった")
S("z", "happy", "それは、行きたくなるのだ。", CROWD, label="2万人の期待")

# ---- 第二層 ----
T("第二層", "つながらない公園", "第二層　ゲームを直せ！", font="reggae",
  x={"head": "ポケモンGOの祭りで\n社長が登壇すると\n「ゲームを直せ！」の大合唱",
     "img": [STAGE], "bubble": "ブーイングなのだ", "who": "z",
     "post": "2017年のポケモンGOの祭り。会場の公園ではスマホがつながらず、ゲームが落ち、ほとんど遊べませんでした。ステージにニアンティックの社長が上がると、客席からは大きなブーイングと「Fix the game!（ゲームを直せ）」の声。あなたがその場にいたら、どうしますか？"})
S("m", "normal", "当日の朝、グラントパークには、\n長い列ができたわ。", C10, label="2017年7月22日の朝")
S("m", "normal", "参加者は、手首のリストバンドで\n会場に入るの。", WB, label="入場のリストバンド")
S("m", "normal", "電車に乗って、\n遠くから来た人もたくさんいたわ。", TRAIN, label="会場へ向かう電車")
S("m", "normal", "会場には、大きなステージと、\n3つのチームのテントが並んでいた。", TENT, label="チームのテント（インスティンクト）")
S("z", "happy", "黄色いテントは、\nサンダーのチームなのだ。", TENT, label="チームインスティンクト")
S("m", "normal", "ポケモンGOでは、プレイヤーは青、赤、黄の\n3つのチームに分かれて競うのよ。", BIRDS, label="青、赤、黄の3つのチーム")
S("m", "normal", "ところが、始まってすぐに、\nスマホがつながらなくなったの。", KID, label="つながらないスマホ", ans=True)
S("z", "surprise", "いきなり、\n今の坑道と同じなのだ！", KID, label="通信が止まった")
S("m", "normal", "2万人が、同じ公園で、\nいっせいにスマホを使ったからよ。", CROWD, label="2万人が同じ場所で")
S("m", "normal", "電話の電波が混みすぎて、\nデータが流れなくなったの。", COW2, label="携帯の電波塔")
S("m", "normal", "つながっても、ポケモンを捕まえる途中で\nゲームが落ちたわ。", C09, label="ゲームが落ちる")
S("z", "sad", "伝説のために来たのに、\nボール1個も投げられないのだ。", PHONE, label="遊べない")
S("m", "normal", "そこで、ステージに上がったのが、\n社長のジョン・ハンケ。", HANKE, label="ジョン・ハンケ（社長）")
S("m", "normal", "あいさつをしようとすると、\n客席から、大きなブーイングが起きたの。", STAGE, label="社長にブーイング", ans=True)
S("m", "normal", "そして、こんな声が上がったわ。\n「Fix the game!」", STAGE, label="Fix the game!（ゲームを直せ）",
  say="そして、こんな声が上がったわ。フィックス、ザ、ゲーム。", bf="reggae")
S("z", "surprise", "社長に向かって、\nゲームを直せ、なのだ！", STAGE, label="ゲームを直せ！")
S("m", "normal", "「遊べないぞ！」という声も\n上がったと報じられたわ。", C09, label="「遊べないぞ！」")
S("m", "normal", "社長は、携帯電話の会社と一緒に\n直している、と話したの。", HANKE, label="携帯電話の会社と直している")
S("m", "normal", "名前を挙げたのは、AT&T、スプリント、\nベライゾン。アメリカの大手よ。", CARRIERS, label="アメリカの携帯電話の大手3社",
  say="名前を挙げたのは、エーティーアンドティー、スプリント、ベライゾン。アメリカの大手よ。")
S("z", "think", "でも、直るまで、\nみんなは待つしかないのだ。", C08, label="待つしかない")

# ---- 第三層 ----
T("第三層", "おわびのルギア", "第三層　払った額の6倍のおわび", font="mincho",
  x={"head": "遊べなかった\nポケモンGOの祭りの\nおわびは「ルギア」",
     "img": [GIFT], "bubble": "6倍のおわびなのだ", "who": "z",
     "post": "遊べなかったポケモンGOの祭りで、ニアンティックは当日のうちにおわびを発表しました。チケット代20ドルの返金と、100ドル分のポケコイン。さらに来場者全員にルギア。払った額の6倍です。あなたなら、これで許せますか？"})
S("m", "normal", "その日のうちに、ニアンティックは、\nおわびを発表したわ。", STAGE, label="その日のうちに、おわび")
S("m", "normal", "まず、チケット代の20ドルを、\n全額返す。", WB, label="① 20ドルを返金")
S("m", "normal", "さらに、ゲームの中で使えるお金を、\n100ドル分くばる。", PHONE, label="② 100ドル分のポケコイン")
S("z", "surprise", "20ドル返して、100ドル分くれるのだ？\n6倍なのだ！", GIFT, label="20ドル＋100ドル分＝6倍", ans=True)
S("m", "normal", "そして、会場に来た人全員に、\nルギアをくばる、と決めたの。", LUGIA, label="③ 来場者全員にルギア")
S("z", "happy", "ルギアは、ハートゴールド・ソウルシルバーで、\nボクの相棒だったのだ。", LUGIA, label="ルギア",
  kana="ルギアワ、ハアトゴ'オルド、ソウルシ'ルバアデ、ボ'クノ/アイボオダッタノダ")
S("m", "normal", "まだポケモンGOで、誰も\n持っていなかった伝説のポケモンよ。", LUGIA, label="まだ誰も持っていない伝説")
S("m", "normal", "それから、会場だけの仕掛けを、\n公園のまわり2マイルまで広げたわ。", NIGHT, label="公園のまわり約3キロまで")
S("m", "normal", "2マイルは、約3キロ。\n人混みを、町に散らす作戦ね。", SKY, label="2マイル＝約3キロ")
S("z", "think", "会場の外なら、\n電波が空いているのだ。", NIGHT, label="人を町に散らす")
S("m", "normal", "しかも、その仕掛けは、\n月曜の朝まで延ばされたの。", NIGHT, label="月曜の朝まで延長")
S("m", "normal", "チャレンジのほうも、\n結果が出たわ。", BOARD, label="チャレンジの結果")
S("m", "normal", "いちばん多く捕まえたのは、\n青いチーム、ミスティック。", "art:144", label="チームミスティックの勝ち")
S("m", "normal", "ごほうびに、フリーザーと、\nルギアのレイドが始まったの。", "row:art:144|フリーザー;art:249|ルギア", label="伝説のレイドが始まった", ans=True)
S("m", "normal", "そのあと、ファイヤー、サンダーも、\n順にレイドに出てきたわ。", BIRDS, label="伝説の鳥が順に登場")
S("m", "normal", "さらに世界中で、ほしのすなとアメが\n2倍になる、ごほうびも配られたの。", LONDON, label="世界中で、ほしのすなとアメが2倍",
  kana="サ'ラニ/セカイジュウデ'、ホシノス'ナト/アメガ'/ニ'バイニ/ナ'ル、ゴ'ホオビモ/クバ'ラレタノ")
S("z", "happy", "会場に行けなかった人まで、\nおこぼれをもらったのだ。", LONDON, label="世界中にごほうび")
S("z", "think", "ほとんど遊べなかった会場の数で、\nチームの勝ち負けが決まったのだ？", BOARD, label="遊べなかった会場の数で")
S("m", "normal", "そこは、アメリカの記事でも、\n皮肉まじりに書かれたわ。", C09, label="皮肉まじりの記事")
S("z", "happy", "それでも、ルギアがもらえたなら、\nボクなら許すのだ。", LUGIA, label="ルギアで許す？")
S("m", "normal", "ところが、許さなかった人も\nいたの。", DALEY, label="許さなかった人")

# ---- 第四層 ----
T("第四層", "犯人は電波か、ゲームか", "第四層　原因はどこにあった？", font="reggae",
  x={"head": "ポケモンGOの祭りが\n遊べなかった原因\n社長の答えは「電波」",
     "img": [CHAIN], "bubble": "電波のせいなのだ？", "who": "z",
     "post": "シカゴの祭りの3日後、ニアンティックの社長がブログで原因を説明しました。いちばんの原因は、携帯電話の会社の回線が混みすぎたこと。ただし、ゲームが落ちる不具合も自分たちの側にあったと認めています。原因は電波とゲーム、どちらが重いと思いますか？"})
S("m", "normal", "祭りの3日後、社長のハンケは、\nブログで原因を説明したわ。", HANKE, label="3日後のブログ（7月25日）")
S("m", "normal", "いちばんの原因は、携帯電話の会社の\n回線が、混みすぎたこと。", CHAIN, label="いちばんの原因は回線", ans=True)
S("z", "think", "やっぱり、\n電波のせいなのだ。", KID, label="携帯の回線")
S("m", "normal", "でも、それだけじゃないの。\nゲームが落ちる不具合もあった、と認めたわ。", PHONE, label="ゲームの不具合も認めた")
S("m", "normal", "不具合のほうは、サーバーの\n設定を変えて、直したそうよ。", GO, label="サーバーの設定を変えて直した")
S("m", "normal", "ニアンティックは、来る人の数と、\n使う通信の量の見込みを、伝えていたの。", CHAIN, label="見込みは伝えていた")
S("m", "normal", "それを受けて、ある会社は、\n車に積んだ電波塔を持ってきた。", COW, label="車に積んだ電波塔")
S("z", "surprise", "電波塔を、\n車で運んでくるのだ！？", COW, label="移動できる電波塔")
S("m", "normal", "大きなイベントで、よく使われるものよ。\n英語で、COWと呼ばれるの。", COW2, label="COW（車に乗った電波塔）",
  say="大きなイベントで、よく使われるものよ。英語で、カウ、と呼ばれるの。")
S("m", "normal", "Cell On Wheels の頭文字。\n車輪に乗った電波塔、という意味よ。", COW, label="Cell On Wheels",
  say="セル、オン、ホイールズの頭文字。車輪に乗った電波塔、という意味よ。",
  ety=["COW（カウ）", "英語　Cell（携帯の電波の区画）＋On Wheels（車輪の上）"])
S("z", "happy", "カウって、\n牛と同じつづりなのだ。", COW2, label="COW＝牛と同じつづり")
S("m", "normal", "でも、ほかの会社は、\n要らないと判断したそうよ。", C09, label="要らないと判断した会社も")
S("m", "normal", "ブログでは、電波塔を持ってきた\nスプリントが、持ちこたえたと書かれた。", "wiki:en:Sprint Corporation^" + COW, label="持ちこたえた回線")
S("z", "think", "会社によって、\nつながり方がちがったのだ。", CHAIN, label="会社でちがった")
S("m", "normal", "この失敗は、すぐに、\nほかの国の祭りにも響いたわ。", PANO, label="ほかの国にも響いた")
S("m", "normal", "ヨーロッパの4つの町の祭りが、\n延期になったの。", EURO, label="ヨーロッパの4つの町は延期")
S("m", "normal", "コペンハーゲン、プラハ、ストックホルム、\nアムステルダム。10月に開かれたわ。", EURO, label="延期して10月に開催",
  say="コペンハーゲン、プラハ、ストックホルム、アムステルダム。10月に開かれたわ。")
S("z", "think", "日本では、\nどうだったのだ？", YOKO, label="日本では？")
S("m", "normal", "日本では、シカゴの約3週間後に、\n横浜で大きなイベントがあったの。", YOKO, label="横浜（2017年8月）")
S("m", "normal", "みなとみらいの町そのものが、\n会場になったわ。", YOKO_GYM, label="横浜の町に置かれた本物のジム")
S("m", "normal", "来た人は、7日間で200万人を超えた、\nと発表されたわ。", YOKO, label="7日間で200万人以上",
  kana="キ'タ/ヒ'トワ、ナノカカンデ/ニヒャクマ'ンニンオ/コ'エタ、ト/ハッピョオサレタワ")
S("z", "surprise", "人数だけなら、\nシカゴの100倍なのだ！", CHICAGO_YOKO, label="2万人と200万人")
S("m", "normal", "日本の携帯電話の3社が、\n電波塔の車を出したの。", YOKO_AKA, label="日本の携帯電話の3社")
S("m", "normal", "おかげで、大きな通信の障害は\n起きなかったと伝えられたわ。", CHICAGO_YOKO, label="大きな障害は起きなかった", ans=True)
S("z", "think", "準備しだいで、\nつながるものなのだ。", YOKO, label="準備しだい")

# ---- 最深層 ----
T("最深層", "1億7千万円の和解", "最深層　祭りは裁判になった", font="fude",
  x={"head": "遊べなかった\nポケモンGOの祭りで\n運営は157万5000ドルの和解",
     "img": [DALEY], "bubble": "1億7千万円なのだ", "who": "z",
     "post": "2017年のポケモンGOの祭りで遊べなかった参加者が、ニアンティックを集団訴訟で訴えました。翌年、157万5000ドル（約1億7千万円）で和解。飛行機やホテルの代金が補償の対象になり、残ったお金はニアンティックには戻らず、寄付されることになりました。旅費まで返すべきだと思いますか？"})
S("m", "normal", "祭りの5日後、2017年7月27日。\nニアンティックは訴えられたわ。", DALEY, label="2017年7月27日",
  kana="マツリノ/イツカゴ'、ニセンジュウナ'ナネン/シチガツ/ニジュウシチ'ニチ。ニアンティ'ックワ/ウッタエラ'レタワ")
S("m", "normal", "訴えたのは、カリフォルニア州から\nシカゴまで来た、男の人よ。", TRIP, label="カリフォルニア州から来た参加者")
S("m", "normal", "社長のブログが出てから、\nたった2日後のことよ。", HANKE, label="ブログの2日後")
S("z", "surprise", "西の海岸から、\nアメリカの真ん中まで来たのだ。", TRIP, label="カリフォルニア → シカゴ")
S("m", "normal", "訴えた場所は、シカゴのある\nクックカウンティの裁判所。", DALEY, label="クックカウンティの裁判所（シカゴ）")
S("m", "normal", "カウンティは、日本でいう郡のような\nまとまりよ。", DALEY, label="カウンティ＝郡のようなまとまり")
S("m", "normal", "しかも、ただの裁判じゃないの。\n集団訴訟よ。", C08, label="集団訴訟", ans=True)
S("z", "think", "集団訴訟って、\nみんなで訴えるのだ？", C08, label="集団訴訟とは？")
S("m", "normal", "1人が、同じ目にあった人みんなの\n代わりに、訴える仕組みよ。", CROWD, label="1人が、みんなの代わりに訴える")
S("m", "normal", "勝ったり和解したりすれば、\n会場にいた人みんなが、受け取れるの。", CROWD, label="来場者みんなが対象")
S("z", "think", "でも、20ドルは\nもう返してもらったのだ。", WB, label="20ドルは返金ずみ")
S("m", "normal", "そこが大事なところ。\n求めたのは、チケット代じゃないの。", WB, label="求めたのはチケット代ではない")
S("m", "normal", "飛行機や、ホテルの代金。\nつまり、旅費よ。", COST, label="求めたのは旅費", ans=True)
S("z", "surprise", "遠くから来た人は、\n20ドルどころじゃないのだ！", COST, label="旅費は20ドルどころではない")
S("m", "normal", "訴えでは、遊べると思わせて\nお金を払わせた、と主張したわ。", STAGE, label="遊べると思わせた、という主張")
S("m", "normal", "大きなコンサートと同じで、回線が混むのは\n前から分かったはずだ、ともね。", FIELD, label="混むのは予想できた、という主張")
S("m", "normal", "そして、2018年3月。\n和解の中身が、明らかになったの。", DALEY, label="2018年3月　和解")
S("m", "normal", "ニアンティックが出すお金は、\n157万5000ドル。", DALEY, label="157万5000ドル",
  big="157万5000ドル", bf="mincho", ans=True,
  kana="ニアンティ'ックガ/ダ'ス/オカネワ、ヒャクゴジュウナナマンゴセ'ンドル")
S("z", "surprise", "日本円だと、\nいくらなのだ！？", PANO, label="日本円だと？")
S("m", "normal", "当時のお金で、\nおよそ1億7千万円よ。", PANO, label="およそ1億7千万円",
  kana="ト'オジノ/オカネデ、オヨソ/イチオクナナセ'ンマンエンヨ")
S("m", "normal", "補償されたのは、飛行機、ホテル、\nレンタカー、駐車場、ガソリン代。", COST, label="旅費が補償の対象")
S("m", "normal", "ただし、高い金額を求めるには、\n領収書が必要だったわ。", COST, label="高い請求には領収書が要る")
S("m", "normal", "そして、配ったあとに\nお金が余ったら、どうなると思う？", FIELD, label="余ったお金は？")
S("z", "think", "ニアンティックに\n戻るのだ？", GO, label="ニアンティックに戻る？")
S("m", "normal", "戻らないの。\n1ドルも、戻らない。", GO, label="1ドルも戻らない", ans=True)
S("m", "normal", "余ったお金は、シカゴの子どもの\n運動を支える団体などに、寄付されるの。", FOUNT, label="余りは、シカゴの団体に寄付")
S("z", "think", "祭りのお金が、\nシカゴの子どもたちに行くのだ。", FOUNT, label="シカゴの子どもたちへ")
S("m", "normal", "次の年の2018年、シカゴの祭りは、\nリンカーンパークという別の公園で開かれたわ。", LINCOLN, label="リンカーンパーク（2018年）")
S("m", "normal", "携帯電話の会社は、電波塔の車を\nいくつも出したの。", COW, label="電波塔の車を増やした")
S("m", "normal", "人が1か所に集まらないよう、\n長い道に沿って、場所を分けたわ。", LINCOLN, label="長い道に沿って場所を分けた")
S("m", "normal", "このときは、大きな障害もなく、\n祭りは成功したと伝えられたわ。", LINCOLN, label="2018年は成功", ans=True)
S("z", "happy", "1年で、\nちゃんと取り返したのだ。", LINCOLN, label="1年で取り返した")
S("m", "normal", "そして2026年。ポケモンGOの祭りは、\nあのグラントパークに戻ってきたの。", SKY, label="2026年　グラントパークに戻ってきた")
S("m", "normal", "そのあいだに、運営も変わったわ。2025年、\nニアンティックはゲームの事業を売ったの。", GO, label="2025年　ゲームの事業を売却")
S("m", "normal", "買ったのは、スコープリーという\nアメリカのゲーム会社よ。", GO, label="スコープリー（アメリカのゲーム会社）")
S("z", "surprise", "9年たって、\n同じ公園なのだ！", PANO, label="2017年と同じ公園")

# ---- まとめ ----
S("m", "think", "今日の答え。2017年のシカゴの祭りは、\n電波とゲームの両方が持たなかった。", CHAIN, label="今日の答え", sec="まとめ")
S("m", "normal", "おわびは、払った額の6倍と、ルギア。\nそれでも、旅費は戻らなかった。", GIFT, label="6倍のおわびとルギア")
S("m", "normal", "だから、遠くから来た人たちは、\n裁判で旅費を取り返したのよ。", TRIP, label="旅費は裁判で")
S("z", "think", "20ドルの祭りが、\n1億7千万円の和解になったのだ。", DALEY, label="20ドルから、1億7千万円へ")
S("m", "normal", "あなたなら、20ドルの返金と、\nルギアで許せた？", LUGIA, label="あなたなら許せた？")
S("z", "happy", "今日の採掘はここまでなのだ。\nチャンネル登録も、よろしくなのだ。", PANO, label="グラントパーク（2017年）")
L.append({"type": "ed"})

script = {
    "no": 19,
    "title": "ポケモンGOの祭りで2万人が遊べず、運営は1億7千万円を払った。",
    "neta": "シカゴの1周年イベントは30分で完売したのにつながらなかった",
    "thumb": {"layout": "v2", "pre": "ポケモンGOの祭りで", "big": ["2万人が", "遊べない"], "hl": 1, "hl_color": "red",
              "fonts": ["mincho", "mincho"], "pre_font": "maru", "pre_size": 66,
              "back": PANO, "photo": STAGE, "photo_label": "「ゲームを直せ！」",
              "chara": None, "big_w": 640},
    "lines": L,
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(script, open(os.path.join(here, "script.json"), "w"), ensure_ascii=False, indent=1)
n = sum(len(l.get("t", "").replace("\n", "")) for l in L)
print("行数", len(L), "字幕の字数", n)
