import json, os
# 第020回 台本（ニューヨーク州は、仮釈放中の性犯罪者にポケモンGOを禁じた。）
# 2026-12-01 定期作業で作成。ネタ帳「ニューヨーク州では仮釈放中の性犯罪者はポケモンGO禁止」。
# 裏取り（2つ以上の情報源で照合したものだけを使う）：
#   インディアナ州グリーンフィールドの件（2016年7月13日、郡庁舎の芝生、16歳の少年、保護観察中、子どもとの接触とネットの禁止）：
#     AP（Washington Times）、WRTV、Greenfield Daily Reporter
#   上院の調査（2016年7月29日、クライン議員とサビーノ議員、市内のレベル2・3の100件、57・59・73）：
#     州上院の報告書（PDFを直接確認）、州上院のプレスリリース、DNAinfo、New York Daily News
#   ルアーの値段（100ポケコイン、19.99ドルで28個）：州上院の報告書（PDF）。値段の表は報告書の画像で見せる
#   2016年8月1日の知事の指示（DOCCS の仮釈放の条件、ネットにつながるゲームすべて）：知事の手紙（PDFを直接確認）、TIME、CBS、NPR
#   対象は約3000人：NPR、CBS
#   手紙の中身（DCJS が登録の情報を渡す、ルアーの悪用、アップルとグーグル、20社を超えるSNSに毎週名簿）：知事の手紙（PDF）、NPR
#   法案 S2651（ゲームの目的地を住所の100フィート以内に置くことを禁じる）：州上院の法案ページ（直接確認。上院を通り、下院の委員会で止まった）、クライン議員の発表
#   Packingham v. North Carolina（2017年6月19日、8対0、ケネディ判事、SNSは現代の広場、1000人以上が起訴、交通裁判所の投稿）：
#     判決文（PDFを直接確認）、コーネル大学LII、SCOTUSblog
#   監督中の人への制限は別（UNC School of Government の解説、連邦第11巡回区控訴裁判所、ウィスコンシン州控訴裁判所）
#   ミルウォーキー郡の条例（2017年2月可決、郡の公園でARゲームに許可、レイクパーク）と Candy Lab の訴訟（2017年7月20日の差し止め、
#     ゲームは表現、基準がない）、和解（弁護士費用8万3000ドル）：命令文、Courthouse News、Engadget、FOX6
# 使っていないもの（1つの出典だけ、または見つからなかったもの）：ニアンティックと州の合意（見つからなかった）、ほかの州の禁止（見つからなかった）、
#   EFF と NYCLU の批判と7%の数字、グリーンフィールドの男の年齢と刑期、ナッソー郡の調査の数字、罰金と拘禁の額。
# 報告書の住所が写ったページ（13〜15ページ）は使わない。
L = []
def S(w, face, t, img=None, **kw):
    d = {"w": w, "face": face, "t": t}
    if img: d["img"] = img
    d.update(kw); L.append(d)
def T(sub, t, sec=None, **kw):
    L.append({"type": "title", "sub": sub, "t": t, **({"sec": sec} if sec else {}), **kw})

# 画像（コモンズのファイル名は 2026-12-01 に内蔵ブラウザで実在と中身を確かめた）
REPORT = "doc_report.png"              # 州上院の報告書の表紙（2016年7月）
NYMAP = "doc_map.png"                  # 報告書のニューヨークのポケストップの地図
LUREDOC = "doc_lure.png"               # 報告書のルアーの説明と値段の表
PIE = "doc_pie57.png"                  # 報告書の「57」の円グラフ
LETTER = "doc_letter.png"              # 知事の手紙（2016年8月1日）
PAROLE = "doc_letter_parole.png"       # 手紙の仮釈放の条件の段落
PACK = "doc_packingham.png"            # 最高裁の判決文の1ページ目
CUOMO = "commons:Andrew Cuomo 2017.jpg"
CAPITOL = "commons:New York State Capitol building, full.jpg"
CHAMBER = "commons:Senate Chamber at New York State Capitol, Albany.jpg"
KLEIN = "commons:Senator Jeff Klein.jpg"
SAVINO = "commons:(03-14-19) NY State Senator Diane Savino during Senate Session at the NY State Capitol, Albany NY (cropped).jpg"
SCOTUS = "commons:US Supreme Court.JPG"
KENNEDY = "commons:Anthony Kennedy official SCOTUS portrait crop.jpg"
JUSTICES = "commons:Supreme Court of the United States - Roberts Court 2017.jpg"
LAKE = "commons:Lake Park, Milwaukee (October 2023) 13.jpg"
LAKE_BENCH = "commons:Lake Park, Milwaukee (October 2023) 06.jpg"
LION = "commons:Lion Bridge in Lake Park, Milwaukee.jpg"
MKE_COURT = "commons:Federal Building and US Courthouse Milwaukee.jpg"
MKE = "commons:Milwaukee June 2022 23 (skyline).jpg"
HANCOCK = "commons:Hancock County Courthouse in Greenfield.jpg"
HANCOCK2 = "commons:Hancock County Courthouse in Greenfield, western front.jpg"
GREENFIELD = "commons:Hancock County Indiana Incorporated and Unincorporated areas Greenfield Highlighted 1829520.svg"
PLAYER = "commons:Pokemon Go (28446147981).jpg"
CENTRAL = "commons:Pokémon Go Players in Central Park (28355534986).jpg"
STOP = "commons:Pokestop bern 1.jpg"
STOP_SIGN = "commons:Berliner Stadtbibliothek Pokestop (28822923555).jpg"
LURE = "commons:Triple Lure Pokemon Go at Lustgarten (28792147036).jpg"
ANKLE = "commons:Ankle monitor for electronic tagging.jpg"
DOCCS = "commons:New York State Department of Corrections and Community Supervision seal.png"
BRONX = "commons:Bronx - buildings on Hughes Ave facing Ciccarone Park.jpg"
BROWN = "commons:Park Slope Brownstone (48291928226).jpg"
BOROUGHS = "commons:5 Boroughs Labels New York City Map.png"
NC = "commons:North Carolina State Capitol, Raleigh.jpg"
CARDS = "commons:Dealer button chip & playing cards.JPG"
HANKE = "commons:John Hanke by Gage Skidmore.jpg"
ALBANY = "commons:Albany, New York skyline (34694098623).jpg"
MAP_NY = "commons:Map of USA NY.svg"
MAP_WI = "commons:Map of USA WI.svg"
MAP_IN = "commons:Map of USA IN.svg"
MAP_NC = "commons:Map of USA NC.svg"
GO = "wiki:en:Pokémon Go"
FB = "wiki:en:Facebook^" + PLAYER
STEPS = "row:" + CHAMBER + "|7月29日　上院の調査>" + CUOMO + "|8月1日　知事の指示>" + LETTER + "|同じ日　会社への手紙"
TWO = "row:" + ANKLE + "|仮釈放中（監督の途中）;" + NC + "|刑期を終えた人"

# ---- コールドオープン ----
S("m", "normal", "2016年の夏。ニューヨークの議員の事務所が、\n100軒の家の前で、ポケモンGOを起動したの。", BOROUGHS,
  sec="ポケモン雑学採掘場", label="ニューヨーク市（2016年7月）")
S("z", "think", "100軒の家の前で？\nポケモンは出たのだ？", PLAYER, label="家の前でポケモンGO")
S("m", "normal", "100軒のうち、57軒の前で、\nポケモンが出たわ。", PIE, label="州上院の報告書（2016年7月）")
S("z", "normal", "それなら、\nふつうのことなのだ。", PIE, label="100軒中57軒")
S("m", "normal", "その100軒は、全部、\n性犯罪者の家だったの。", REPORT, label="性犯罪者の家100軒",
  big="全部、性犯罪者の家", bf="mincho", ans=True)
S("z", "shock", "な、なんでそんな家を\n選んで調べたのだ！？", REPORT, label="なぜ調べた？")
L.append({"type": "op", "w": "m", "t": "ポケモンの深い雑学を掘り出す、\nポケモン雑学採掘場。",
          "say": "ポケモンの深い雑学を掘り出す、ポケモン雑学さいくつじょう。"})

# ---- 導入 ----
S("z", "happy", "坑道の入り口に、ポケストップが\nあったら、毎日回せて便利なのだ。", STOP_SIGN, sec="導入　ポケストップの場所", label="ポケストップ")
S("m", "normal", "ポケストップの場所は、\nゲームの会社が決めるものね。", STOP, label="ポケストップの場所")
S("m", "normal", "でも、その場所を、\n州の議会が本気で調べたことがあるの。", CAPITOL, label="ニューヨーク州の議会")
S("z", "think", "さっきの、\n100軒の家の話なのだ？", CAPITOL, label="100軒の家")
S("m", "normal", "そう。その調べから3日後、\n州の知事が、ある命令を出したの。", CUOMO, label="3日後の命令")
S("m", "normal", "仮釈放中の性犯罪者は、\nポケモンGOをしてはいけない。", PAROLE, label="仮釈放中はポケモンGO禁止", ans=True)
S("z", "surprise", "ゲームが、名指しで\n禁止されたのだ！？", PAROLE, label="名指しの禁止")
S("m", "normal", "今日は、この禁止がどうして生まれて、\nどこまで許されるのかを掘るわ。", REPORT, label="禁止はどこまで許される？")
S("m", "normal", "暗い題材だから、\n今日は、ふざけないで行くわね。", REPORT, label="今日の題材")
S("z", "normal", "わかったのだ。\nまじめに聞くのだ。", REPORT, label="まじめに")
T("本日の採掘", "ポケモンGOは、なぜ性犯罪者に禁じられた？", font="mincho")

# ---- 第一層 ----
T("第一層", "郡庁舎の芝生", "第一層　郡庁舎の芝生で見つかった男", font="maru",
  x={"head": "配信の1週間後\nポケモンGOをする男を\n保護観察官が見つけた",
     "img": [HANCOCK], "bubble": "庁舎の目の前なのだ", "who": "z",
     "post": "2016年7月13日、アメリカのインディアナ州。郡庁舎の芝生で、16歳の少年とポケモンGOをしていた男を、保護観察官が見つけました。男は子どもへの性犯罪で有罪になり、子どもとの接触とネットを禁じられた保護観察中でした。ゲームの人気は、こんな場面も生みました。あなたは、この話を知っていましたか？"})
S("m", "normal", "ポケモンGOが、アメリカで出たのは、\n2016年の7月6日。", CENTRAL, label="ポケモンGO（2016年7月）")
S("m", "normal", "公園や町に、スマホを持った人が\nあふれたわね。", CENTRAL, label="セントラルパーク（ニューヨーク）")
S("z", "happy", "知らない人どうしが、\n同じ場所に集まるゲームなのだ。", CENTRAL, label="知らない人どうしが集まる")
S("m", "normal", "そこが、楽しいところでもあり、\n心配されたところでもあるの。", PLAYER, label="楽しさと心配")
S("m", "normal", "配信から1週間。7月13日に、\nインディアナ州で、ある男が見つかったわ。", MAP_IN, label="インディアナ州（中西部）")
S("m", "normal", "場所は、州都インディアナポリスの東、\nグリーンフィールドという町。", GREENFIELD, label="グリーンフィールドの町")
S("m", "normal", "郡庁舎の前の芝生で、\nポケモンGOをしていたの。", HANCOCK, label="ハンコック郡庁舎")
S("z", "think", "芝生でポケモンGOなら、\nどこにでもいる人なのだ。", HANCOCK, label="芝生でポケモンGO")
S("m", "normal", "一緒にいたのは、\n16歳の少年だった。", HANCOCK2, label="一緒にいたのは16歳の少年")
S("m", "normal", "そして男は、子どもへの性犯罪で\n有罪になったばかりだったの。", HANCOCK2, label="子どもへの性犯罪で有罪", ans=True)
S("z", "surprise", "それは、\n話が変わってくるのだ。", HANCOCK2, label="話が変わる")
S("m", "normal", "男は、保護観察という、刑務所の外で\n監督を受ける立場だったわ。", ANKLE, label="保護観察（刑務所の外で監督）")
S("m", "normal", "条件は、子どもと接触しないこと。\nそして、ネットを使わないこと。", ANKLE, label="子どもとネットに近づかない")
S("m", "normal", "見つけたのは、庁舎のそばを通りかかった、\n保護観察官よ。", HANCOCK, label="保護観察官が見つけた")
S("m", "normal", "男は、条件を破ったとして、\nその場で身柄を押さえられたの。", HANCOCK, label="条件を破った")
S("z", "think", "ゲームが悪いわけじゃないけど、\nこわい組み合わせなのだ。", PLAYER, label="ゲームと、こわい組み合わせ")
S("m", "normal", "このニュースは、AP通信で\nアメリカじゅうに流れたわ。", CENTRAL, label="AP通信で全国に")
S("m", "normal", "そして、ニューヨーク州の議員たちが、\n動き出したの。", CAPITOL, label="ニューヨーク州の議員が動く")

# ---- 第二層 ----
T("第二層", "100軒の調査", "第二層　100軒中57軒の前にポケモン", font="reggae",
  x={"head": "性犯罪者の家100軒\n57軒の前に\nポケモンが出た",
     "img": [PIE], "bubble": "57軒なのだ", "who": "z",
     "post": "2016年7月、ニューヨーク州の上院議員の事務所が、市内の性犯罪者の家100軒を回り、家の前でポケモンGOを起動しました。57軒の前でポケモンが出て、59軒の半ブロック以内にポケストップかジムがありました。この調べが、州の禁止につながります。あなたの家の前には、何がありますか？"})
S("m", "normal", "調べたのは、州の上院議員の\nジェフ・クラインの事務所。", KLEIN, label="ジェフ・クライン（州上院議員）",
  kana="シラベ'タノワ、シュ'ウノ/ジョオインギ'インノ、ジェ'フ/ク'ラインノ/ジム'ショ")
S("m", "normal", "スタテンアイランドなどが地元の、\nダイアン・サビーノ議員も一緒よ。", SAVINO, label="ダイアン・サビーノ（州上院議員）")
S("z", "think", "上院って、\n国の議会なのだ？", CHAMBER, label="上院とは？")
S("m", "normal", "ここでは、州の議会の上院よ。\nアメリカは、州ごとに議会があるの。", CHAMBER, label="ニューヨーク州の上院")
S("m", "normal", "事務所の人たちは、ニューヨーク市の\n5つの区を回ったわ。", BOROUGHS, label="ニューヨーク市の5つの区")
S("m", "normal", "選んだのは、登録された性犯罪者の\n住所100軒。", BOROUGHS, label="登録された性犯罪者の住所100軒")
S("z", "think", "性犯罪者の住所って、\nわかるものなのだ？", BRONX, label="住所はわかる？")
S("m", "normal", "アメリカでは、性犯罪者は州に住所を\n登録して、それが公開されることが多いの。", BRONX, label="住所を登録して公開")
S("m", "normal", "ニューヨーク州では、また罪を犯す危険の\n高さで、レベル1から3に分けているわ。", BRONX, label="危険の高さでレベル1〜3")
S("m", "normal", "調べたのは、レベル2と3で、\n子どもへの罪で有罪になった人たちよ。", BROWN, label="レベル2と3、子どもへの罪")
S("m", "normal", "その家の前で、\nポケモンGOを起動した。", BROWN, label="家の前で起動")
S("m", "normal", "結果は、57軒の前で、\nポケモンが出たわ。", PIE, label="57軒の前でポケモンが出た", ans=True)
S("m", "normal", "マンハッタンが18軒、クイーンズが11軒、\nブロンクスとブルックリンが10軒ずつ。", PIE, label="区ごとの数", mark=[0.42, 0.79, 0.08])
S("m", "normal", "さらに、59軒では、半ブロック以内に\nポケストップかジムがあったの。", STOP, label="59軒の近くにポケストップかジム")
S("m", "normal", "ポケモンか、ストップか、ジムの\nどれかが近くにあったのは、73軒。", STOP, label="どれかがあったのは73軒", ans=True)
S("z", "think", "でも、ニューヨークは、\nどこにでもポケストップがあるのだ。", NYMAP, label="ニューヨークのポケストップ")
S("m", "normal", "そうなの。報告書にも、\nこんな地図が載っているわ。", NYMAP, label="報告書のポケストップの地図")
S("m", "normal", "赤い印が、全部ポケストップ。\n町じゅうが、ほとんど埋まっているの。", NYMAP, label="赤い印がポケストップ")
S("z", "normal", "これだと、どの家の前でも、\n何か出そうなのだ。", NYMAP, label="どこでも何かある")
S("m", "normal", "報告書が心配したのは、\nそれよりも、ルアーモジュールよ。", LURE, label="ルアーモジュール")
S("m", "normal", "ポケストップに付けると、\nしばらくポケモンが集まってくる道具ね。", LURE, label="ポケモンを呼び寄せる道具")
S("m", "normal", "ポケモンが集まれば、\nプレイヤーも集まってくるわ。", LURE, label="プレイヤーも集まる")
S("m", "normal", "報告書は、値段の表まで載せて、\n安く手に入ると書いたの。", LUREDOC, label="報告書の値段の表")
S("m", "normal", "19ドル99セントで、\nルアーが28個買える、と。", LUREDOC, label="19.99ドルでルアー28個", mark=[0.5, 0.92, 0.1],
  kana="ジュウキュウ'ドル/キュウジュウキュウセ'ントデ、ルアアガ/ニジュウハ'ッコ/カエ'ル、ト")
S("z", "sad", "子どもを呼び寄せるのに\n使われたら、こわいのだ。", LUREDOC, label="悪用の心配")
S("m", "normal", "報告書が出たのは、\n2016年7月29日。", REPORT, label="2016年7月29日")
S("m", "normal", "題名は、「子どもを守れ」。\n表紙は、こんな作りよ。", REPORT, label="報告書の表紙",
  say="題名は、子どもを守れ。表紙は、こんな作りよ。")

# ---- 第三層 ----
T("第三層", "知事の命令", "第三層　3000人からポケモンGOを取り上げた", font="mincho",
  x={"head": "ニューヨーク州は\n仮釈放中の性犯罪者に\nポケモンGOを禁じた",
     "img": [PAROLE], "bubble": "知事の命令なのだ", "who": "z",
     "post": "2016年8月1日、ニューヨーク州のクオモ知事は、仮釈放中の性犯罪者がポケモンGOなど、ネットにつながるゲームをすることを禁じる条件を加えました。対象は約3000人。同じ日に、ゲームの会社の社長へ「技術で締め出してほしい」という手紙も送りました。ゲームの会社にできることは、何だと思いますか？"})
S("m", "normal", "報告書の3日後、\n2016年8月1日の月曜日。", CUOMO, label="2016年8月1日",
  kana="ホオコクショノ/ミッカゴ'、ニセンジュウロ'クネン/ハチガツ/ツイタチノ/ゲツヨオビ")
S("m", "normal", "当時のニューヨーク州知事、\nアンドリュー・クオモが動いたわ。", CUOMO, label="アンドリュー・クオモ（州知事）")
S("m", "normal", "命じた先は、州の刑務所と仮釈放を\n受け持つ役所、DOCCS。", ALBANY, label="DOCCS（州の矯正の役所）",
  say="命じた先は、州の刑務所と仮釈放を受け持つ役所、ドックス。")
S("z", "think", "仮釈放って、\n刑務所から出ているのだ？", ALBANY, label="仮釈放とは？")
S("m", "normal", "刑期の途中で、刑務所の外に出て、\n監督を受けながら暮らすことよ。", ANKLE, label="刑期の途中で、外で暮らす")
S("m", "normal", "守る条件がいくつも決められていて、\n破れば、刑務所に戻されることもあるの。", ANKLE, label="条件を破れば戻される")
S("m", "normal", "その条件に、新しく\n1つが足されたの。", PAROLE, label="新しい条件")
S("m", "normal", "ネットにつながるゲームを、ダウンロードも、\n使うことも、してはいけない。", PAROLE, label="ネットにつながるゲームは禁止", ans=True)
S("m", "normal", "そして、わざわざ書き足したの。\nポケモンGOも含む、と。", PAROLE,
  kana="ソシテ'、ワ'ザワザ/カキタシタ'ノ。ポケモンゴ'オモ/フク'ムト", label="ポケモンGOも含む", mark=[0.08, 0.27, 0.09])
S("z", "surprise", "ゲームの名前が、\n州の命令に書かれたのだ。", PAROLE, label="名前入りの命令")
S("m", "normal", "対象になったのは、仮釈放中の性犯罪者、\nおよそ3000人。", ALBANY, label="対象はおよそ3000人",
  big="およそ3000人", bf="mincho", ans=True)
S("z", "think", "ポケモンGOだけじゃなくて、\nほかのゲームもなのだ？", PLAYER, label="ほかのゲームも？")
S("m", "normal", "そう。ネットにつながるゲームは、\nまとめて禁止よ。", PLAYER, label="ネットにつながるゲームすべて")
S("m", "normal", "同じ日に、知事は、\n1通の手紙を出したわ。", STEPS, label="上院の調査から3日で、命令と手紙")
S("m", "normal", "宛先は、ポケモンGOを作った\nニアンティックの社長、ジョン・ハンケ。", HANKE, label="ニアンティックの社長")
S("m", "normal", "書いてあったのは、\n性犯罪者を、技術で締め出してほしい。", LETTER, label="技術で締め出してほしい")
S("m", "normal", "州は、登録された性犯罪者の情報を、\n会社に渡すとも書いたの。", LETTER, label="登録の情報を会社に渡す")
S("z", "think", "名簿を渡して、\nその人たちを入れないのだ？", LETTER, label="名簿で締め出す？")
S("m", "normal", "ニューヨーク州では、前からやっていることよ。\n相手はSNSの会社。", FB, label="SNSの会社にはすでに渡していた")
S("m", "normal", "性犯罪者のメールアドレスや、ネットでの名前を\n州に登録させているの。", FB, label="ネットでの名前を登録させる")
S("m", "normal", "その一覧を、毎週、20社を超えるSNSに\n渡して、消してもらっているわ。", FB, label="毎週、20社を超えるSNSへ")
S("m", "normal", "ゲームの会社にも、\n同じ情報を受け取る資格がある、と書いたの。", LETTER, label="ゲームの会社にも同じ情報を")
S("m", "normal", "手紙は、ルアーモジュールにも触れて、\n悪用されるおそれがある、と書いたわ。", LURE, label="ルアーの悪用にも触れた")
S("m", "normal", "さらに、アップルとグーグルにも\n連絡する、と書いてあったの。", LETTER, label="アップルとグーグルにも連絡")
S("z", "think", "それで、ニアンティックは、\n何て返事したのだ？", HANKE, label="会社の返事は？",
  say="それで、ニアンティックは、なんて返事したのだ？")
S("m", "normal", "会社の返事を伝えた記事は、\n見つからなかったわ。", HANKE, label="返事は見つからなかった")
S("m", "normal", "上院の報告書によると、ストップを消してもらう\n申し込みの手続きは、会社にあるの。", STOP_SIGN, label="ストップを消す申し込みはある")
S("m", "normal", "でも、性犯罪者の家の前に、ポケモンを\n出さない仕組みはない、と書かれていたわ。", STOP_SIGN, label="家の前に出さない仕組みはない")

# ---- 第四層 ----
T("第四層", "100フィートの法案", "第四層　法律にしようとした議員たち", font="reggae",
  x={"head": "性犯罪者の家から\n100フィート以内の\nポケストップを禁じる法案",
     "img": [CAPITOL], "bubble": "法律になったのだ？", "who": "z",
     "post": "ニューヨーク州の上院には、性犯罪者の家から100フィート（約30メートル）以内に、ARゲームの目的地を置くことを禁じる法案が出されました。上院は通りましたが、下院の委員会で止まり、法律にはなっていません。ゲームの会社に、そこまで求めるべきだと思いますか？"})
S("m", "normal", "知事の命令は、\n仮釈放の条件を変えただけ。", PAROLE, label="知事の命令は、条件の変更")
S("m", "normal", "仮釈放が終わった人や、\n刑期を終えた人には、届かないの。", BRONX, label="仮釈放が終わった人には届かない")
S("z", "think", "だから、\n法律にしようとしたのだ？", CAPITOL, label="法律に？")
S("m", "normal", "そう。クライン議員たちは、\n法案を出したわ。", KLEIN, label="クライン議員の法案")
S("m", "normal", "1つは、レベル2と3の性犯罪者が、\nARゲームをするのを禁じる法案。", KLEIN, label="レベル2と3のARゲームを禁止")
S("m", "normal", "ARは、カメラの映像に、ゲームの絵を\n重ねて見せる仕組みのことよ。", PLAYER, label="AR（現実に絵を重ねる）")
S("m", "normal", "もう1つは、ゲームの会社に\n向けた法案だったの。", GO, label="ゲームの会社への法案")
S("m", "normal", "性犯罪者の家から、100フィート以内に、\nゲームの目的地を置いてはいけない。", STOP, label="家から100フィート以内は禁止", ans=True)
S("z", "think", "100フィートって、\nどのくらいなのだ？", STOP, label="100フィートは？")
S("m", "normal", "約30メートル。\n家の前の通りくらいね。", BROWN, label="100フィート＝約30メートル")
S("m", "normal", "ポケストップもジムも、\n家の前に置けなくなるわ。", STOP_SIGN, label="ストップもジムも置けない")
S("z", "think", "それは、\n法律になったのだ？", CHAMBER, label="法律になった？")
S("m", "normal", "州の上院は、通ったの。", CHAMBER, label="上院は通った")
S("m", "normal", "でも、下院の委員会で止まったまま。\n法律には、ならなかったわ。", CAPITOL, label="下院で止まり、法律にならず", ans=True)
S("m", "normal", "そのあとの議会でも、\n同じ法案が、また出されているの。", ALBANY, label="法案はまた出された")
S("z", "think", "止まったのは、\nどうしてなのだ？", CAPITOL, label="なぜ止まった？")
S("m", "normal", "下院が止めた理由を、\nはっきり書いた記録は、見つからないわ。", CAPITOL, label="止めた理由の記録はない")
S("m", "normal", "ただ、このころ、アメリカの最高裁で、\n大事な裁判が進んでいたの。", SCOTUS, label="同じころの最高裁")
S("m", "normal", "性犯罪者が、ネットを使うのを、\n州が禁じてよいか、という裁判よ。", SCOTUS, label="性犯罪者とネットの裁判")

# ---- 最深層 ----
T("最深層", "ゲームは表現か", "最深層　最高裁とミルウォーキーの公園", font="fude",
  x={"head": "性犯罪者のSNS禁止は\n憲法違反\n最高裁は8対0",
     "img": [PACK], "bubble": "全員一致なのだ", "who": "z",
     "post": "2017年6月、アメリカの最高裁は、刑期を終えた性犯罪者のSNSの利用を一律に禁じたノースカロライナ州の法律を、8対0で憲法違反としました。SNSは、いまの時代の広場だ、という理由です。一方、仮釈放中の人への制限は別だと、その後の裁判所は考えています。この線引き、納得できますか？"})
S("m", "normal", "舞台は、ノースカロライナ州。\nアメリカの東の海に面した州よ。", MAP_NC, label="ノースカロライナ州")
S("m", "normal", "この州には、登録された性犯罪者が\nSNSを使うと、重い罪になる法律があったの。", NC, label="性犯罪者のSNSの利用は重い罪")
S("m", "normal", "子どもも会員になれるSNSなら、\nフェイスブックも含めて、全部よ。", FB, label="子どもが使えるSNSは全部")
S("m", "normal", "この法律で起訴された人は、\n1000人を超えていたわ。", PACK, label="起訴は1000人以上",
  mark=[0.65, 0.63, 0.12])
S("m", "normal", "その1人が、パッキンガムという男の人。\n刑期は、もう終えていたの。", PACK, label="パッキンガム（刑期を終えた人）")
S("z", "think", "何を書き込んで、\n捕まったのだ？", PACK, label="何を書き込んだ？")
S("m", "normal", "交通違反の切符が、裁判で取り消されて、\nうれしかった、という投稿よ。", FB, label="交通裁判所でうれしかった投稿", ans=True)
S("z", "surprise", "子どもと、\n何の関係もないのだ！", PACK, label="子どもと関係ない")
S("m", "normal", "そして、2017年6月19日。\n最高裁の判決が出たわ。", SCOTUS, label="2017年6月19日　最高裁",
  kana="ソシテ、ニセンジュウナ'ナネン/ロクガツ/ジュウク'ニチ。サイコオサイノ/ハンケツガ/デ'タワ")
S("m", "normal", "結論は、8対0。\nこの法律は、憲法違反。", JUSTICES, label="8対0で憲法違反", big="8対0で憲法違反", bf="mincho", ans=True)
S("m", "normal", "判決を書いたのは、\nアンソニー・ケネディ判事。", KENNEDY, label="アンソニー・ケネディ判事")
S("m", "normal", "いま、意見を交わすいちばん大事な場所は、\nネット、とくにSNSだ、と書いたの。", KENNEDY, label="SNSは、いちばん大事な場所")
S("m", "normal", "昔の道や公園と同じ、\nみんなの広場だ、という考えね。", CENTRAL, label="ネットは、みんなの広場")
S("z", "think", "じゃあ、ポケモンGOの禁止も、\n憲法違反なのだ？", PAROLE, label="ポケモンGOの禁止も違反？")
S("m", "normal", "そこが、いちばん深いところ。\n答えは、そうとは限らないの。", TWO, label="そうとは限らない")
S("m", "normal", "パッキンガムは、\n刑期を終えた人だった。", TWO, label="刑期を終えた人")
S("m", "normal", "ニューヨークの禁止の対象は、\nまだ刑期の途中の、仮釈放中の人。", TWO, label="仮釈放中の人")
S("m", "normal", "判決のあと、アメリカの裁判所は、\n監督中の人への制限は別だ、と判断してきたの。", TWO, label="監督中の人への制限は別", ans=True)
S("m", "normal", "刑期の途中の人は、自由が\n少なくてもよい、という考えよ。", SCOTUS, label="刑期の途中は、自由が少ない")
S("z", "think", "刑期が終わるまでは、\nがまん、ということなのだ。", ANKLE, label="刑期の終わりまで")
S("m", "normal", "それから、ゲームそのものも、\n憲法で守られた表現だ、と認めた裁判があるの。", LAKE, label="ゲームは表現？")
S("m", "normal", "場所は、ウィスコンシン州の\nミルウォーキー。", MAP_WI, label="ウィスコンシン州")
S("m", "normal", "ミシガン湖に面した町よ。\n湖のそばに、レイクパークという公園があるの。", LION, label="レイクパーク（ミルウォーキー）")
S("m", "normal", "2016年の夏、この公園に、ポケモンGOの\nプレイヤーが大勢集まったわ。", LAKE, label="2016年夏　プレイヤーが大勢")
S("m", "normal", "ゴミや、芝と花の踏み荒らし、\n夜の居残りに、苦情が出たの。", LAKE_BENCH, label="ゴミと踏み荒らしの苦情")
S("m", "normal", "そこで郡は、2017年2月に、\n決まりを作ったわ。", MKE, label="2017年2月　郡の決まり")
S("m", "normal", "郡の公園で遊ぶARゲームを作る会社は、\n郡の許可を取ること。", LAKE, label="ARゲームは郡の許可が要る", ans=True,
  kana="グ'ンノ/コオエンデ'/アソブ'/エエアアルゲ'エムオ/ツク'ル/カイシャワ、グ'ンノ/キョ'カオ/ト'ル/コト'")
S("z", "surprise", "ゲームを作るのに、\n公園の許可が要るのだ！？", LAKE, label="ゲームに許可？")
S("m", "normal", "訴えたのは、ポケモンとは関係のない、\nキャンディラボというゲームの会社。", CARDS, label="キャンディラボ（ゲームの会社）")
S("m", "normal", "公園でポーカーを遊ぶ、\nARのゲームを出そうとしていたの。", CARDS, label="ARのポーカーのゲーム")
S("m", "normal", "2017年7月20日、連邦の裁判所が、\nこの決まりを止めたわ。", MKE_COURT, label="2017年7月20日　連邦地裁",
  kana="ニセンジュウナ'ナネン/シチガツ/ハツカ、レンポオノ/サイバンショガ'、コノ/キマリオ/トメ'タワ")
S("m", "normal", "ゲームは、憲法で守られる表現だ。\nそう判断したの。", MKE_COURT, label="ゲームは守られる表現", ans=True)
S("m", "normal", "しかも、許可を出すかどうかを決める\n基準がない、とも言ったわ。", MKE_COURT, label="許可の基準がない")
S("m", "normal", "その年の11月、郡の委員会は、決まりを使わず、\n弁護士の費用8万3000ドルを払う和解を認めたわ。", MKE, label="弁護士の費用8万3000ドル")
S("z", "think", "ゲームは、\nだれでも楽しめる表現なのだ。", LION, label="ゲームは表現")

# ---- まとめ ----
S("m", "think", "今日の答え。ポケモンGOは、知事の命令で、\n仮釈放中の性犯罪者に禁じられた。", PAROLE, label="今日の答え", sec="まとめ")
S("m", "normal", "きっかけは、性犯罪者の家100軒の前で、\nゲームを起動した調査だったわ。", PIE, label="100軒の調査から")
S("m", "normal", "刑期を終えた人まで、\nゲームから締め出す法律は、できなかった。", CAPITOL, label="法律にはならなかった")
S("z", "think", "人の集まる場所を作るゲームだから、\n州が本気で心配したのだ。", CENTRAL, label="人の集まる場所を作るゲーム")
S("m", "normal", "あなたは、どこまでの制限なら、\n納得できる？", TWO, label="どこまでなら納得できる？")
S("z", "normal", "今日の採掘はここまでなのだ。\nチャンネル登録も、よろしくなのだ。", CENTRAL, label="セントラルパーク（2016年）")
L.append({"type": "ed"})

script = {
    "no": 20,
    "title": "ニューヨーク州は、仮釈放中の性犯罪者3000人からポケモンGOを取り上げた。",
    "neta": "ニューヨーク州では仮釈放中の性犯罪者はポケモンGO禁止",
    "thumb": {"layout": "v2", "pre": "ニューヨーク州の命令", "big": ["性犯罪者に", "ポケGO禁止"], "hl": 1, "hl_color": "red",
              "fonts": ["mincho", "mincho"], "pre_font": "maru", "pre_size": 66, "back": CAPITOL,
              "photo": REPORT + "@crop=0,0,1,0.62", "photo_label": "州上院の報告書", "chara": None, "big_w": 640},
    "lines": L,
}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(script, open(os.path.join(here, "script.json"), "w"), ensure_ascii=False, indent=1)
n = sum(len(l.get("t", "").replace("\n", "")) for l in L)
print("行数", len(L), "字幕の字数", n)
