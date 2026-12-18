# ルミセンズ合同会社 HP v2 を組み立てる（共通の頭・足を各ページに差し込む）
# 使い方: python3 build.py  → index / services / company / contact / privacy の5ページを書き出す
import os
D = os.path.dirname(os.path.abspath(__file__))

MAIL = "ryoya.kawaguchi@lumiscends.com"
ADDR1 = "〒104-0061"
ADDR2 = "東京都中央区銀座一丁目12番4号 N&amp;E BLD. 7階"
SITE = "https://lumiscends.com"

def head(title, desc, path):
    return f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}/{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}/{path}">
<meta property="og:site_name" content="ルミセンズ合同会社">
<meta name="theme-color" content="#142642">
<link rel="icon" href="assets/favicon.png">
<link rel="stylesheet" href="style.css">
<script>document.documentElement.className+=' js'</script>
</head>
<body>
<a class="skip" href="#main">本文へ移動</a>'''

def header(cur):
    def a(href, label, key):
        c = ' aria-current="page"' if key == cur else ''
        return f'<a href="{href}"{c}>{label}</a>'
    return f'''
<header class="hd" id="hd">
  <div class="wrap">
    <a class="brand" href="./" aria-label="ルミセンズ合同会社 ホーム">
      <img class="mk-w" src="assets/mark-white.svg" alt=""><img class="mk-n" src="assets/mark.svg" alt="">
      <span><span class="b-en">LUMISCENDS</span><span class="b-ja">ルミセンズ合同会社</span></span>
    </a>
    <button class="menu-btn" type="button" aria-controls="gnav" aria-expanded="false" aria-label="メニュー"><span></span><span></span><span></span></button>
    <nav class="gnav" id="gnav" aria-label="サイト内">
      {a("./","ホーム","home")}
      {a("services.html","事業内容","services")}
      {a("company.html","会社概要","company")}
      <a class="cta-btn" href="contact.html"{' aria-current="page"' if cur=="contact" else ''}>お問い合わせ</a>
    </nav>
  </div>
</header>
<main id="main">'''

CTA = f'''
<section class="cta">
  <div class="wrap">
    <div class="rv">
      <p class="en-big">Contact</p>
      <h2>まずは、いまの状況をお聞かせください。</h2>
      <p>課題がまだ整理できていない段階でも構いません。<br>お話を伺いながら、一緒に整理します。</p>
    </div>
    <div class="r rv d1">
      <a class="btn btn-gold" href="contact.html">お問い合わせフォーム <span class="ar">→</span></a>
      <span class="mail">{MAIL}</span>
    </div>
  </div>
</section>'''

FOOT = f'''
</main>
<footer class="ft">
  <div class="wrap">
    <div class="ft-top">
      <div>
        <a class="brand" href="./"><img src="assets/mark-white.svg" alt=""><span><span class="b-en">LUMISCENDS</span><span class="b-ja">ルミセンズ合同会社</span></span></a>
        <div class="ft-addr">{ADDR1}<br>{ADDR2}</div>
      </div>
      <div>
        <h4>MENU</h4>
        <ul><li><a href="./">ホーム</a></li><li><a href="services.html">事業内容</a></li><li><a href="company.html">会社概要</a></li><li><a href="contact.html">お問い合わせ</a></li></ul>
      </div>
      <div>
        <h4>SERVICES</h4>
        <ul><li><a href="services.html#pm">事業推進・PMO</a></li><li><a href="services.html#ops">業務改善・仕組み化</a></li><li><a href="services.html#ai">AI・システム導入</a></li><li><a href="privacy.html">プライバシーポリシー</a></li></ul>
      </div>
    </div>
    <div class="ft-btm"><span>© 2026 Lumiscends LLC.</span><span>法人番号 7010003053608</span></div>
  </div>
</footer>
<a class="totop" id="totop" href="#main" aria-label="ページの先頭へ">↑</a>
<script>
(function(){{
  var hd=document.getElementById('hd'),tt=document.getElementById('totop'),b=document.querySelector('.menu-btn');
  function onS(){{var y=window.scrollY;hd.classList.toggle('solid',y>40);tt.classList.toggle('on',y>600)}}
  onS();window.addEventListener('scroll',onS,{{passive:true}});
  b.addEventListener('click',function(){{var o=document.body.classList.toggle('menu-open');b.setAttribute('aria-expanded',o)}});
  document.querySelectorAll('.gnav a').forEach(function(a){{a.addEventListener('click',function(){{document.body.classList.remove('menu-open')}})}});
  var els=document.querySelectorAll('.rv');
  if('IntersectionObserver' in window){{
    var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}})}},{{rootMargin:'0px 0px -8% 0px'}});
    els.forEach(function(e){{io.observe(e)}});
  }} else {{ els.forEach(function(e){{e.classList.add('in')}}); }}
}})();
</script>
</body>
</html>
'''

def phead(en, ja, crumb):
    return f'''
<section class="phead">
  <img class="mk" src="assets/mark-white.svg" alt="">
  <div class="wrap">
    <p class="en-big rv">{en}</p>
    <h1 class="rv d1">{ja}</h1>
    <div class="crumb"><a href="./">HOME</a> ／ {crumb}</div>
  </div>
</section>'''

def ttl(en, lbl, h2, p=""):
    pp = f"<p>{p}</p>" if p else ""
    return f'<div class="ttl rv"><span class="en-l">{en}</span><p class="lbl">{lbl}</p><h2>{h2}</h2>{pp}</div>'

ICON = {
 "launch": '<svg class="ic" viewBox="0 0 40 40" fill="none" stroke="#142642" stroke-width="1.5"><path d="M8 32 L20 8 L32 32"/><path d="M14 22 H26"/><circle cx="30" cy="9" r="3" fill="#E8B03A" stroke="none"/></svg>',
 "factory": '<svg class="ic" viewBox="0 0 40 40" fill="none" stroke="#142642" stroke-width="1.5"><path d="M5 33 V18 L13 23 V18 L21 23 V10 H27 V33 Z"/><path d="M5 33 H35 V20"/><rect x="29" y="8" width="4" height="7" fill="#E8B03A" stroke="none"/></svg>',
 "gov": '<svg class="ic" viewBox="0 0 40 40" fill="none" stroke="#142642" stroke-width="1.5"><path d="M6 15 L20 7 L34 15 Z"/><path d="M9 17 V30 M16 17 V30 M24 17 V30 M31 17 V30"/><path d="M5 33 H35"/><circle cx="20" cy="12" r="1.8" fill="#E8B03A" stroke="none"/></svg>',
 "ec": '<svg class="ic" viewBox="0 0 40 40" fill="none" stroke="#142642" stroke-width="1.5"><circle cx="20" cy="20" r="13"/><path d="M7 20 H33 M20 7 C14 13 14 27 20 33 C26 27 26 13 20 7"/><circle cx="31" cy="9" r="3" fill="#E8B03A" stroke="none"/></svg>',
}

# ================= ホーム =================
INDEX = head("ルミセンズ合同会社｜経営・IT・AI のコンサルティング",
  "ルミセンズ合同会社は、事業推進・業務改善・AI とシステムの導入を、計画から現場での実行まで一緒に進めるコンサルティング会社です。", "") + header("home") + f'''
<section class="hero">
  <div class="hero-bg"></div>
  <div class="rays"><i></i><i></i><i></i><i></i></div>
  <img class="hero-mark" src="assets/mark-white.svg" alt="">
  <div class="wrap">
    <p class="kicker rv">Consulting for Business, IT &amp; AI</p>
    <h1 class="rv d1">事業の先を、<br><span class="gl">明るく</span>照らす。</h1>
    <p class="sub-en rv d2">Illuminate the path ahead.</p>
    <p class="lead rv d2">計画づくりから、現場での実行、AI とシステムによる仕組み化まで。<br>決めたことが実際に動くところまで、一緒に進めます。</p>
    <div class="btns rv d3">
      <a class="btn btn-gold" href="contact.html">ご相談はこちら <span class="ar">→</span></a>
      <a class="btn btn-ghost" href="services.html">事業内容を見る <span class="ar">→</span></a>
    </div>
  </div>
  <div class="scroll">SCROLL</div>
</section>

<section class="sec">
  <div class="wrap">
    {ttl("About","About us","計画と実行の、あいだを埋める。")}
    <div class="statement">
      <p class="big rv">決めたことが、<br><em>現場で動き出す</em><br>ところまで。</p>
      <div class="rv d1">
        <p>事業を前に進めるには、計画を描く力と、現場で実行する力の両方が要ります。どちらか一方だけでは、決めたことが日々の仕事として動き出しません。</p>
        <p>ルミセンズは、プロジェクトを動かしてきた経験と、自ら事業を運営してきた経験の両方を土台に、お客様と同じ側に立って仕事を進めます。会議の進行から、業務の見直し、AI やシステムの導入まで。最後は、お客様が自分たちで回し続けられる状態をつくることを目指します。</p>
        <a class="btn btn-out" href="company.html" style="margin-top:10px">会社概要 <span class="ar">→</span></a>
      </div>
    </div>
  </div>
</section>

<section class="sec soft">
  <div class="wrap">
    {ttl("Services","Services","3つの領域で、事業を前に進めます。","プロジェクトの一部分から、業務全体の見直しまで。いまの状況と目的に合わせて、必要なところから支援します。")}
    <div class="svc-list">
      <a class="svc-row rv" href="services.html#pm"><span class="no">01</span><h3>事業推進・<br>プロジェクトマネジメント<small>PROJECT MANAGEMENT</small></h3><p>新しい事業や大きなプロジェクトで、論点と役割を整理し、工程・課題・関係者の調整を回します。</p><span class="go">→</span></a>
      <a class="svc-row rv" href="services.html#ops"><span class="no">02</span><h3>業務改善・<br>仕組み化<small>OPERATIONS</small></h3><p>受発注・顧客対応・集計など、繰り返す仕事の流れを見える形にし、手順と役割を整えます。</p><span class="go">→</span></a>
      <a class="svc-row rv" href="services.html#ai"><span class="no">03</span><h3>AI・システムの<br>導入と自動化<small>AI &amp; SYSTEMS</small></h3><p>業務に合わせて生成 AI やツールの連携を設計し、小さく試しながら開発・導入・定着まで進めます。</p><span class="go">→</span></a>
    </div>
  </div>
</section>

<section class="sec dark">
  <div class="wrap">
    {ttl("Strength","Our strength","ルミセンズが選ばれる理由")}
    <div class="str">
      <div class="str-card rv"><span class="n">POINT 01</span><h3>計画で終わらず、<br>現場で手を動かす</h3><p>資料を納めて終わりにはしません。会議の進行、関係者との調整、手順書づくりまで、実行の段階に入り込みます。</p></div>
      <div class="str-card rv d1"><span class="n">POINT 02</span><h3>自ら事業を運営する<br>当事者の視点</h3><p>代表は自社で越境 EC を立ち上げ、業務の外注化と自動化を進めてきました。経営者と同じ目線で、手間とコストを考えます。</p></div>
      <div class="str-card rv d2"><span class="n">POINT 03</span><h3>AI と自動化を、<br>実務で使い込んでいる</h3><p>生成 AI・GAS・各種 API を日々の業務で使っています。流行りの道具ではなく、使い続けられる形で業務に組み込みます。</p></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    {ttl("Fields","Fields","これまでに携わってきた領域")}
    <div class="fields rv">
      <div class="field">{ICON["launch"]}<h3>新規事業の立ち上げ</h3><p>事業開発プロジェクトの PMO として、計画・体制・進行を支援。</p></div>
      <div class="field">{ICON["factory"]}<h3>基幹システムの導入</h3><p>基幹システムの導入・入れ替えプロジェクトの推進。</p></div>
      <div class="field">{ICON["gov"]}<h3>官公庁向けシステム</h3><p>システムの提案・導入、関係者との調整。</p></div>
      <div class="field">{ICON["ec"]}<h3>越境 EC・通販の運営</h3><p>自社事業として立ち上げ、外注化と自動化で運営。</p></div>
    </div>
  </div>
</section>

<section class="sec cream">
  <div class="wrap">
    {ttl("Cases","Cases","たとえば、こんなご相談に。")}
    <ul class="cases">
      <li class="rv">新規事業を始めたいが、進め方と体制が決まらない</li>
      <li class="rv d1">関係者が多いプロジェクトで、決定事項と課題が追えていない</li>
      <li class="rv">同じ集計や転記を、毎日手作業で繰り返している</li>
      <li class="rv d1">業務が特定の人に集中していて、引き継ぎができない</li>
      <li class="rv">生成 AI を使いたいが、どの業務から始めればよいか分からない</li>
      <li class="rv d1">導入したツールが、現場で使われずに止まっている</li>
    </ul>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    {ttl("Process","Process","ご相談から、日々の運用まで。","いまある業務を知ることが、改善の出発点です。現場の状況を把握してから、取り組む範囲と優先順位を決めます。")}
    <ol class="flow">
      <li class="rv"><div class="st"><span>STEP</span><b>01</b></div><h3>お話を伺う</h3><p>目的、困っていること、いまの業務の流れを伺います。</p></li>
      <li class="rv d1"><div class="st"><span>STEP</span><b>02</b></div><h3>範囲と進め方を決める</h3><p>優先順位・期間・費用を、ご予算に合わせて整理します。</p></li>
      <li class="rv d2"><div class="st"><span>STEP</span><b>03</b></div><h3>実行・開発・検証</h3><p>対象を絞って進め、実際の業務で使いながら直します。</p></li>
      <li class="rv d3"><div class="st"><span>STEP</span><b>04</b></div><h3>定着・引き継ぎ</h3><p>手順と管理の方法を整え、社内で回せる状態にします。</p></li>
    </ol>
  </div>
</section>

<section class="sec soft">
  <div class="wrap grid2">
    <div class="msg-card rv">
      <img class="mk" src="assets/mark-white.svg" alt="">
      <span class="role">代表 ／ CEO</span>
      <div class="nm">川口 凌矢</div>
      <div class="nm-en">RYOYA KAWAGUCHI</div>
    </div>
    <div class="msg-text rv d1">
      {ttl("Message","Message","小さな一歩を、<br>確かな前進に。")}
      <p>大きな計画も、日々の小さな仕事の積み重ねでしか前に進みません。だからこそ私たちは、会議の一回、手順書の一枚、自動化のひとつまで、現場で確かめながら進めることを大切にしています。</p>
      <p>課題がまだ言葉になっていない段階でも構いません。お話を伺いながら一緒に整理し、できるところから一歩ずつ形にしていきます。</p>
      <p class="sign">ルミセンズ合同会社 代表　川口 凌矢</p>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    {ttl("News","News","お知らせ")}
    <div class="news rv">
      <div class="item"><time datetime="2026-12-19">2026.12.19</time><span class="cat">お知らせ</span><span class="t">ホームページを公開しました。</span></div>
      <div class="item"><time datetime="2026-12">2026.12</time><span class="cat">会社情報</span><span class="t">ルミセンズ合同会社を設立しました。</span></div>
    </div>
  </div>
</section>
''' + CTA + FOOT

# ================= 事業内容 =================
def sd(id_, no, en, title, intro, pts, ex):
    p = "".join(f"<div><h3>{h}</h3><p>{t}</p></div>" for h, t in pts)
    return f'''
    <div class="sd" id="{id_}">
      <div class="side rv"><div class="no">{no}</div><p class="en-s">{en}</p><h2>{title}</h2></div>
      <div class="rv d1">
        <p class="intro">{intro}</p>
        <div class="pts">{p}</div>
        <div class="ex"><b>EXAMPLE ／ たとえば</b>{ex}</div>
      </div>
    </div>'''

SERVICES = head("事業内容｜ルミセンズ合同会社",
  "事業推進・プロジェクトマネジメント、業務改善・仕組み化、AI・システムの導入と自動化。ルミセンズ合同会社の支援内容と進め方をご紹介します。", "services.html") + header("services") + phead("Services", "事業内容", "事業内容") + '''
<section class="sec">
  <div class="wrap">''' + sd("pm", "01", "PROJECT MANAGEMENT", "事業推進・<br>プロジェクト<br>マネジメント",
  "多くの関係者が関わる仕事では、決まったこと・決まっていないこと、担当と期限を共有し続けることが欠かせません。必要な情報を整理し、日々の行動につながる形でプロジェクトを支えます。",
  [("計画・管理", "工程表、課題一覧、役割分担、進捗報告の仕組みをつくり、回します。"),
   ("会議・調整", "論点の整理、会議の進行と記録、社内外の関係者との調整を担います。"),
   ("検討・判断の材料", "選択肢の比較、試算、意思決定のための検討資料をまとめます。")],
  "新規事業の立ち上げ／基幹システムの導入・入れ替え／複数社が関わる開発プロジェクトの推進") + sd("ops", "02", "OPERATIONS", "業務改善・<br>仕組み化",
  "受発注、在庫、顧客対応、集計など、繰り返し行う仕事の流れを見直します。自社で越境 EC を運営してきた経験を生かし、実際の運用で生じる手間や確認作業まで含めて考えます。",
  [("現状の見える化", "業務フロー、使っているツールや帳票、担当の偏りを整理します。"),
   ("流れの見直し", "重複した作業をなくし、確認の手順と役割分担を決め直します。"),
   ("手順書・外注化", "誰でも回せる手順書と管理表を整え、外部への委託も設計します。")],
  "受発注・在庫管理の整理／問い合わせ対応の型づくり／EC 運営業務の外注化と手順書の整備") + sd("ai", "03", "AI &amp; SYSTEMS", "AI・システムの<br>導入と自動化",
  "取り組む業務を決めたうえで、生成 AI の活用、ツール間のデータ連携、定型作業の自動化を進めます。企画・開発から実際の業務での確認まで、使う方と一緒に進めます。",
  [("導入の検討", "対象業務の選定、ツールの比較、試しに使う範囲を決めます。"),
   ("開発・連携", "スプレッドシート・GAS・各種 API をつなぎ、手作業を減らします。"),
   ("定着・研修", "例外時の対応と運用手順を整え、社内向けの勉強会も行います。")],
  "生成 AI による文書作成・問い合わせ対応の効率化／集計・転記の自動化／社内向け AI 研修") + '''
  </div>
</section>

<section class="sec soft">
  <div class="wrap">
    ''' + ttl("Engagement","Engagement","ご依頼の形","ご予算と期間に合わせて、次の形から選べます。組み合わせることもできます。") + '''
    <div class="plans">
      <div class="plan rv"><span class="k">SPOT</span><h3>スポット相談</h3><p>課題の整理、進め方の相談、ツール選びなど。1回から承ります。</p><ul><li>現状と課題の整理</li><li>進め方・体制のご提案</li><li>ツール選定のご相談</li></ul></div>
      <div class="plan rv d1"><span class="k">PROJECT</span><h3>プロジェクト支援</h3><p>期間と成果物を決めて取り組みます。業務の見直しや仕組みの開発など。</p><ul><li>業務フローの見直し</li><li>自動化・システム開発</li><li>手順書・管理表の整備</li></ul></div>
      <div class="plan rv d2"><span class="k">MONTHLY</span><h3>月額での伴走</h3><p>プロジェクトの推進や、仕組みの運用・改善を継続して支えます。</p><ul><li>PMO・会議運営</li><li>運用の改善と保守</li><li>社内向けの相談窓口</li></ul></div>
    </div>
    <p class="note">支援の範囲・期間・費用は、対象の業務とご依頼の内容を伺ったうえで、お見積りします。オンラインでのご支援にも対応しています。</p>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    ''' + ttl("FAQ","FAQ","よくあるご質問") + '''
    <div class="faq rv">
      <details><summary><span class="q">Q</span>相談の段階で費用はかかりますか。</summary><div class="a"><p>最初のご相談で状況を伺い、進め方とお見積りをお出しするまでは費用はかかりません。</p></div></details>
      <details><summary><span class="q">Q</span>課題がまだはっきりしていなくても相談できますか。</summary><div class="a"><p>はい。何から手を付ければよいか分からない段階からのご相談も歓迎しています。お話を伺いながら、一緒に整理します。</p></div></details>
      <details><summary><span class="q">Q</span>小さな会社や、一部の業務だけでもお願いできますか。</summary><div class="a"><p>はい。ひとつの業務、ひとつのツールからでもお受けします。小さく始めて、効果を確かめながら広げる進め方をおすすめしています。</p></div></details>
      <details><summary><span class="q">Q</span>オンラインだけで進められますか。</summary><div class="a"><p>はい。打ち合わせや作業はオンラインで進められます。訪問が必要な場合は、ご相談のうえ対応します。</p></div></details>
      <details><summary><span class="q">Q</span>導入した後のサポートはありますか。</summary><div class="a"><p>運用の手順書と引き継ぎをお渡しします。継続して改善したい場合は、月額での伴走もお選びいただけます。</p></div></details>
    </div>
  </div>
</section>
''' + CTA + FOOT

# ================= 会社概要 =================
COMPANY = head("会社概要｜ルミセンズ合同会社",
  "ルミセンズ合同会社の考え方、代表プロフィール、会社概要をご紹介します。", "company.html") + header("company") + phead("Company", "会社概要", "会社概要") + f'''
<section class="sec">
  <div class="wrap">
    {ttl("Philosophy","Philosophy","計画の先にある、<br>日々の仕事まで考える。")}
    <div class="values">
      <div class="value rv"><span class="en-s">ON SITE</span><h3>現場で確かめる</h3><p>計画は、現場で使われて初めて意味を持ちます。業務の流れと使う人を確かめてから、仕組みを決めます。</p></div>
      <div class="value rv d1"><span class="en-s">OWNERSHIP</span><h3>当事者として考える</h3><p>自ら事業を運営する立場で、手間・コスト・続けやすさを、お客様と同じ目線で考えます。</p></div>
      <div class="value rv d2"><span class="en-s">SELF-RELIANCE</span><h3>自走できる状態をつくる</h3><p>私たちがいなくても回る状態がゴールです。手順と仕組みを残し、社内で続けられるようにします。</p></div>
    </div>
  </div>
</section>

<section class="sec soft">
  <div class="wrap">
    {ttl("Profile","Profile","代表プロフィール")}
    <div class="profile">
      <div class="msg-card rv" style="min-height:380px">
        <img class="mk" src="assets/mark-white.svg" alt="">
        <span class="role">代表 ／ CEO</span>
        <div class="nm">川口 凌矢</div>
        <div class="nm-en">RYOYA KAWAGUCHI</div>
      </div>
      <div class="rv d1">
        <p>システム開発会社で、官公庁向けを含むシステムの提案・導入に携わる。その後、フリーランスのコンサルタントとして、新規事業の立ち上げや基幹システム導入などのプロジェクトで PMO を担当。</p>
        <p>並行して、自ら越境 EC 事業を立ち上げ、受発注・顧客対応などの業務を外注化・手順書化し、生成 AI・GAS・API を使って自動化してきた。2026 年、ルミセンズ合同会社を設立。</p>
        <ul class="career">
          <li><b>プロジェクト推進</b><span>新規事業・システム導入プロジェクトの PMO</span></li>
          <li><b>業務改善</b><span>業務フローの見える化、手順書・管理表の整備、外注化</span></li>
          <li><b>AI・自動化</b><span>生成 AI・GAS・API による業務の自動化</span></li>
          <li><b>事業運営</b><span>越境 EC 事業の立ち上げと運営</span></li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    {ttl("Outline","Outline","会社概要")}
    <table class="outline rv">
      <tr><th>商号</th><td>ルミセンズ合同会社（Lumiscends LLC）</td></tr>
      <tr><th>代表</th><td>川口 凌矢</td></tr>
      <tr><th>設立</th><td>2026年12月</td></tr>
      <tr><th>所在地</th><td>{ADDR1}<br>{ADDR2}</td></tr>
      <tr><th>法人番号</th><td>7010003053608</td></tr>
      <tr><th>事業内容</th><td><ul>
        <li>経営及び情報システムに関するコンサルティング</li>
        <li>AI その他の情報技術の導入支援・研修</li>
        <li>業務システムの企画・開発・運用支援</li>
        <li>電子商取引の運営支援、受発注・顧客対応等の事務代行</li>
      </ul></td></tr>
      <tr><th>お問い合わせ</th><td><a href="contact.html">お問い合わせフォーム</a>より承ります。</td></tr>
    </table>
    <p class="credit">本サイトの写真はイメージです。写真提供：<a href="https://unsplash.com/photos/white-glass-building-o3-83p3MeRc">Unsplash</a></p>
  </div>
</section>
''' + CTA + FOOT

# ================= お問い合わせ =================
CONTACT = head("お問い合わせ｜ルミセンズ合同会社",
  "ルミセンズ合同会社へのご相談・お見積りのご依頼はこちらから。", "contact.html") + header("contact") + phead("Contact", "お問い合わせ", "お問い合わせ") + f'''
<section class="sec">
  <div class="wrap contact-grid">
    <div class="c-info rv">
      <h3>ご相談・お見積りのご依頼</h3>
      <p>事業の進め方、業務の見直し、AI の活用など、お気軽にご相談ください。内容を確認のうえ、担当よりご返信いたします。</p>
      <p style="font-size:13.5px">フォームの「送信内容を確認してメールを作成」を押すと、入力した内容が入ったメールがお使いのメールソフトで開きます。そのまま送信してください。メールで直接ご連絡いただくこともできます。</p>
      <a class="c-mail" href="mailto:{MAIL}">{MAIL}</a>
    </div>
    <form class="form rv d1" id="cform" novalidate>
      <div class="row"><label for="f-co">会社名 <span class="opt">任意</span></label><input id="f-co" name="co" autocomplete="organization"></div>
      <div class="row"><label for="f-nm">お名前 <span class="req">必須</span></label><input id="f-nm" name="nm" autocomplete="name" required></div>
      <div class="row"><label for="f-ml">メールアドレス <span class="req">必須</span></label><input id="f-ml" name="ml" type="email" autocomplete="email" required></div>
      <div class="row"><label for="f-tp">ご相談の種類 <span class="opt">任意</span></label>
        <select id="f-tp" name="tp"><option>事業推進・プロジェクトマネジメント</option><option>業務改善・仕組み化</option><option>AI・システムの導入と自動化</option><option>その他・まだ決まっていない</option></select></div>
      <div class="row"><label for="f-bd">ご相談の内容 <span class="req">必須</span></label><textarea id="f-bd" name="bd" required placeholder="分かる範囲で構いません。ご希望の時期やご予算があればお書きください。"></textarea></div>
      <div class="row"><label class="agree"><input type="checkbox" id="f-ag"> <span><a href="privacy.html" target="_blank">プライバシーポリシー</a>に同意する</span></label></div>
      <button class="btn btn-navy" type="submit">送信内容を確認してメールを作成 <span class="ar">→</span></button>
      <p class="err" id="f-err">必須の項目と、プライバシーポリシーへの同意をご確認ください。</p>
    </form>
  </div>
</section>
<script>
document.getElementById('cform').addEventListener('submit',function(e){{
  e.preventDefault();
  var g=function(i){{return document.getElementById(i).value.trim()}};
  var ok=g('f-nm')&&g('f-ml')&&g('f-bd')&&document.getElementById('f-ag').checked;
  document.getElementById('f-err').style.display=ok?'none':'block';
  if(!ok)return;
  var body='会社名：'+g('f-co')+'\\nお名前：'+g('f-nm')+'\\nメール：'+g('f-ml')+'\\nご相談の種類：'+g('f-tp')+'\\n\\n'+g('f-bd');
  location.href='mailto:{MAIL}?subject='+encodeURIComponent('【HPからのお問い合わせ】'+g('f-tp'))+'&body='+encodeURIComponent(body);
}});
</script>
''' + FOOT

# ================= プライバシーポリシー =================
PRIVACY = head("プライバシーポリシー｜ルミセンズ合同会社",
  "ルミセンズ合同会社の個人情報の取り扱いについて。", "privacy.html") + header("privacy") + phead("Privacy Policy", "プライバシーポリシー", "プライバシーポリシー") + f'''
<section class="sec">
  <div class="wrap doc">
    <p>ルミセンズ合同会社（以下「当社」）は、お客様からお預かりする個人情報の重要性を認識し、個人情報の保護に関する法律その他の関係法令を守り、以下のとおり適切に取り扱います。</p>
    <h2>1. 取得する情報</h2>
    <p>当社は、お問い合わせやご依頼の際に、会社名、氏名、メールアドレス、電話番号、ご相談の内容など、業務に必要な範囲の情報を取得します。</p>
    <h2>2. 利用目的</h2>
    <ul>
      <li>お問い合わせ・ご相談への回答のため</li>
      <li>お見積り、ご契約、業務の遂行およびそれに伴うご連絡のため</li>
      <li>請求・支払いなどの事務手続きのため</li>
    </ul>
    <h2>3. 第三者への提供</h2>
    <p>当社は、法令に基づく場合を除き、ご本人の同意なく個人情報を第三者に提供しません。</p>
    <h2>4. 委託</h2>
    <p>当社は、利用目的の範囲内で個人情報の取り扱いを外部に委託することがあります。その場合は、委託先を適切に選び、必要な監督を行います。</p>
    <h2>5. 安全管理</h2>
    <p>当社は、個人情報の漏えい、滅失、き損を防ぐため、必要かつ適切な安全管理の措置を講じます。</p>
    <h2>6. 開示・訂正・削除などのご請求</h2>
    <p>ご本人から、ご自身の個人情報の開示、訂正、利用停止、削除などのご請求があった場合は、ご本人であることを確認のうえ、法令に従い対応します。</p>
    <h2>7. お問い合わせ窓口</h2>
    <p>ルミセンズ合同会社<br>{ADDR1} {ADDR2}<br>メール：{MAIL}</p>
    <h2>8. 改定</h2>
    <p>当社は、必要に応じて本ポリシーを改定することがあります。改定後の内容は、本ページに掲載した時点から効力を持ちます。</p>
    <p class="date">2026年12月19日 制定</p>
  </div>
</section>
''' + FOOT

for name, html in [("index.html", INDEX), ("services.html", SERVICES), ("company.html", COMPANY), ("contact.html", CONTACT), ("privacy.html", PRIVACY)]:
    with open(os.path.join(D, name), "w", encoding="utf-8") as f:
        f.write(html)
    print("書き出し:", name, len(html))
