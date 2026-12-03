import json, os
# 第023回 台本（強盗より、カビゴン。警官2人はクビになり、裁判でも負けた。）
# 2026-12-04 定期作業で作成。ネタ帳「強盗の応援要請を無視してカビゴンを追ったロサンゼルスの警察官2人が解雇された」（新しく足した）。
# SNS実験記録（採掘場の横動画）の追加の実験：12/1〜12/14公開分は「事件・裁判・禁止・処分」に関わる現実の出来事 → 処分（解雇）と裁判の話。
# 裏取り（2つ以上の情報源で照合したものだけを使う。判決文は courts.ca.gov の PDF を直接読んだ）：
#   2017年4月15日（土）、Southwest Division の foot beat、クレンショーとライマート・パーク：判決文、NPR/KPBS、LAist
#   忙しい土曜、殺人事件、メイシーズで211（強盗）、Davenport 警部がモールを見ていた、路地の車が逆へ：判決文、LAist、NPR
#   Gomez 巡査部長の呼び出しに返事がない、通信指令「No」：判決文、NPR、LAist
#   セブン-イレブンでの言い訳（公園の音楽）：判決文、NPR、LAist
#   車内の録画（DICVS）の会話「I don't want to be his help」「Aw, screw it」「Snorlax just popped up」「We got four minutes」
#     「Got 'em」「ultra-balled」「The guys are going to be so jealous」「I got you a new Pokémon today, dude」：判決文、NPR、LAist
#   約20分：判決文、NPR、CNN.co.jp
#   6つの訴えと、全員一致の解雇の勧め、本部長が解雇：判決文、NPR、LCW。解雇は2018年：CNN.co.jp、LA Times（The Star の転載）、Police1
#   言い分（social media event、advertised as a game、Pokémon tracker、this mythical creature）：判決文、NPR、Game*Spark
#   Special Order No. 45、Notice 13.5、刑法632条、POBRA、「preposterous」：判決文、Midpage、LCW
#   2022年1月7日、控訴裁判所 第2地区 第3部、B307412：判決文、Leagle、Midpage、ABC7
#   弁護士「The ends do not justify the means」：NPR、Criminal Legal News
#   2010年にサウスロサンゼルスのパトカー300台にカメラ：LAist 2010-07-14、ABC7
#   2023年10月に LAPD が車内の映像を公開：FOX 11、LA Times（The Star の転載）
#   第2世代のポケモンの追加は2017年2月：公式、Nintendo Life、Kotaku
#   カビゴンは珍しいポケモン：Bustle、Mic、AFP=時事
# 使っていないもの：通報の時刻5時45分（1つの出典だけ、判決文と合わない）、Board の「severe negative attitude」以外の報道だけの言葉、
#   勤続年数（出典で違う）、200ヤード（判決文に無い）、トゲチックが野生で出始めた日（確かめられない）、2人の名前（出さない）。
L = []
def S(w, face, t, img=None, **kw):
    d = {"w": w, "face": face, "t": t}
    if img: d["img"] = img
    d.update(kw); L.append(d)
def T(sub, t, sec=None, **kw):
    L.append({"type": "title", "sub": sub, "t": t, **({"sec": sec} if sec else {}), **kw})

# コモンズ（2026-12-04 に内蔵ブラウザで実在と中身を確かめた）
CAR = "commons:LAPD Crownvic patrol.jpg"
CAR2 = "commons:2011 Ford Crown Victoria PI - LAPD (Front-Left).jpg"
CAR_FOOT = "commons:2001 Ford Crown Victoria PI - LAPD, Panorama Mall Footbeat (Front-Right).jpg"
CARS_NIGHT = "commons:Lapd cars.jpg"
CAR_STREET = "commons:LAPD on MVA.jpg"
SUV = "commons:LAPD Ford Explorer.jpg"
INSIDE = "commons:Inside of a Cop Car (3241206987).jpg"
OFFICERS = "commons:LAPD Mission Hills.jpg"
BADGE = "commons:Badge of a Los Angeles Police Department officer.png"
HQ = "commons:New LAPD Headquarters 2012.jpg"
HQ2 = "commons:LAPD HQ Flags.jpg"
MALL = "commons:Baldwin Hills Crenshaw Plaza and neighborhood signage (close).jpg"
MALL_W = "commons:Baldwin Hills Crenshaw Plaza and neighborhood signage (wide).jpg"
CREN_AIR = "commons:Aerial view of Crenshaw Boulevard, Los Angeles County, California.jpg"
CREN = "commons:Crenshaw Boulevard.jpg"
CREN_SL = "commons:Crenshaw Slauson intersection.jpg"
LSIGN = "commons:Leimertparksign.jpg"
LPARK = "commons:Leimert Plaza Park 2026 March 03.jpg"
LLIFE = "commons:Documenting Life In Leimert Park (49539702868).jpg"
LMAP = "commons:Map of the Leimert Park neighborhood of Los Angeles California.jpg"
LMETRO = "commons:Leimert Park Metro 2022a.jpg"
SEVEN = "commons:711 at Maplewood and Western Los Angeles.jpg"
LAMAP = "commons:U.S. - Los Angeles Metropolitan Area location map.svg"
CAMAP = "commons:USA California location map.svg"
SKY = "commons:Los Angeles skyline from Griffith Observatory.jpg"
REAGAN = "commons:Ronald Reagan State Building, North Tower.jpg^commons:Ronald Reagan State Office Building.jpg"
MOSK = "commons:Stanley Mosk Courthouse.jpg"
COURTMAP = "commons:California Courts of Appeal district map.svg"
GAVEL = "commons:Courtroom One Gavel - Flickr - Joe Gratz.jpg"
TAPE = "commons:Police Line Curb Police Tape 3912300267 8c2b94756f o.jpg"
CITYHALL = "commons:Los Angeles City Hall, 2022.jpg"
GOPL = "commons:GER Oberhausen Centro PokemonGo 02.jpg"
GOPL2 = "commons:Pokémon Go players in Anchorage, Alaska.jpg"
GOPL3 = "commons:Pokemon GO players in México City.jpg"
GOPHONE = "commons:Pokemon Go (28446147981).jpg"
SNORLAX = "art:143"
TOGETIC = "art:176"
# 判決文（courts.ca.gov の PDF B307412 から段落を切り出した）
D_CAP = "doc_caption.png"
D_HELP = "doc_help.png"
D_SCREW = "doc_screwit.png"
D_SNOR = "doc_snorlax.png"
D_20 = "doc_20min.png"
D_TOGE = "doc_togetic.png"
D_BOARD = "doc_board.png"
D_PRE = "doc_preposterous.png"
D_NOTE = "doc_note3.png"
D_NOTICE = "doc_notice.png"
D_SO45 = "doc_special45.png"
TWO = "row:" + SNORLAX + "|カビゴン;" + TOGETIC + "|トゲチック"

# ---- コールドオープン ----
S("m", "normal", "2017年、ロサンゼルスの警察官2人が、\n強盗の応援に行かずに、\nカビゴンを追いかけたの。", SNORLAX,
  sec="ポケモン雑学採掘場", label="2017年4月　ロサンゼルス")
S("z", "shock", "警察官が、カビゴン！？\n仕事中に、なのだ！？", CAR, label="ロサンゼルス市警のパトカー")
S("m", "normal", "しかも、パトカーの中の会話は、\nカメラに全部、録られていたの。", INSIDE, label="パトカーの中のカメラ",
  say="しかも、パトカーの中の会話は、カメラに全部、とられていたの。")
S("m", "normal", "その会話は、のちに裁判所の判決文に、\nそのまま書き写されたわ。", D_SNOR, label="判決文の一節", ans=True,
  big="判決文に「Snorlax」", bf="mincho")
S("z", "surprise", "判決文に、\nカビゴンが出てくるのだ！？", D_SNOR, label="Snorlax＝カビゴン")
L.append({"type": "op", "w": "m", "t": "ポケモンの深い雑学を掘り出す、\nポケモン雑学採掘場。",
          "say": "ポケモンの深い雑学を掘り出す、ポケモン雑学さいくつじょう。"})

# ---- 導入 ----
S("z", "happy", "めたん、聞いてほしいのだ。\n昼休みに、ポケモンGOで\nレイドに行ってきたのだ。", GOPHONE, sec="導入　仕事中のポケモンGO",
  label="ポケモンGO")
S("m", "normal", "昼休みなら、いいじゃない。\n仕事中に遊んで、クビになった人もいるのよ。", GOPL, label="ポケモンGOのプレイヤー")
S("z", "surprise", "クビ！？\nそれは、どんな仕事の人なのだ？", GOPL, label="どんな仕事の人？")
S("m", "normal", "警察官よ。それも、\nアメリカのロサンゼルス市警。", BADGE, label="ロサンゼルス市警のバッジ")
S("m", "normal", "ロサンゼルス市警は、英語の頭文字で、\nLAPDと呼ばれる、大きな警察なの。", HQ, label="ロサンゼルス市警（LAPD）の本部",
  say="ロサンゼルス市警は、英語の頭文字で、エル・エー・ピー・ディーと呼ばれる、大きな警察なの。")
S("m", "normal", "2人はクビを取り消してほしいと、\n裁判を起こしたの。", GAVEL, label="クビの取り消しを求めて裁判へ")
S("z", "think", "ポケモンで遊んだだけで、\nクビは重すぎる、ってことなのだ？", GAVEL, label="重すぎる？")
S("m", "normal", "2人が裁判でいちばん争ったのは、\nもっと別のことなの。", CAR2, label="争ったのは別のこと")
S("m", "normal", "パトカーの中の録音を、\n使ってよかったのか、という点よ。", INSIDE, label="録音を使ってよかったのか")
T("本日の採掘", "カビゴンを追った警官は、なぜ裁判でも負けたのか？", font="mincho")

# ---- 第一層 ----
T("第一層", "土曜日のクレンショー", "第一層　強盗の通報", font="deco",
  x={"head": "2017年4月15日\nロサンゼルスのモールで\n強盗の通報があった",
     "img": [MALL], "bubble": "忙しい土曜日なのだ", "who": "z",
     "post": "2017年4月15日の土曜日、ロサンゼルス市警の南西署は、パトカーより通報のほうが多い忙しい日でした。夕方、クレンショーのモールのメイシーズで、複数の犯人による強盗の通報が入ります。近くの路地には、1台のパトカーが止まっていました。"})
S("m", "normal", "舞台は、アメリカの西の海岸、\nカリフォルニア州のロサンゼルス。", CAMAP, label="カリフォルニア州")
S("m", "normal", "その南のほうに、クレンショー通りという、\n大きな通りがあるの。", CREN_AIR, label="クレンショー通り（空から）")
S("m", "normal", "となりのライマート・パークは、\nロサンゼルスの黒人の文化の中心として\n知られる地区よ。", LSIGN, label="ライマート・パーク")
S("m", "normal", "駅前の広場は、\n人が集まる、町の真ん中よ。", LPARK, label="ライマート・パークの広場")
S("m", "normal", "2017年4月15日、土曜日。\n2人の警察官は、この地区の\n見回りの係だったわ。", OFFICERS, label="2017年4月15日（土）",
  kana="ニセンジュウナナ'ネン/シガツ/ジュウゴ'ニチ、ドヨ'オビ。フタリノ/ケエサ'ツカンワ、コノ/チ'クノ/ミマワリノ/カカリ/ダ'ッタワ")
S("m", "normal", "地域の人や、お店の人と顔をつないで、\n暮らしの困りごとに応える係なの。", LLIFE, label="地域とつながる見回りの係")
S("m", "normal", "係の名前は、フットビート。\n歩いて見回るという意味だけど、\n2人はパトカーで動いていたわ。", CAR_FOOT, label="フットビート係のパトカー（別の地区）")
S("m", "normal", "その日の南西署は、とても忙しかったの。\nすでに、殺人事件も起きていたわ。", TAPE, label="その日は殺人事件も")
S("m", "normal", "通報の数が、出せるパトカーの数より\n多いくらいだったのよ。", CARS_NIGHT, label="通報がパトカーより多い")
S("m", "normal", "夕方、無線に、強盗の通報が入るの。\n場所は、クレンショーのモールの、\nメイシーズ。", MALL, label="クレンショーのモールのメイシーズ")
S("m", "normal", "メイシーズは、アメリカの大きな百貨店よ。\n犯人は、複数だったわ。", MALL_W, label="百貨店メイシーズ")
S("m", "normal", "無線では、強盗のことを、211と呼ぶの。\nカリフォルニア州の刑法で、\n強盗を決めた条文の番号よ。", MALL, label="211＝強盗",
  big="211 強盗", bf="reggae",
  kana="ムセンデワ、ゴオトオノ/コトオ、ニイ/イチ/イチ'ト/ヨブノ。カリフォ'ルニアシュウノ/ケ'エホオデ、ゴオトオオ/キメタ/ジョオブンノ/バンゴオヨ")
S("m", "normal", "この通報を聞いたのが、南西署の\nパトロールを率いる、ダベンポート警部。", HQ2, label="南西署のパトロールの責任者")
S("m", "normal", "警部は、殺人事件の現場に\n向かうところだったわ。", CREN, label="殺人事件の現場へ向かう途中")
S("m", "normal", "ちょうどメイシーズが見える場所にいて、\n自分が現場に行く、と無線で伝えたの。", MALL, label="警部が現場へ向かう")
S("m", "normal", "そのとき、警部は、すぐ右の路地に、\n止まっているパトカーを見つけたの。", CAR, label="路地に止まっていたパトカー")
S("z", "happy", "近くに仲間がいるなら、\n心強いのだ。", CAR, label="近くに仲間が")
S("m", "normal", "でも、そのパトカーは、通報に答えない。\nそして、バックで路地を出て、\nモールと逆のほうへ曲がっていったわ。", CREN_SL, label="モールと逆のほうへ", ans=True)
S("z", "shock", "えっ、\n離れていったのだ！？", CREN_SL, label="離れていった")

# ---- 第二層 ----
T("第二層", "聞こえなかった？", "第二層　返事のない無線", font="maru",
  x={"head": "強盗の応援を求める無線に\n返事をしなかった2人は\n公園の音楽のせいにした",
     "img": [SEVEN], "bubble": "聞こえなかったのだ？", "who": "z",
     "post": "上司のゴメス巡査部長は、無線で2人にモールへの応援を求めましたが、返事はありませんでした。その夜、セブン-イレブンの駐車場で理由を聞くと、2人は「公園の音楽がうるさくて聞こえなかった」と答えます。次の日、巡査部長はパトカーの録画を見ることにしました。"})
S("m", "normal", "署にいた、ゴメス巡査部長も、\nこの騒ぎを、聞いていたの。", HQ, label="ゴメス巡査部長　2人の上司")
S("m", "normal", "巡査部長は、その日の\n2人の、直接の上司よ。", OFFICERS, label="2人の直接の上司")
S("m", "normal", "署の表示板を見ると、2人の車は、\nクレンショーの通りにいる、となっていたわ。", CREN, label="表示板では近くにいる")
S("m", "normal", "巡査部長は、無線で2人を呼んだの。\nモールに行って、警部を手伝ってくれ、って。", CAR_STREET, label="モールへ応援に行ってくれ")
S("z", "think", "それで、\n2人は行ったのだ？", CAR_STREET, label="2人は行った？")
S("m", "normal", "返事は、なかったわ。", CAR2, label="返事はなかった", ans=True)
S("m", "normal", "通信の係に、返事はあったか聞くと、\n答えは、ひとこと。ノー、だったそうよ。", CAR2, label="通信の係の答え「No」")
S("m", "normal", "代わりに、殺人事件の現場から、\n別のパトカーが、サイレンを鳴らして\nモールへ走ったわ。", CARS_NIGHT, label="別のパトカーがサイレンで向かった")
S("z", "sad", "遠くから来た車のほうが、\n先に行ったのだ。", CARS_NIGHT, label="遠くの車が先に")
S("m", "normal", "その夜、巡査部長は2人と、\nセブン-イレブンの駐車場で会ったの。", SEVEN, label="セブン-イレブンの駐車場（ロサンゼルス）")
S("m", "normal", "強盗の応援の無線、聞いたか、と聞くと、\n1人は聞いていない、もう1人は、\n警部が行ったのは聞いた、と答えたわ。", SEVEN, label="無線は聞いたか？")
S("m", "normal", "公園は、音楽がうるさかった。\n特に土曜日は、とね。", LPARK, label="「公園は音楽がうるさかった」")
S("z", "think", "週末の広場は、\nにぎやかって言ってたのだ。", LPARK, label="週末はにぎやか")
S("m", "normal", "巡査部長も、それには反論できなかったの。\n無線が聞こえる場所にいなさいと\n注意して、終わりにしたわ。", SEVEN, label="無線が聞こえる場所にいなさい")
S("m", "normal", "でも、巡査部長は引っかかっていたの。\n2人が場所を知らせた時刻が、\n警部とほぼ同じだったから。", CREN, label="場所を知らせた時刻が同じ")
S("m", "normal", "次の日、巡査部長は、2人のパトカーの\n録画を見ることにしたわ。", INSIDE, label="次の日　パトカーの録画を見る")
S("m", "normal", "ロサンゼルス市警は、2010年ごろから、\nサウスロサンゼルスのパトカー300台に、\n車内のカメラを付けていたの。", CAR2, label="2010年　300台に車内カメラ",
  kana="ロサンゼルスシ'ケエワ、ニセンジュウネンゴロカラ、サウスロサンゼルスノ/パトカア/サンビャクダ'イニ、シャナイノ/カ'メラオ/ツケテ/イタノ")
S("m", "normal", "前の道だけでなく、\n車の中の声も、録れるのよ。", INSIDE, label="車の中の声も録れる")
S("z", "surprise", "車の中の話も、\n全部、残るのだ！？", INSIDE, label="車の中の話も残る")

# ---- 第三層 ----
T("第三層", "カビゴンが出た", "第三層　録画に残っていた会話", font="potta",
  x={"head": "パトカーの録画に\n「カビゴンが出た」\nの声が残っていた",
     "img": [D_SNOR], "bubble": "判決文に書いてあるのだ", "who": "z",
     "post": "パトカーの録画には、強盗の無線を聞いた2人が「あの人の手伝いはしたくない」と話し、別の場所にいると知らせたうえで、モールから離れていく様子が残っていました。そして5分後、「カビゴンが出た」。そこから約20分、2人はカビゴンとトゲチックを追いかけます。会話は判決文にそのまま書かれています。"})
S("m", "normal", "録画には、2人が無線を聞いて、\n話し合う声が、残っていたの。", D_HELP, label="判決文　録画でわかったこと")
S("m", "normal", "1人が、いまいる場所を、\nクレンショーの通りと伝えようか、\nモールのそばの角と伝えようか、と聞くの。", D_HELP, label="どこにいると伝える？")
S("m", "normal", "そして、少し笑ってから、\n警部のことを、こう言ったわ。", D_HELP, label="笑ってから")
S("m", "normal", "あの人の手伝いは、したくない。", D_HELP, label="判決文の引用",
  big="あの人の手伝いは したくない", bf="mincho", ans=True)
S("z", "shock", "わざと、\n行かなかったのだ！？", D_HELP, label="わざと行かなかった")
S("m", "normal", "2人は、モールのそばではなく、\n通りにいると、無線で知らせたの。\nそして、モールから離れたわ。", D_HELP, label="通りにいると知らせて離れた")
S("m", "normal", "そのあと、通信の係から\n2回目の呼び出しが来たとき。", D_SCREW, label="2回目の呼び出し")
S("m", "normal", "1人が、メッセージがあるか聞こうかと\n言うと、相方は、\n無線を聞いてないと思われたくない、と答えたの。", D_SCREW, label="聞いてないと思われたくない")
S("m", "normal", "最初の1人の答えは、こうよ。\nああ、もういいや。", D_SCREW, label="判決文　Aw, screw it.",
  big="ああ、もういいや。", bf="fude")
S("z", "sad", "無線に、\n返事しなかったのだ。", D_SCREW, label="返事はしなかった")
S("m", "normal", "それから、5分後。夕方の6時9分ごろ。\nこんな声が、録られていたの。", D_SNOR, label="5分後　午後6時9分ごろ",
  kana="ソレカラ、ゴフンゴ。ユウガタノ/ロ'クジ/キュ'ウフンゴロ。コンナ/コ'エガ、トラレテ/イタノ")
S("m", "normal", "カビゴンが出た。\n46丁目と、ライマート通りの角。", SNORLAX, label="判決文「Snorlax just popped up」", ans=True,
  big="カビゴンが出た", bf="potta",
  kana="カビ'ゴンガ/デ'タ。ヨンジュウロクチョ'オメト、ライマアトドオリノ/カド")
S("z", "shock", "カビゴン！？\n強盗の、5分後になのだ！？", SNORLAX, label="強盗の5分後に")
S("m", "normal", "もう1人は、すぐに道順を考えたわ。\nこの通りを下って、クレンショーに上がれば、\nたどり着ける、ってね。", D_SNOR, label="すぐに道順を考えた")
S("m", "normal", "そして相方が、あと4分しかない。", D_SNOR, label="判決文「We got four minutes.」",
  big="あと4分", bf="reggae", kana="ソシテ/アイカタガ、ア'ト/ヨ'ンプンシカ/ナ'イ")
S("z", "think", "4分って、\n何の時間なのだ？", SNORLAX, label="4分って何？")
S("m", "normal", "ポケモンGOの野生のポケモンは、\n決まった時間がたつと、消えてしまうの。\n消えるまで、残り4分ということね。", GOPHONE, label="野生のポケモンは時間で消える")
S("z", "happy", "わかるのだ。\n珍しいポケモンが出たら、\nみんな走るのだ。", GOPL2, label="珍しいポケモンが出たら")
S("m", "normal", "当時のポケモンGOでは、カビゴンは、\n珍しいポケモンとして知られていたわ。", SNORLAX, label="珍しかったカビゴン")
S("m", "normal", "カビゴンに向かう途中で、\nもう1匹、知らせが来るの。", D_20, label="向かう途中でもう1匹")
S("m", "normal", "トゲチックが出た。\nクレンショー通りの、50丁目のすぐ南。", TOGETIC, label="トゲチック（金銀のポケモン）",
  kana="トゲ'チックガ/デ'タ。クレンショオドオリノ、ゴジュッチョ'オメノ/ス'グ/ミナミ")
S("m", "normal", "金銀のポケモンが、ポケモンGOに\nたくさん加わったのは、2017年2月。\n事件の、2か月前よ。", TWO, label="2017年2月　金銀のポケモンが追加",
  kana="キ'ンギンノ/ポケモンガ、ポケモンゴ'オニ/タクサン/クワワ'ッタノワ、ニセンジュウナナ'ネン/ニガツ。ジ'ケンノ、ニカゲツ'マエヨ")
S("z", "happy", "出たばかりの\nポケモンなのだ。", TOGETIC, label="出たばかり")
S("m", "normal", "カビゴンを捕まえると、\n捕まえた、と声を上げて、\nトゲチックのほうへ向かったの。", D_TOGE, label="判決文「Got 'em」")
S("m", "normal", "1人が、逃げるな、逃げるな。\nもう1人は、ハイパーボールで捕まえた。", D_TOGE, label="判決文「ultra-balled」")
S("m", "normal", "こいつ、めちゃくちゃ暴れる。\n……やっと捕まえた。", TOGETIC, label="判決文「fighting the crap out of me」")
S("z", "think", "トゲチックは、\nなかなか捕まらないのだ。", TOGETIC, label="なかなか捕まらない")
S("m", "normal", "そして、こう言ったの。\nみんな、うらやましがるぞ。", D_TOGE, label="判決文「so jealous」", ans=True,
  big="みんな、 うらやましがるぞ", bf="magic")
S("m", "normal", "帰り道には、今日は新しいポケモンを\n取ってやったぜ、とまで言っていたわ。", D_TOGE, label="判決文「I got you a new Pokémon today」")
S("m", "normal", "ポケモンを追っていたのは、\nおよそ20分。", D_20, label="判決文　およそ20分",
  big="およそ20分", bf="reggae")
S("z", "sad", "強盗の通報の、\nすぐあとの20分なのだ。", MALL, label="強盗のすぐあとの20分")
S("m", "normal", "判決文の注には、カビゴンは\nいねむりポケモン、と説明まで書いてあるの。", D_NOTE, label="判決文の注「the Sleeping Pokémon」")
S("z", "surprise", "裁判所が、\nカビゴンの分類を書いたのだ。", SNORLAX, label="カビゴン　いねむりポケモン")

# ---- 第四層 ----
T("第四層", "ゲームではない", "第四層　2人の言い分と処分", font="reggae",
  x={"head": "警官2人の言い分\n「ポケモンGOはゲームではなく\nソーシャルメディアのイベント」",
     "img": [D_BOARD], "bubble": "苦しいのだ", "who": "z",
     "post": "懲戒の審査会で、2人はポケモンGOで遊んでいたことを否定しました。「ゲームではなくソーシャルメディアのイベント」「ゲームとして宣伝されていない」「出現を知らせるアプリを見ていただけ」。審査会は全員一致で解雇を勧め、2人は2018年に解雇されました。"})
S("m", "normal", "巡査部長は、上に報告して、\n刑事が、調べることになったの。", OFFICERS, label="刑事による調べ")
S("m", "normal", "刑事は、録画を何度も聞いて、\n2人がゲームをしていたことにも、気づいたわ。", INSIDE, label="録画を何度も聞いた")
S("m", "normal", "でも、2人は、ゲームはしていない、\nポケモンGOの話をしていただけ、と答えたの。", GOPL3, label="ゲームはしていない")
S("m", "normal", "ロサンゼルス市警には、ボード・オブ・ライツ\nという、懲戒の審査会があるの。\n警察官のクビを決める、話し合いの場よ。", HQ2, label="懲戒の審査会")
S("m", "normal", "2人が問われたのは、6つ。\n強盗の通報に行かなかったこと、\n無線に答えなかったこと。", D_BOARD, label="問われた6つのこと")
S("m", "normal", "巡査部長に、まぎらわしいことを言ったこと、\n刑事にうそを言ったこと、\nパトカーでポケモンGOをしたこと、などよ。", D_BOARD, label="うそ、ポケモンGO　など")
S("z", "think", "2人は、\nどう言い訳したのだ？", D_BOARD, label="どう言い訳した？")
S("m", "normal", "応援に行かなかったのは、判断の誤り。\n受け持ちの区域を、出てはいけない\nと思ったから、と言ったわ。", MALL_W, label="受け持ちの区域を出られない？")
S("z", "think", "でも、カビゴンを追って、\n区域の外に出ているのだ。", LMAP, label="ライマート・パークの地図")
S("m", "normal", "それも認めたの。区域を出たのは、\n見回りの追加と、この伝説の生き物を\n追いかけるため、だって。", SNORLAX, label="「この伝説の生き物を追うため」")
S("z", "surprise", "カビゴンが、\n伝説の生き物なのだ！？", SNORLAX, label="伝説の生き物？")
S("m", "normal", "ゲームのことは、こう言ったの。\nポケモンGOは、ゲームではなく、\nソーシャルメディアのイベントだ。", GOPL, label="「ソーシャルメディアのイベント」",
  big="ゲームではなく イベント", bf="mincho")
S("m", "normal", "もう1人は、ゲームとして\n宣伝されていないから、\nゲームだとは思っていない、とね。", GOPHONE, label="「ゲームとして宣伝されていない」")
S("z", "sad", "ポケモンGOは、どう見ても\nゲームなのだ……。", GOPHONE, label="どう見てもゲーム")
S("m", "normal", "「捕まえた」は、アプリで画像を撮ったこと。\n「暴れる」は、写真を撮るときに\nたまにポケモンが暴れること、だって。", TOGETIC, label="「写真を撮るとき暴れる」",
  say="つかまえたというのは、アプリで画像を撮ったこと。あばれるというのは、写真を撮るときに、たまにポケモンが暴れること、だって。")
S("m", "normal", "審査会の判断は、全員一致。\n6つのうち、5つで、2人の非を認めたわ。", D_BOARD, label="判決文　審査会は全員一致")
S("m", "normal", "審査会は、2人の言葉を、\n不誠実で、人をあざむくもの、と書いたの。", D_BOARD, label="「不誠実で人をあざむく」")
S("m", "normal", "勤務中のゲームは、市民の信頼を裏切る、\n恥ずかしい行い、とまで言われたわ。", D_BOARD, label="「市民の信頼を裏切る」")
S("m", "normal", "審査会は、クビを勧めて、\n本部長がそれを受け入れたの。\n2人は、2018年に解雇されたわ。", HQ, label="2018年　解雇", ans=True,
  big="2018年 解雇", bf="mincho",
  kana="シ'ンサカイワ、ク'ビオ/ススメテ、ホンブ'チョオガ/ソレオ/ウケイレタノ。フタリワ、ニセンジュウハチ'ネンニ/カイコ/サレタワ")

# ---- 最深層 ----
T("最深層", "録音はプライバシーか", "最深層　車内の録音は使えるのか", font="train",
  x={"head": "クビになった警官2人\n「車内の録音は私的な会話」\nと訴えて控訴審でも負けた",
     "img": [D_PRE], "bubble": "ばかげている、なのだ", "who": "z",
     "post": "2人は「車内のカメラは犯罪の記録のための道具で、職員同士の私的な会話を見張るためではない」という市警の決まりを持ち出し、解雇の取り消しを求めました。2022年1月7日、カリフォルニア州の控訴裁判所は「重大な非行の証拠を、たまたま録れたからといって無視しろというのはばかげている」と退けました。"})
S("m", "normal", "2人は、解雇の取り消しを求めて、\n裁判所に訴えたの。", MOSK, label="ロサンゼルス郡の上級裁判所（本庁舎）")
S("z", "think", "あの録画が\nある以上、勝てないのだ。", INSIDE, label="録画がある以上")
S("m", "normal", "だから2人は、録画そのものを、\n使ってはいけない、と言ったの。", INSIDE, label="録画を使ってはいけない？")
S("m", "normal", "車内のカメラを入れたとき、\n市警は、決まりにこう書いていたわ。", D_SO45, label="カメラを入れたときの決まり")
S("m", "normal", "カメラは、犯罪を記録するための道具。\n職員どうしの、私的な会話を\n見張るためのものではない。", INSIDE, label="特別命令45号",
  big="私的な会話を 見張るためではない", bf="mincho")
S("z", "surprise", "それなら、2人の\n言う通りな気もするのだ。", INSIDE, label="2人の言う通り？")
S("m", "normal", "でも、その6年後に、市警は\nもう1つ、決まりを出していたの。", HQ2, label="6年後の新しい決まり")
S("m", "normal", "たまたま録れた、私的な会話でも、\n犯罪や、ひどい非行の証拠になるなら、\n使ってよい、ってね。", D_NOTICE, label="ひどい非行の証拠なら使える")
S("m", "normal", "2人は、カリフォルニア州の刑法の、\n盗み聞きの禁止にも反する、と訴えたわ。", CAMAP, label="刑法の盗み聞きの禁止")
S("m", "normal", "それに、セブン-イレブンでの話は、\n弁護する人を呼べない取り調べだった、とも。", SEVEN, label="弁護する人のいない取り調べ？")
S("m", "normal", "まず、ロサンゼルスの裁判所が、\n訴えを退けたの。", MOSK, label="1つめの裁判所は退けた")
S("m", "normal", "2人は、さらに上の、\nカリフォルニア州の控訴裁判所に訴えたわ。", COURTMAP, label="カリフォルニア州の控訴裁判所の地区")
S("m", "normal", "判決は、2022年1月7日。\n事件から、5年近くたっていたわ。", D_CAP, label="判決文の表紙　2022年1月7日",
  kana="ハンケツワ、ニセンニジュウニ'ネン/イチガツ/ナノカ。ジ'ケンカラ、ゴネンチカク/タ'ッテ/イタワ")
S("m", "normal", "答えは、解雇はそのまま。\n2人の負けよ。", D_CAP, label="控訴棄却　解雇はそのまま", ans=True,
  big="解雇は そのまま", bf="fude")
S("m", "normal", "裁判所は、こう書いたわ。", D_PRE, label="判決文の一節")
S("m", "normal", "ひどい非行の証拠を、たまたま録れたから\nというだけで、見なかったことにしろというのは、\nばかげている。", D_PRE, label="判決文「preposterous」",
  big="ばかげている", bf="mincho")
S("z", "think", "録画のおかげで、\n本当のことがわかったのだ。", INSIDE, label="録画でわかった本当のこと")
S("m", "normal", "盗み聞きの話は、あとから出したので\n認められなかったの。刑法が禁じるのは、\nわざと盗み聞きすること、とも書いたわ。", REAGAN, label="控訴裁判所がある州の庁舎")
S("m", "normal", "セブン-イレブンでの話も、\nふつうの上司の注意で、\n取り調べではない、と判断したの。", SEVEN, label="ふつうの上司の注意")
S("m", "normal", "2人の弁護士は、目的が正しくても、\n手段は正当化されない、と残念がったわ。", GAVEL, label="弁護士「目的は手段を正当化しない」")
S("z", "think", "録られる側の気持ちも、\nちょっとだけ、わかるのだ。", INSIDE, label="録られる側の気持ち",
  say="とられる側の気持ちも、ちょっとだけ、わかるのだ。")
S("m", "normal", "そこは、大事な問いよね。\nだから裁判所も、私的な会話を見張らないという\n決まり自体は、否定していないの。", D_SO45, label="私的な会話を見張らない決まり")
S("m", "normal", "2023年10月、ロサンゼルス市警は、\nこの日の車内の映像を、公開したわ。", CAR, label="2023年10月　映像を公開",
  kana="ニセンニジュウサ'ンネン/ジュウガツ、ロサンゼルスシ'ケエワ、コノ/ヒ'ノ/シャナイノ/エ'エゾオオ、コオカイ/シ'タワ")

# ---- まとめ ----
S("m", "think", "今日の答え。2人が負けたのは、\nポケモンで遊んだから、だけではないの。", TWO, label="今日の答え", sec="まとめ")
S("m", "normal", "応援に行かないと決めて、\nいる場所をごまかして、うそをついた。\nそれが全部、録音に残っていたからよ。", D_HELP, label="全部、録音に残っていた")
S("z", "think", "カビゴンは捕まえたけど、\n仕事は、なくしたのだ。", SNORLAX, label="カビゴンは捕まえた")
S("m", "normal", "強盗の現場には、\nほかのパトカーが向かったわ。", CARS_NIGHT, label="現場にはほかのパトカーが")
S("z", "happy", "ボクは、ポケモンGOは、\n昼休みだけにするのだ。", GOPHONE, label="ポケモンGOは昼休みに")
S("m", "normal", "それがいいわ。\nカビゴンは、逃げても、また出るもの。", SNORLAX, label="カビゴンはまた出る")
S("z", "normal", "今日の採掘はここまでなのだ。\nチャンネル登録も、よろしくなのだ。", LPARK, label="ライマート・パークの広場")
L.append({"type": "ed"})

script = {
    "no": 23,
    "title": "強盗より、カビゴン。警官2人はクビになり、裁判でも負けた。",
    "neta": "強盗の応援要請を無視してカビゴンを追ったロサンゼルスの警察官2人が解雇された",
    "thumb": {"layout": "v2", "pre": "ロサンゼルス市警の2人", "big": ["強盗より", "カビゴン"], "hl": 1, "hl_color": "yellow",
              "fonts": ["mincho", "potta"], "pre_font": "maru", "pre_size": 62, "back": CARS_NIGHT,
              "photo": CAR, "photo_label": "ロサンゼルス市警のパトカー", "chara": None,
              "sticker": {"img": "art:143", "h": 300, "x": 470, "y": 400}, "big_w": 640},
    "lines": L,
}
BIGPHOTO = {D_SNOR: CAR, D_HELP: CAR_STREET, D_SCREW: CAR2, D_TOGE: TOGETIC, D_20: CREN_AIR, D_CAP: REAGAN, D_PRE: GAVEL}
for l in L:   # 大きい一言は文字の画像（判決文）に重ねると読めないので、写真の行にする（第008回・第012回の教訓）
    if l.get("big") and l.get("img") in BIGPHOTO: l["img"] = BIGPHOTO[l["img"]]
    if "セブン-イレブン" in l.get("t", "") and "say" not in l:   # 「-」で「セブン、イレブン」に割れたので読みは続けて書く
        l["say"] = l["t"].replace("\n", "").replace("セブン-イレブン", "セブンイレブン")
here = os.path.dirname(os.path.abspath(__file__))
json.dump(script, open(os.path.join(here, "script.json"), "w"), ensure_ascii=False, indent=1)
n = sum(len(l.get("t", "").replace("\n", "")) for l in L)
print("行数", len(L), "字幕の字数", n)
