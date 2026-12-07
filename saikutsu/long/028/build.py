import json, os
# 第028回 台本（パルワールドをめぐる任天堂の特許出願、退けた決め手はファンが作ったポケモンの動画だった。）
# 2026-12-08 定期作業で作成。ネタ帳の未着手に「事件・裁判・禁止・処分」の実験に合う題材が無かったので自分で探した
# （ネタ帳に「（新規）」の名前で足して「動画にした」にした）。12/1〜12/14 公開分は事件・裁判の題材の実験（SNS実験記録）。
# 裏取り（2つ以上の出典で照合）：
#   パルワールドの早期アクセス 2024-01-19：ポケットペアの声明、GamesRadar、Steam
#   約1か月で2500万人（Steam 1500万本、Xbox 1000万人、2024-02-22 発表）：Game*Spark、AUTOMATON
#   株式会社ポケモンの声明 2024-01-25（「いかなる利用も許諾しておりません」「調査を行った上で、適切な対応」）：株式会社ポケモン、AUTOMATON
#   提訴 2024-09-18（東京地裁、発表 9-19）、原告は任天堂と株式会社ポケモン、差止めと各500万円＋遅延損害金：株式会社ポケモン、AUTOMATON、テクノエッジ、ポケットペアの声明、GIGAZINE
#   特許3件（第7493117号 出願2024-02-26／登録05-22、第7528390号 出願03-05／登録07-26、第7545191号 出願07-30／登録08-27）、
#     3件とも2021-12-22 の出願から分けた分割出願：ポケットペアの声明、AUTOMATON、GamesRadar、Games Fray、Google Patents
#   特許の中身（請求項）：Google Patents の公報（JP7545191B1、JP7493117B2、JP7528390B2）を直接読んだ
#   v0.3.11（2024-11-30）でパルの呼び出し方を変更、v0.5.5 で滑空にグライダーが必要に（2025-05 予告）：ポケットペアの声明（2025-05-08）、Game World Observer、GAME Watch
#   請求を旧バージョンに絞った（2025年）：AUTOMATON（2026-06-12）、VGC
#   勝っても賠償は最大500万円ほどという試算：Game*Spark（2026-06-12、Games Fray の見方）、VGC
#   US 12,403,397（2025-09-02 登録）、長官ジョン・スクワイアズの職権の再審査命令（2025-11-03）、2026年3月下旬に26項すべて拒絶（最終ではない）、
#     先行例に任天堂自身の出願2件：Game*Spark、AUTOMATON、Games Fray、PC Gamer
#   関連の出願 2024-031879 への拒絶理由通知（ARK の麻痺の矢が先行例）：AUTOMATON（2025-10-30）、Game*Spark（2025-10-30）
#   出願 2026-019762（タッチパネルの捕獲）：2026年4月 拒絶理由通知、6月 意見書、7月 拒絶査定、決め手は2013年5月 YouTube のファンの動画「Pokemon Generations」、
#     任天堂の反論（著作権を侵害するゲームの動画に過ぎない／ポケモン・サトシ・ピカチュウという言葉で説明するのは不適切）、
#     特許庁（著作権侵害の有無は進歩性の判断に影響しない／小動物の姿をしたオブジェクト、赤い帽子を身につけた少年の姿をしたオブジェクトに言い換えても同じ）：
#     Game*Spark（2026-07-18）、GameBusiness（2026-07-19）、GamesRadar
#   2026-09-03 不服審判の請求：GameBusiness（2026-09-12）、Game*Spark（2026-09-11）
#   東京地裁は 2026-11-09 に見解を示す予定と報道：Game*Spark（2026-06-12）、MEDIAMIXI。判決や和解の報道は12月8日の時点で見つからなかった
#   パルワールド 1.0 は 2026-07-10：Steam、VGC
L = []
def S(w, face, t, img=None, **kw):
    d = {"w": w, "face": face, "t": t}
    if img: d["img"] = img
    d.update(kw); L.append(d)
def T(sub, t, sec=None, **kw):
    L.append({"type": "title", "sub": sub, "t": t, **({"sec": sec} if sec else {}), **kw})

# Steam のストアの画面写真（2026-12-08 に Chrome で取ってきてこのフォルダに置いた。Actions からは Steam の画像が取れない）
PAL = {"f81b7c4f20be3b99f76a1415c4cdb9b444c99b97": 0, "648ed4266fc18f413292292741304ef648421c55": 1, "b3cea7c9f04a67d784d4c6a0c157a11d6268b189": 2,
       "cd7b46028d10c21db8fc8217192094d309efcebc": 3, "06e27c15c7b4b10233c937b887cf6a6925c83009": 4, "a99fba5536acde781bd863cb3555c10b5b96c0ae": 5,
       "1e6f7cf3c58086df2a3e9b13a988c2681d372b2d": 6, "b463e0cc770b5ea81230a1db561c100f5fdb3c30": 7, "e2c34987fa3f3893480afed747b0c2ede52e5a31": 8,
       "348aae38bc825f667656e5f9c1287761c1d339f7": 9, "6ce0960860f1009b7d10ba225ead4cc377286115": 10, "efec2f6aaaca15d66e30455e3b57383fdaa246c5": 11,
       "43ed640c916ec689981a74f0818e5b9c77204d1c": 12, "c6a8e8dc8640ebd1409b1e72fe6e9db7d1c1d57a": 13, "c386fc9813a95c54a4c9c024bf21e5011bcaadad": 14,
       "84c7d900e173e6933057bf2038eb61288db8f5bb": 15, "88c603ab6cd66c229d3283d312a50d14e3e4c77c": 16}
def SS_(h): return "pal_%02d.jpg" % PAL[h]
P_SHEEP = SS_("f81b7c4f20be3b99f76a1415c4cdb9b444c99b97")   # 銃を持つ羊のパル
P_ARMOR = SS_("648ed4266fc18f413292292741304ef648421c55")
P_FLY = SS_("b3cea7c9f04a67d784d4c6a0c157a11d6268b189")     # 空を飛ぶパルに乗る
P_CRYS = SS_("06e27c15c7b4b10233c937b887cf6a6925c83009")
P_BASE = SS_("1e6f7cf3c58086df2a3e9b13a988c2681d372b2d")    # 拠点で働くパル
P_CAT = SS_("b463e0cc770b5ea81230a1db561c100f5fdb3c30")
P_GUN = SS_("e2c34987fa3f3893480afed747b0c2ede52e5a31")     # 機関銃のパル
P_WHITE = SS_("348aae38bc825f667656e5f9c1287761c1d339f7")
P_SNOW = SS_("6ce0960860f1009b7d10ba225ead4cc377286115")    # 雪原で乗る
P_FIELD = SS_("efec2f6aaaca15d66e30455e3b57383fdaa246c5")   # 草原とパル
P_MONKEY = SS_("43ed640c916ec689981a74f0818e5b9c77204d1c")
P_YELLOW = SS_("c6a8e8dc8640ebd1409b1e72fe6e9db7d1c1d57a")
P_FLOWER = SS_("c386fc9813a95c54a4c9c024bf21e5011bcaadad")
P_PINK = SS_("84c7d900e173e6933057bf2038eb61288db8f5bb")
P_NIGHT = SS_("88c603ab6cd66c229d3283d312a50d14e3e4c77c")
# 特許の公報の図（Google Patents）
# 特許の公報の図（Google Patents の patentimages。Actions から取れないので Chrome で取ってきてこのフォルダに置いた）
def PI_(u): return "pat_" + u.rsplit("/", 1)[1]
F_THROW = PI_("54/7e/89/1f256fa95c5d5c/0007545191000009.png")     # 第7545191号 図8 ボールを投げる
F_NICE = PI_("08/dd/a1/ce87d272146778/0007545191000010.png")      # 図9 捕まえた（Nice!）
F_AIM = PI_("66/31/0c/455468a86c2eb9/0007545191000012.png")       # 図11 狙う
F_BATTLE = PI_("78/b8/59/d6f0a2eb8e9500/0007545191000013.png")    # 図12 戦わせる
F_BATTLE2 = PI_("f0/52/fb/3a2cd3a19c2850/0007545191000014.png")   # 図13
F_ZUKAN = PI_("ac/c6/e5/f9874ca058ad85/0007545191000018.png")     # 図17 図鑑のタスク
F_DRAGON = PI_("87/aa/bd/d43bc2aeb9c8cc/0007545191000019.png")    # 図18 空のドラゴン
F_GAUGE = PI_("1d/30/d9/e370bdd9e19eb4/0007493117000012.png")     # 第7493117号 捕まえやすさの表示
F_GAUGE2 = PI_("17/a8/7f/10ccecc2b7e8f7/0007493117000013.png")
F_RIDE = PI_("e4/1b/1d/bbc5c57751ef2c/0007528390000008.png")      # 第7528390号 乗って移動
F_RIDE2 = PI_("31/6b/81/ec8e7f9cb600fd/0007528390000010.png")     # 空中で乗りかえる
F_RIDE3 = PI_("ca/83/5d/13738aa0ecfbf1/0007528390000011.png")
# コモンズ（2026-12-08 に内蔵ブラウザのコモンズのタブで実在と作者・ライセンスを確かめた）
COURT = "commons:Buisiness Court Meguro.jpg"                       # Doricono CC BY-SA 4.0
NIN1 = "commons:Nintendo Headquarters in Kyoto.jpg"                # Insightwm CC BY-SA 4.0
NIN2 = "commons:Headquarters of Nintendo Co., Ltd.jpg"             # Tokumeigakarinoaoshima CC BY-SA 4.0
NIN3 = "commons:Nintendo Headquarters - panoramio.jpg"             # DVMG CC BY 3.0
JPO1 = "commons:Japan Patent Office Building 20150915.jpg"         # そらみみ CC BY-SA 4.0
JPO2 = "commons:Japan Patent Office.jpg"                           # Dick Thomas Johnson CC BY 2.0
JPO3 = "commons:Japan-Patent-Office-01.jpg"                        # Rs1421 CC BY-SA 3.0
TPC = "commons:Entrance of The Pokémon Company in Tokyo.jpg"       # Syced CC BY-SA 4.0
TPC_LOGO = "commons:Logo of The Pokémon Company.jpg"
PP_LOGO = "commons:Pocketpair company new logo.png"
SQUIRES = "commons:John Squires.jpg"                               # アメリカ商務省 パブリックドメイン
TCOURT = "commons:Tokyo Court Complex Building.jpg"                # Kakidai CC BY-SA 4.0
GAMEPASS = "commons:Xbox Game Pass 2020 logo - colored version.svg"
STEAM = "commons:Steam icon logo.svg"
NIN_LOGO = "commons:Nintendo Kyoto logo white-red square.png"
KONAMI = "commons:Konami 4th logo 1.svg"
GLIDER = "commons:Paraglider (14069641472).jpg"                    # Ed Dunens CC BY 2.0
GAVEL = "commons:Wooden gavel 20170417.jpg"                        # Santeri Viinamäki CC BY-SA 4.0
SWITCH = "commons:Nintendo-Switch-Console-Docked-wJoyConRB.jpg"    # Evan-Amos パブリックドメイン
ARCEUS = "commons:Pokémon Legends Arceus Logo.png"
PLAYER = "commons:InclusiveGameLab Person-Playing-Nintendo-Switch 1 CC-BY-SA.jpg"
YT = "commons:YouTube Logo 2017.svg"

REL_SUE = ("rel:N=" + NIN_LOGO + "|任天堂@0.15,0.3;K=" + TPC_LOGO + "|株式会社ポケモン@0.15,0.75;P=" + PP_LOGO
           + "|ポケットペア　（パルワールド）@0.83,0.52;N>P:訴えた;K>P:訴えた")
ROW_DATES = ("row:" + ARCEUS + "|2021年12月　元の出願>" + P_FIELD + "|2024年1月　パルワールド発売>" + F_THROW + "@crop=0,0,1,0.6|2024年7月　分けた出願")
ROW_SPLIT = "row:art:100|元の出願（2021年）>art:101|分けた出願A;art:101|分けた出願B;art:101|分けた出願C"
REL_US = ("rel:N=" + NIN_LOGO + "|任天堂の特許　（アメリカ）@0.2,0.45;S=" + SQUIRES + "|特許商標庁の長官@0.8,0.45;S>N:もう一度審査せよ")

# ---- つかみ ----
S("m", "normal", "ポケモンを、「小動物の姿をした\nオブジェクト」と言いかえた、\n国の書類があるの。", JPO1,
  sec="ポケモン雑学採掘場", label="日本の特許庁")
S("z", "surprise", "小動物の、\nオブジェクト……？", "sil:art:25", label="小動物の姿をしたもの？")
S("m", "normal", "任天堂とポケモン社が出した\n特許の出願を、特許庁が\n認めなかったときの書類よ。", JPO2, label="特許の出願を認めなかった")
S("m", "normal", "決め手になったのは、2013年に\nファンが作った、ポケモンの\n非公式のゲームの動画だったの。", "commons:YouTube Logo (2013-2017).svg", label="2013年に投稿された動画", ans=True)
S("z", "shock", "ファンの動画が、\n任天堂の出願を止めたのだ！？", "art:54", label="ファンの動画が？", big="ファンの動画", bf="mincho")
S("m", "normal", "始まりは、ポケモンに似ていると\n言われた、あのゲームとの裁判よ。", P_FIELD, label="あのゲーム")
L.append({"type": "op", "w": "m", "t": "ポケモンの深い雑学を掘り出す、\nポケモン雑学採掘場。",
          "say": "ポケモンの深い雑学を掘り出す、ポケモン雑学さいくつじょう。"})

# ---- 導入 ----
S("z", "happy", "めたん、見てほしいのだ。\nボールを投げて、モンスターを\n捕まえたのだ。", P_SHEEP,
  sec="導入　ボールを投げて捕まえる", label="ボールで捕まえる？")
S("m", "normal", "ポケモンの新作？\nそれにしては、羊が銃を持っているわね。", "art:179", label="羊が銃を持っている")
S("z", "happy", "パルワールドなのだ。\n捕まえた仲間に、拠点で\n働いてもらうのだ。", P_BASE, label="拠点で働く仲間")
S("m", "normal", "その、ボールを投げて捕まえる\n遊び方。実は今、裁判で\n争われているのよ。", GAVEL, label="裁判で争われている")
S("z", "surprise", "ボールを投げるのに、\n裁判なのだ？", "art:129", label="ボールを投げるだけで？")
S("m", "normal", "今日は、任天堂とポケモン社が\n取った特許と、その特許に\n挑んだ人たちの話よ。", NIN1, label="京都の任天堂の本社")
T("本日の採掘", "ファンの動画は、なぜ任天堂の特許出願を止められたのか？", font="mincho")

# ---- 第一層 ----
T("第一層", "パルワールドが来た", sec="第一層　パルワールドが来た", font="deco",
  x={"head": "パルワールドは発売から\n約1か月で\n2500万人が遊んだ", "img": [P_FIELD], "bubble": "すごい数なのだ", "who": "z",
     "post": "2024年1月19日、東京のゲーム会社ポケットペアの『パルワールド』が早期アクセスで出ました。モンスターを捕まえて戦わせ、拠点で働かせ、銃も撃つ。約1か月後、遊んだ人はSteamとXboxを合わせて2500万人に。ポケモン社は「いかなる利用も許諾しておりません」と声明を出しました。"})
S("m", "normal", "パルワールドは、2024年の\n1月19日に出たゲームよ。", P_ARMOR, label="2024年1月19日に発売")
S("m", "normal", "作ったのは、東京のゲーム会社、\nポケットペア。まだ完成前の版を\n先に売る、早期アクセスで出したの。", PP_LOGO, label="作った会社　ポケットペア")
S("z", "think", "完成前なのに、\n売っていいのだ？", "art:39", label="完成前に売る？")
S("m", "normal", "パソコンのゲームでは、よくある\n売り方よ。遊ぶ人の声を聞きながら、\n作り続けるの。", STEAM, label="ゲームのお店　Steam")
S("m", "normal", "モンスターを捕まえて、戦わせる。\nここまでは、ポケモンと同じ。", P_CRYS, label="捕まえて、戦わせる")
S("m", "normal", "でも、捕まえた仲間を、\n工場で働かせたり、\n銃を持たせたりもできるの。", P_GUN, label="銃を持たせることもできる")
S("z", "think", "ポケモンなら、\nぜったいにできないのだ。", "art:94", label="ポケモンではできない")
S("m", "normal", "その組み合わせが受けて、\n発売から約1か月で、\n2500万人が遊んだわ。", P_MONKEY, label="約1か月で2500万人",
  big="2500万人", bf="reggae")
S("m", "normal", "内訳は、Steamで売れたのが\n約1500万本、Xboxで遊んだ人が\n約1000万人よ。", GAMEPASS, label="SteamとXboxで")
S("z", "shock", "2500万人！？\n大ヒットなのだ。", "art:59", label="大ヒット")
S("m", "normal", "見た目がポケモンに似ているという\n声も、たくさん出たの。", P_YELLOW, label="似ていると言われたパル")
S("m", "normal", "発売の6日後、ポケモン社は、\n声明を出したわ。", TPC, label="株式会社ポケモン（東京）")
S("m", "normal", "ポケモンの、いかなる利用も\n許諾していない。調べたうえで、\n適切な対応を取るとしたの。", TPC_LOGO, label="「許諾しておりません」")
S("z", "think", "きびしい言い方なのだ……。", "art:57", label="ポケモン社の声明")
S("m", "normal", "そして、訴えが起きたのは、\nそれから約8か月後のことよ。", P_WHITE, label="約8か月後")

# ---- 第二層 ----
T("第二層", "訴えたのは、特許だった", sec="第二層　訴えたのは特許だった", font="dot",
  x={"head": "任天堂とポケモン社は\nパルワールドを\n著作権ではなく特許で訴えた", "img": [F_THROW], "bubble": "特許なのだ？", "who": "z",
     "post": "2024年9月、任天堂と株式会社ポケモンは、パルワールドのポケットペアを東京地裁に訴えました。理由は見た目が似ているという著作権ではなく、特許。ボールを投げて捕まえる、空を飛ぶ仲間に乗りかえる、といったゲームの仕組みの権利です。請求は差止めと、2社に各500万円でした。"})
S("m", "normal", "2024年の9月18日。\n任天堂とポケモン社は、\nポケットペアを訴えたわ。", REL_SUE, label="訴え（2024年9月18日）")
S("m", "normal", "特許の争いは、東京地方裁判所の、\n知的財産を専門に扱う部で\n審理されるの。", COURT, label="知財の裁判の庁舎（目黒）")
S("z", "think", "見た目がポケモンに\nそっくりだから、なのだ？", P_PINK, label="見た目が似ているから？")
S("m", "normal", "それが、違ったの。\n訴えの理由は、見た目の著作権じゃ\nなくて、特許だったのよ。", "art:63", label="理由は特許", ans=True)
S("z", "think", "著作権と特許は、\nどう違うのだ？", "art:202", label="著作権と特許のちがい")
S("m", "normal", "著作権は、絵や文章のような\n表現を守るもの。何もしなくても、\n作った時に生まれるの。", "art:399", label="著作権　表現を守る")
S("m", "normal", "特許は、新しい仕組みや技術を\n守るもの。国に出願して、\n審査に通らないと、もらえないわ。", JPO3, label="特許　仕組みを守る（審査がいる）")
S("z", "think", "ゲームの仕組みにも、\n特許が取れるのだ？", SWITCH, label="ゲームの仕組みにも特許？")
S("m", "normal", "取れるの。ゲームの動かし方を、\nプログラムの発明として出すのよ。", F_AIM, label="特許の図（狙いを定める）")
S("m", "normal", "その年の11月、ポケットペアが、\n訴えられた特許は3つだと\n明かしたわ。", "art:233", label="訴えられた特許は3つ")
S("m", "normal", "1つ目。照準を合わせてボールを投げ、\n当たったら、捕まえられたかを\n判定する仕組み。", F_THROW, label="特許第7545191号の図")
S("m", "normal", "特許の文では、捕まえることを、\n「プレイヤが所有する状態に\n設定させる」と書くの。", "art:82", label="特許の文の書き方")
S("z", "think", "ずいぶん、かたい\n言い方なのだ。", "art:162", label="かたい言い方")
S("m", "normal", "しかも、ボールの代わりに、\n戦う仲間を選んで投げれば、\nそのまま戦わせることもできる。", F_BATTLE2, label="仲間を投げて戦わせる")
S("z", "surprise", "それ、レジェンズ\nアルセウスなのだ！", ARCEUS, label="ポケモンレジェンズ アルセウス")
S("m", "normal", "そうね。図を見ると、\nアルセウスの遊び方に、\nよく似ているわね。", F_NICE, label="図9「Nice!」　捕まえた")
S("z", "think", "ボクのころは、ボールを投げるのは、\nバトルが始まってからだったのだ。", "art:254", label="昔はバトルの中で投げた")
S("m", "normal", "外の世界で、そのまま投げて捕まえる\n遊び方は、アルセウスで大きく\n広まったものね。", "art:487", label="外の世界で投げて捕まえる")
S("m", "normal", "2つ目は、狙っているあいだに、\n捕まえやすさを表示する仕組み。", F_GAUGE2, label="特許第7493117号の図")
S("m", "normal", "3つ目は、仲間に乗って移動して、\n空中で、空を飛べる仲間に\n乗りかえる仕組みよ。", F_RIDE2, label="特許第7528390号の図")
S("z", "think", "どれも、パルワールドで\nできることなのだ……。", P_FLY, label="パルワールドで空を飛ぶ")
S("m", "normal", "求めたのは、ゲームを売るのを\nやめることと、2社に、\nそれぞれ500万円よ。", "art:52", label="差止めと各500万円")
S("z", "surprise", "2500万人のゲームで、\n500万円なのだ？", P_CAT, label="意外と少ない？")
S("m", "normal", "お金より、売るのを止めることが\n大事だったのかもしれないわね。", "art:446", label="大事なのは差止め？")

# ---- 第三層 ----
T("第三層", "発売のあとの出願", sec="第三層　発売のあとの出願", font="train",
  x={"head": "パルワールドを訴えた特許は\n3つとも\n発売のあとに出願されていた", "img": [F_RIDE], "bubble": "あとからなのだ？", "who": "z",
     "post": "パルワールドが訴えられた3つの特許は、どれもパルワールドの発売のあとに出願されていました。ただし、2021年12月の出願から分けた「分割出願」なので、元の出願の日付を引き継げます。3つ目は出願から28日で登録され、その22日後に訴えが起きました。"})
S("m", "normal", "ここからが、掘りがいのある所。\n3つの特許が出願された日を\n見てみましょう。", "art:95", label="出願された日")
S("m", "normal", "1つ目は、2024年の2月26日。\n2つ目は、3月5日。\n3つ目は、7月30日。", F_GAUGE, label="3つの特許の出願日")
S("z", "think", "パルワールドが出たのは、\n1月19日なのだ。", P_FLOWER, label="パルワールドは1月19日")
S("m", "normal", "そう。3つとも、パルワールドが\n出たあとに、出願されているの。", ROW_DATES, label="出願はどれも発売のあと", ans=True)
S("z", "shock", "あとから特許を取って、\n訴えたのだ！？", "art:68", label="あとから特許？",
  big="発売のあとに出願", bf="mincho")
S("m", "normal", "そう聞こえるわよね。でも、\nそこには、分割出願という\n仕組みがあるの。", "art:81", label="分割出願という仕組み")
S("m", "normal", "1つの出願の中には、たくさんの\nアイデアを書いておけるわ。", "art:235", label="1つの出願にたくさんのアイデア")
S("m", "normal", "そのアイデアの一部を、あとから\n切り分けて、別の出願にできる。\nそれが、分割出願よ。", ROW_SPLIT, label="分割出願")
S("m", "normal", "切り分けた出願は、元の出願の\n日付を、そのまま引き継げるの。", "art:103", label="元の日付を引き継ぐ")
S("z", "think", "元の出願は、\nいつなのだ？", "art:79", label="元の出願はいつ？")
S("m", "normal", "2021年の12月22日。\nパルワールドより2年も前よ。", "art:483", label="元の出願（2021年12月）")
S("m", "normal", "アルセウスが出たのが、\n2022年の1月28日だから、\nその1か月ほど前ね。", "art:493", label="アルセウスの発売の約1か月前")
S("z", "think", "それなら、ずるくは\nないのだ……？", "art:121", label="ずるくはない？")
S("m", "normal", "決まりの上では、正しい使い方よ。\n元の書類に書いてあったことしか、\n切り分けられないから。", "art:122", label="元の書類にあることだけ")
S("m", "normal", "ただ、速さは目立ったわ。\n3つ目の特許は、出願から\nわずか28日で登録されたの。", F_DRAGON, label="出願から28日で登録")
S("m", "normal", "登録されたのが、8月27日。\n訴えたのは、その22日後よ。", "art:65", label="登録の22日後に訴えた")
S("z", "surprise", "特許ができて、\nすぐに訴えたのだ。", "art:143", label="すぐに訴えた")
S("m", "normal", "しかも、この元の出願からは、\nその後も、いくつもの出願が\n切り分けられ続けているわ。", F_ZUKAN, label="同じ元から分けた出願の図")

# ---- 第四層 ----
T("第四層", "ポケットペアの反撃", sec="第四層　ポケットペアの反撃", font="reggae",
  x={"head": "アメリカの特許庁の長官が\n任天堂の特許に\nもう一度審査を命じた", "img": [SQUIRES], "bubble": "異例なのだ", "who": "z",
     "post": "任天堂がアメリカで取った、呼び出した仲間を戦わせる特許について、2025年11月、アメリカ特許商標庁の長官が自分の判断で再審査を命じました。2026年3月の審査では、26の請求項がすべて拒絶。先に知られていた例として、任天堂自身の過去の出願まで挙げられました。最終判断ではありません。"})
S("z", "think", "訴えられたポケットペアは、\nどうしたのだ？", "art:186", label="ポケットペアは？")
S("m", "normal", "最初に、パルワールドの運営を\n止めるつもりはない、と言ったわ。", "commons:Pocket Pair logo.webp", label="売るのはやめない")
S("m", "normal", "そのうえで、ゲームを変えたの。\n2024年の11月30日の更新で、\nパルを投げて出すのをやめた。", SS_("a99fba5536acde781bd863cb3555c10b5b96c0ae"), label="投げて出すのをやめた")
S("m", "normal", "パルは、投げるのではなく、\n自分の横に出てくるようになったの。", "art:440", label="横に出てくる")
S("m", "normal", "2025年の5月には、パルに乗って\n滑空するのもやめて、グライダーの\n道具を使う形にすると発表したわ。", GLIDER, label="滑空はグライダーで")
S("z", "sad", "遊び方が、\n変わってしまったのだ。", P_SNOW, label="遊び方が変わった")
S("m", "normal", "ポケットペアは、訴えのために\n変えた、と認めたうえで、\n特許は無効だ、と言い続けているの。", "art:197", label="特許は無効だと主張")
S("z", "think", "無効って、\nどういうことなのだ？", "art:442", label="無効とは？")
S("m", "normal", "特許は、それまで世の中に無かった\n新しいものにしか、与えられないの。", "art:385", label="新しいものにだけ")
S("m", "normal", "前からほかのゲームにあった仕組みなら、\nそもそも特許にしてはいけなかった\nという主張よ。", KONAMI, label="前からあったなら無効")
S("m", "normal", "実は、日本の特許庁も、2025年の\n10月に、同じ元から分けた別の出願に、\n新しくない、という通知を出しているの。", "commons:PatentOfficeJapan2.jpg", label="別の出願にも通知（2025年）")
S("m", "normal", "例に挙げたのは、恐竜を捕まえて\n育てるゲーム、アークの、\n相手を眠らせる矢だったわ。", "art:142", label="恐竜のゲーム　アーク")
S("z", "surprise", "恐竜のゲームまで、\n出てくるのだ。", "art:697", label="恐竜のゲームも")
S("m", "normal", "海の向こうでも、動きがあったわ。\n任天堂は、2025年の9月に、\nアメリカでも特許を取っていたの。", NIN2, label="任天堂の本社（京都）")
S("m", "normal", "呼び出した仲間を、戦わせる\n仕組みの特許よ。", F_BATTLE, label="仲間を戦わせる仕組み")
S("m", "normal", "ところが、そのおよそ2か月後。\nアメリカの特許商標庁の長官が、\nもう一度審査せよ、と命じたの。", REL_US, label="長官の命令（2025年11月）")
S("z", "surprise", "いちばん偉い人が、\nわざわざなのだ？", SQUIRES, label="長官ジョン・スクワイアズ")
S("m", "normal", "長官が自分から命じるのは、\nとても珍しいことだと\n報じられたわ。", "art:149", label="異例の命令")
S("m", "normal", "2026年の3月、審査官は、26ある\n請求項を、すべて拒絶したの。\nまだ、最終の判断ではないけどね。", "art:609", label="26の請求項をすべて拒絶", ans=True)
S("m", "normal", "前からあった例として挙げられた\n中には、任天堂自身の、\n昔の出願も2つ入っていたわ。", NIN3, label="任天堂自身の昔の出願も")
S("z", "shock", "自分の昔の出願に、\n止められたのだ！？", "art:7", label="自分の出願に止められた")
S("m", "normal", "日本の裁判のほうも、任天堂は\n2025年に、訴えを、仕様を変える前の\n古い版に絞ったと報じられたわ。", TCOURT, label="訴えを古い版に絞った")
S("m", "normal", "勝っても、払われるお金は\n最大で500万円ほど、という\n見方もあるの。", "art:427", label="勝っても最大500万円ほど？")

# ---- 最深層 ----
T("最深層", "ファンの動画", sec="最深層　ファンの動画", font="mincho",
  x={"head": "任天堂の特許出願を\n退けた決め手は\nファンが作ったポケモンの動画", "img": [JPO2], "bubble": "ファンが勝ったのだ", "who": "z",
     "post": "パルワールドの裁判と同じ元から分けた任天堂の特許出願が、2026年7月、特許庁に退けられました。決め手は2013年にYouTubeに上がった、ファンが作った非公式の3Dポケモンのゲームの動画。任天堂は「著作権を侵害するゲームの動画」と反論しましたが、特許庁は「著作権の侵害の有無は関係ない」と答えました。"})
S("m", "normal", "そして、冒頭の話よ。同じ元の\n出願から分けた、別の出願が、\n日本の特許庁で審査されていたの。", "commons:Japan-Patent-Office-02.jpg", label="同じ元から分けた別の出願")
S("m", "normal", "タッチパネルで操作して、\nモンスターを捕まえる仕組みの\n出願よ。", PLAYER, label="タッチパネルで捕まえる仕組み")
S("m", "normal", "2026年の4月、特許庁は、\nこれは新しくない、という\n通知を出したわ。", "art:200", label="新しくないという通知（4月）")
S("m", "normal", "新しくない証拠に挙げたのが、\n2013年の5月に、ユーチューブに\n上がった動画だったの。", YT, label="2013年5月の動画")
S("m", "normal", "ファンが、ポケモンを3Dのゲームに\nしようとして作った、非公式の\nゲームを遊ぶ動画よ。", "art:137", label="ファンが作った3Dのポケモン")
S("z", "surprise", "13年も前の、\nファンの動画なのだ！？", "art:135", label="13年前の動画")
S("m", "normal", "6月、任天堂の側は、言い返したわ。", "art:150", label="任天堂の反論（6月）")
S("m", "normal", "あれは、ポケモンの著作権を侵害する\nゲームの動画にすぎないって。", "art:151", label="「著作権を侵害するゲームの動画」")
S("m", "normal", "さらに、ポケモンや、サトシ、\nピカチュウという言葉で説明するのは、\nふさわしくない、とも書いたの。", "art:25", label="「ポケモン、サトシ、ピカチュウ」")
S("m", "normal", "それに、動画を見ただけでは、\n中のプログラムの動きまでは\nわからない、とも主張したの。", "art:474", label="映像だけではわからない？")
S("z", "think", "たしかに、勝手に\n作られた動画なのだ。", "art:303", label="勝手に作られた動画")
S("m", "normal", "7月、特許庁の答えは、\nこうだったわ。", "commons:PatentOfficeJapan1.jpg", label="特許庁の答え（7月）")
S("m", "normal", "著作権の侵害があるかどうかは、\n新しいかどうかの判断には\n関わらない。", "art:148", label="著作権は判断に関わらない", ans=True)
S("m", "normal", "ポケモンは、小動物の姿をした\nオブジェクト。サトシは、赤い帽子を\n身につけた少年の姿をしたオブジェクト。", "art:172", label="言いかえても判断は同じ",
  big="小動物のオブジェクト", bf="mincho")
S("m", "normal", "そう言いかえても、判断は同じ。\nそれで、出願は認められなかったの。", "art:395", label="出願は認められなかった")
S("m", "normal", "映像だけでは、プログラムの発明と\n認められない、という主張も、\n退けられたわ。", "art:599", label="その主張も退けられた")
S("z", "surprise", "ピカチュウが、\nオブジェクトになったのだ。", "art:26", label="ピカチュウも言いかえ")
S("m", "normal", "特許で問われるのは、その仕組みが、\nいつから世の中に知られていたか、\nなのよ。", "art:479", label="大事なのは、いつ見せたか")
S("m", "normal", "ちなみに、パルワールドは、\n2026年の7月10日に、ついに\n完成版の1.0が出たわ。", SS_("cd7b46028d10c21db8fc8217192094d309efcebc"), label="完成版（2026年7月）")
S("z", "think", "裁判の途中でも、\nゲームは完成したのだ。", "art:113", label="裁判の途中で完成")
S("z", "think", "これで、この出願は、\nもうだめなのだ？", "art:445", label="もうだめ？")
S("m", "normal", "まだよ。9月、任天堂は、\nこの判断に不服を申し立てたわ。", "art:248", label="不服の申し立て（9月）")
S("m", "normal", "それに、裁判で争っている3つの特許は、\nもう登録されていて、この判断で\n消えるわけではないの。", F_RIDE3, label="裁判の3つの特許は別")
S("m", "normal", "裁判所は、11月9日に見通しを\n示す予定と報じられていたけど、\n判決が出たという報道は、まだ無いわ。", "commons:Tokyo High Court Building02bs3200.jpg", label="判決の報道は、まだ無い")
S("z", "think", "どっちの言い分も、\nわかる気がするのだ。", "art:134", label="どっちの言い分もわかる")
S("m", "normal", "仕組みを考えた人を守るのも、\n似た遊びを作る自由を守るのも、\nどちらも大事な考え方だものね。", P_NIGHT, label="守りたいものは、どちらも大事")

# ---- まとめ ----
S("m", "think", "今日の話をまとめると、任天堂の\n出願が退けられた決め手は、\n13年前のファンの動画だった。", "art:255", label="今日のまとめ", sec="まとめ")
S("m", "normal", "ポケモンを好きな人が作った動画が、\n回り回って、ゲームの仕組みの\n争いに、顔を出したのね。", "art:133", label="ファンの動画が顔を出した")
S("z", "happy", "ボクも、動画を\n上げておくのだ。", "art:194", label="ボクも動画を上げる")
S("m", "normal", "何の動画？", "art:108", label="何の動画？")
S("z", "happy", "ボールを投げて、\nめたんを捕まえる動画なのだ。", "art:206", label="めたんを捕まえる")
S("m", "normal", "……それは、特許より先に、\nわたしが止めるわ。", "art:124", label="先に止める")
S("z", "normal", "今日の採掘はここまでなのだ。\nチャンネル登録も、よろしくなのだ。", "art:417", label="今日の採掘はここまで")
L.append({"type": "ed"})

SAY = {}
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
    "no": 28,
    "title": "パルワールドをめぐる任天堂の特許出願、退けた決め手はファンが作ったポケモンの動画だった。",
    "neta": "パルワールドをめぐる任天堂の特許と、ファンが作ったポケモンの動画（新規）",
    "thumb": {"file": "thumbnail.jpg", "layout": "v2", "pre": "任天堂の特許を止めたのは", "big": ["ファンの", "動画"], "hl": 1, "hl_color": "red",
              "fonts": ["potta", "mincho"], "pre_font": "maru", "pre_size": 58, "back": JPO1,
              "photo": F_NICE, "photo_label": "特許の図", "chara": None, "big_w": 600},
    "lines": L,
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(script, open(os.path.join(here, "script.json"), "w"), ensure_ascii=False, indent=1)
n = sum(len(l.get("t", "").replace("\n", "")) for l in L)
print(len(L), "行", n, "字")
from collections import Counter
c = Counter(l.get("img") for l in L if l.get("img"))
print("重なり", [k for k, v in c.items() if v > 1])
