# ルミセンズ合同会社 HP を組み立てる（共通のヘッダー・フッターを各ページに差し込む）
# 使い方: python3 build.py  → index.html / services.html / company.html / contact.html を書き出す
import os
D = os.path.dirname(os.path.abspath(__file__))

MAIL = "ryoya.kawaguchi@lumiscends.com"
ADDR = "〒104-0061 東京都中央区銀座一丁目12番4号 N&amp;E BLD. 7階"

def head(title, desc):
    return f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ルミセンズ合同会社">
<link rel="icon" href="assets/favicon.png">
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">本文へ移動</a>'''

def header(cur):
    def a(href, label, key):
        c = ' aria-current="page"' if key == cur else ''
        return f'<a href="{href}"{c}>{label}</a>'
    return f'''
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="ルミセンズ合同会社 ホーム">
      <img src="assets/mark.svg" alt="">
      <span><span class="en">LUMISCENDS</span><span class="ja">ルミセンズ合同会社</span></span>
    </a>
    <button class="menu-btn" type="button" aria-controls="gnav" aria-expanded="false">メニュー</button>
    <nav class="gnav" id="gnav" aria-label="サイト内">
      {a("index.html","ホーム","home")}
      {a("services.html","事業内容","services")}
      {a("company.html","会社概要","company")}
      <a class="btn-nav" href="contact.html">お問い合わせ</a>
    </nav>
  </div>
</header>
<main id="main">'''

CTA = '''
<section class="cta">
  <div class="wrap">
    <div>
      <h2>まずは、いまの状況をお聞かせください。</h2>
      <p>まだ課題が整理できていない段階でも構いません。話しながら一緒に整理します。</p>
    </div>
    <a class="btn btn-gold" href="contact.html">お問い合わせ <span class="arrow">→</span></a>
  </div>
</section>'''

FOOT = f'''
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="ft-top">
      <div>
        <a class="ft-brand" href="index.html"><img src="assets/mark-white.svg" alt=""><span class="en">LUMISCENDS</span></a>
        <div class="ft-addr">ルミセンズ合同会社<br>{ADDR}</div>
      </div>
      <nav class="ft-nav" aria-label="フッター">
        <a href="index.html">ホーム</a><a href="services.html">事業内容</a><a href="company.html">会社概要</a><a href="contact.html">お問い合わせ</a>
      </nav>
    </div>
    <div class="copy">© 2026 Lumiscends LLC</div>
  </div>
</footer>
<script>
  var b=document.querySelector('.menu-btn'),n=document.getElementById('gnav');
  b.addEventListener('click',function(){{var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)}});
</script>
</body>
</html>
'''

def page_head(title, sub, crumb):
    return f'''
<section class="page-head">
  <div class="wrap">
    <div class="crumb"><a href="index.html">ホーム</a> ／ {crumb}</div>
    <h1>{title}</h1>
    <p>{sub}</p>
  </div>
</section>'''

# ---------------- ホーム ----------------
INDEX = head("ルミセンズ合同会社｜経営・IT・AI のコンサルティング",
             "ルミセンズ合同会社は、事業推進・業務改善・AI とシステムの導入を、計画から現場での実行まで一緒に進めるコンサルティング会社です。") + header("home") + '''
<section class="hero">
  <div class="wrap">
    <p class="eyebrow">Consulting for Business, IT &amp; AI</p>
    <h1>事業の先を、<br>明るく照らす。</h1>
    <p class="lead">計画づくりから、現場での実行、AI とシステムによる仕組み化まで。<br>決めたことが実際に動くところまで、一緒に進めます。</p>
    <div class="btns">
      <a class="btn btn-gold" href="contact.html">ご相談はこちら <span class="arrow">→</span></a>
      <a class="btn btn-line" href="services.html">事業内容を見る</a>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <p class="label">Services</p>
      <h2>3つの領域で、事業を前に進めます。</h2>
      <p>プロジェクトの一部分から、業務全体の見直しまで。いまの状況と目的に合わせて、必要なところから支援します。</p>
    </div>
    <div class="svc">
      <article class="svc-item">
        <span class="no">01</span>
        <h3>事業推進・<br>プロジェクトマネジメント</h3>
        <p>新しい事業や大きなプロジェクトで、論点と役割を整理し、工程・課題・関係者の調整を回します。</p>
        <ul class="tags"><li>PMO</li><li>工程・課題管理</li><li>会議運営</li><li>検討資料</li></ul>
      </article>
      <article class="svc-item">
        <span class="no">02</span>
        <h3>業務改善・<br>仕組み化</h3>
        <p>受発注・顧客対応・集計など、繰り返す仕事の流れを見える形にし、手順と役割を整えます。</p>
        <ul class="tags"><li>業務フロー</li><li>マニュアル化</li><li>外注化</li><li>EC 運用</li></ul>
      </article>
      <article class="svc-item">
        <span class="no">03</span>
        <h3>AI・システムの<br>導入と自動化</h3>
        <p>業務に合わせて生成 AI やツールの連携を設計し、小さく試しながら開発・導入・定着まで進めます。</p>
        <ul class="tags"><li>生成 AI 活用</li><li>GAS・API 連携</li><li>自動化</li><li>社内研修</li></ul>
      </article>
    </div>
    <a class="more" href="services.html">事業内容をくわしく見る →</a>
  </div>
</section>

<section class="sec soft">
  <div class="wrap">
    <div class="sec-head">
      <p class="label">Our Strength</p>
      <h2>ルミセンズが選ばれる理由</h2>
    </div>
    <div class="str">
      <div class="str-item">
        <div class="num">01</div>
        <h3>計画で終わらず、<br>現場で手を動かす</h3>
        <p>資料を納めて終わりにはしません。会議の進行、関係者との調整、手順書づくりまで、実行の段階に入り込みます。</p>
      </div>
      <div class="str-item">
        <div class="num">02</div>
        <h3>自ら事業を運営する<br>当事者の視点</h3>
        <p>代表は自社で越境 EC を立ち上げ、業務の外注化と自動化を進めてきました。経営者と同じ目線で、手間とコストを考えます。</p>
      </div>
      <div class="str-item">
        <div class="num">03</div>
        <h3>AI と自動化を、<br>実務で使い込んでいる</h3>
        <p>生成 AI・GAS・各種 API を日々の業務で使っています。流行りの道具ではなく、使い続けられる形で業務に組み込みます。</p>
      </div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <p class="label">Cases</p>
      <h2>たとえば、こんなご相談に。</h2>
    </div>
    <ul class="cases">
      <li>新規事業を始めたいが、進め方と体制が決まらない</li>
      <li>関係者が多いプロジェクトで、決定事項と課題が追えていない</li>
      <li>同じ集計や転記を、毎日手作業で繰り返している</li>
      <li>業務が特定の人に集中していて、引き継ぎができない</li>
      <li>生成 AI を使いたいが、どの業務から始めればよいか分からない</li>
      <li>導入したツールが、現場で使われずに止まっている</li>
    </ul>
  </div>
</section>

<section class="sec cream">
  <div class="wrap">
    <div class="sec-head">
      <p class="label">Process</p>
      <h2>ご相談から、日々の運用まで。</h2>
      <p>いまある業務を知ることが、改善の出発点です。現場の状況を把握してから、取り組む範囲と優先順位を決めます。</p>
    </div>
    <ol class="flow flow-wrap">
      <li><h3>お話を伺う</h3><p>目的、困っていること、いまの業務の流れを伺います。</p></li>
      <li><h3>範囲と進め方を決める</h3><p>優先順位・期間・費用を、ご予算に合わせて整理します。</p></li>
      <li><h3>実行・開発・検証</h3><p>対象を絞って進め、実際の業務で使いながら直します。</p></li>
      <li><h3>定着・引き継ぎ</h3><p>手順と管理の方法を整え、社内で回せる状態にします。</p></li>
    </ol>
  </div>
</section>

<section class="sec">
  <div class="wrap two">
    <div class="photo"><img src="assets/work.jpg" alt="資料を手に打ち合わせをする様子（イメージ）"></div>
    <div class="msg">
      <div class="sec-head" style="margin-bottom:30px">
        <p class="label">Message</p>
        <h2>小さな一歩を、<br>確かな前進に。</h2>
      </div>
      <p>事業を前に進めるには、計画を描く力と、現場で実行する力の両方が要ります。どちらか一方だけでは、決めたことが日々の仕事として動き出しません。</p>
      <p>ルミセンズは、プロジェクトを動かしてきた経験と、自ら事業を運営してきた経験の両方を土台に、お客様と同じ側に立って仕事を進めます。最後は、お客様が自分たちで回し続けられる状態をつくることを目指します。</p>
      <p class="sign">ルミセンズ合同会社 代表<strong>川口 凌矢</strong></p>
    </div>
  </div>
</section>
''' + CTA + FOOT

# ---------------- 事業内容 ----------------
SERVICES = head("事業内容｜ルミセンズ合同会社",
                "事業推進・プロジェクトマネジメント、業務改善・仕組み化、AI・システムの導入と自動化。ルミセンズ合同会社の支援内容と進め方をご紹介します。") + header("services") + page_head("事業内容", "業務を整理し、計画を進め、使える仕組みをつくる。", "事業内容") + '''
<section class="sec">
  <div class="wrap">
    <div class="detail" id="pm">
      <div><span class="no">01 ／ PROJECT</span><h2>事業推進・<br>プロジェクトマネジメント</h2></div>
      <div>
        <p class="intro">多くの関係者が関わる仕事では、決まったこと・決まっていないこと、担当と期限を共有し続けることが欠かせません。必要な情報を整理し、日々の行動につながる形でプロジェクトを支えます。</p>
        <div class="points">
          <div><h3>計画・管理</h3><p>工程表、課題一覧、役割分担、進捗報告の仕組みをつくり、回します。</p></div>
          <div><h3>会議・調整</h3><p>論点の整理、会議の進行と記録、社内外の関係者との調整を担います。</p></div>
          <div><h3>検討・判断の材料</h3><p>選択肢の比較、試算、意思決定のための検討資料をまとめます。</p></div>
        </div>
        <p class="ex"><b>たとえば：</b>新規事業の立ち上げ／基幹システムの導入・入れ替え／複数社が関わる開発プロジェクトの推進</p>
      </div>
    </div>
    <div class="detail" id="ops">
      <div><span class="no">02 ／ OPERATIONS</span><h2>業務改善・<br>仕組み化</h2></div>
      <div>
        <p class="intro">受発注、在庫、顧客対応、集計など、繰り返し行う仕事の流れを見直します。自社で越境 EC を運営してきた経験を生かし、実際の運用で生じる手間や確認作業まで含めて考えます。</p>
        <div class="points">
          <div><h3>現状の見える化</h3><p>業務フロー、使っているツールや帳票、担当の偏りを整理します。</p></div>
          <div><h3>流れの見直し</h3><p>重複した作業をなくし、確認の手順と役割分担を決め直します。</p></div>
          <div><h3>手順書・外注化</h3><p>誰でも回せる手順書と管理表を整え、外部への委託も設計します。</p></div>
        </div>
        <p class="ex"><b>たとえば：</b>受発注・在庫管理の整理／問い合わせ対応の型づくり／EC 運営業務の外注化と手順書の整備</p>
      </div>
    </div>
    <div class="detail" id="ai">
      <div><span class="no">03 ／ AI &amp; SYSTEMS</span><h2>AI・システムの<br>導入と自動化</h2></div>
      <div>
        <p class="intro">取り組む業務を決めたうえで、生成 AI の活用、ツール間のデータ連携、定型作業の自動化を進めます。企画・開発から実際の業務での確認まで、使う方と一緒に進めます。</p>
        <div class="points">
          <div><h3>導入の検討</h3><p>対象業務の選定、ツールの比較、試しに使う範囲を決めます。</p></div>
          <div><h3>開発・連携</h3><p>スプレッドシート・GAS・各種 API をつなぎ、手作業を減らします。</p></div>
          <div><h3>定着・研修</h3><p>例外時の対応と運用手順を整え、社内向けの勉強会も行います。</p></div>
        </div>
        <p class="ex"><b>たとえば：</b>生成 AI による文書作成・問い合わせ対応の効率化／集計・転記の自動化／社内向け AI 研修</p>
      </div>
    </div>
  </div>
</section>

<section class="sec soft">
  <div class="wrap">
    <div class="sec-head">
      <p class="label">Engagement</p>
      <h2>ご依頼の形</h2>
      <p>ご予算と期間に合わせて、次の形から選べます。組み合わせることもできます。</p>
    </div>
    <div class="plans">
      <div class="plan"><span class="kind">SPOT</span><h3>スポット相談</h3><p>課題の整理、進め方の相談、ツール選びなど。1回から承ります。</p></div>
      <div class="plan"><span class="kind">PROJECT</span><h3>プロジェクト支援</h3><p>期間と成果物を決めて取り組みます。業務の見直しや仕組みの開発など。</p></div>
      <div class="plan"><span class="kind">MONTHLY</span><h3>月額での伴走</h3><p>プロジェクトの推進や、仕組みの運用・改善を継続して支えます。</p></div>
    </div>
    <p class="note">支援の範囲・期間・費用は、対象の業務とご依頼の内容を伺ったうえで、お見積りします。オンラインでのご支援にも対応しています。</p>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <p class="label">FAQ</p>
      <h2>よくあるご質問</h2>
    </div>
    <div class="faq">
      <details><summary>相談の段階で費用はかかりますか。</summary><p>最初のご相談で状況を伺い、進め方とお見積りをお出しするまでは費用はかかりません。</p></details>
      <details><summary>課題がまだはっきりしていなくても相談できますか。</summary><p>はい。何から手を付ければよいか分からない段階からのご相談も多くあります。お話を伺いながら、一緒に整理します。</p></details>
      <details><summary>小さな会社や、一部の業務だけでもお願いできますか。</summary><p>はい。ひとつの業務、ひとつのツールからでもお受けします。小さく始めて、効果を確かめながら広げる進め方をおすすめしています。</p></details>
      <details><summary>オンラインだけで進められますか。</summary><p>はい。打ち合わせや作業はオンラインで進められます。訪問が必要な場合は、ご相談のうえ対応します。</p></details>
      <details><summary>導入した後のサポートはありますか。</summary><p>運用の手順書と引き継ぎをお渡しします。継続して改善したい場合は、月額での伴走もお選びいただけます。</p></details>
    </div>
  </div>
</section>
''' + CTA + FOOT

# ---------------- 会社概要 ----------------
COMPANY = head("会社概要｜ルミセンズ合同会社",
               "ルミセンズ合同会社の会社概要、代表プロフィール、事業に対する考え方をご紹介します。") + header("company") + page_head("会社概要", "業務への理解と、技術を使う力で、お客様の事業を動かします。", "会社概要") + '''
<section class="sec">
  <div class="wrap two" style="align-items:start">
    <div class="sec-head" style="margin-bottom:0">
      <p class="label">Philosophy</p>
      <h2>計画の先にある、<br>日々の仕事まで考える。</h2>
    </div>
    <div class="msg">
      <p>プロジェクトを進める仕事と、自ら事業を運営する仕事。ルミセンズの支援は、その両方の視点を土台にしています。</p>
      <p>計画を立てても、情報がそろわなければ判断は進みません。ツールを入れても、業務の流れに合っていなければ定着しません。だからこそ私たちは、目的と現場の状況を確かめながら、実行と改善を重ねます。</p>
    </div>
  </div>
</section>

<section class="sec soft">
  <div class="wrap">
    <div class="sec-head">
      <p class="label">Profile</p>
      <h2>代表プロフィール</h2>
    </div>
    <div class="profile">
      <div class="card">
        <img src="assets/mark-white.svg" alt="">
        <div class="role">代表 ／ CEO</div>
        <div class="name">川口 凌矢</div>
        <div class="en">RYOYA KAWAGUCHI</div>
      </div>
      <div>
        <p>システム開発会社で、官公庁向けを含むシステムの提案・導入に携わる。その後、フリーランスのコンサルタントとして、新規事業の立ち上げや基幹システム導入などのプロジェクトで PMO を担当。</p>
        <p>並行して、自ら越境 EC 事業を立ち上げ、受発注・顧客対応などの業務を外注化・手順書化し、生成 AI・GAS・API を使って自動化してきた。2026 年、ルミセンズ合同会社を設立。</p>
        <ul class="career">
          <li>新規事業・システム導入プロジェクトの推進（PMO）</li>
          <li>業務フローの見える化、手順書・管理表の整備</li>
          <li>生成 AI・GAS・API による業務の自動化</li>
          <li>越境 EC 事業の立ち上げと運営</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <p class="label">Company</p>
      <h2>会社概要</h2>
    </div>
    <table class="outline">
      <tr><th>商号</th><td>ルミセンズ合同会社（Lumiscends LLC）</td></tr>
      <tr><th>代表</th><td>川口 凌矢</td></tr>
      <tr><th>設立</th><td>2026年12月</td></tr>
      <tr><th>所在地</th><td>''' + ADDR.replace(" 東京都", "<br>東京都") + '''</td></tr>
      <tr><th>法人番号</th><td>7010003053608</td></tr>
      <tr><th>事業内容</th><td><ul>
        <li>経営及び情報システムに関するコンサルティング</li>
        <li>AI その他の情報技術の導入支援・研修</li>
        <li>業務システムの企画・開発・運用支援</li>
        <li>電子商取引の運営支援、受発注・顧客対応等の事務代行</li>
      </ul></td></tr>
      <tr><th>お問い合わせ</th><td><a href="contact.html">お問い合わせページ</a>をご覧ください。</td></tr>
    </table>
    <p class="credit" style="margin-top:36px">本サイトの写真はイメージです。写真提供：<a href="https://unsplash.com/photos/white-glass-building-o3-83p3MeRc">Unsplash</a>、<a href="https://unsplash.com/photos/person-in-white-dress-shirt-holding-white-paper-lbO1iCnbTW0">Unsplash</a></p>
  </div>
</section>
''' + CTA + FOOT

# ---------------- お問い合わせ ----------------
CONTACT = head("お問い合わせ｜ルミセンズ合同会社",
               "ルミセンズ合同会社へのご相談・お見積りのご依頼は、メールで承ります。") + header("contact") + page_head("お問い合わせ", "ご相談・お見積りのご依頼は、メールで承ります。", "お問い合わせ") + f'''
<section class="sec">
  <div class="wrap">
    <div class="contact-box">
      <p class="sec-head" style="margin:0"><span class="label" style="justify-content:center">Contact</span></p>
      <p style="margin:0;color:var(--sub)">メールアドレス</p>
      <p class="mail">{MAIL}</p>
      <a class="btn btn-navy" href="mailto:{MAIL}?subject=%E3%81%8A%E5%95%8F%E3%81%84%E5%90%88%E3%82%8F%E3%81%9B">メールで問い合わせる <span class="arrow">→</span></a>
      <p class="note">内容を確認のうえ、担当よりご返信いたします。</p>
    </div>
    <ul class="checklist">
      <li>会社名・お名前</li>
      <li>ご相談の内容（分かる範囲で構いません）</li>
      <li>ご希望の時期やご予算（決まっていれば）</li>
      <li>打ち合わせのご希望（オンライン・訪問）</li>
    </ul>
    <p class="note" style="max-width:780px;margin:22px auto 0">上の項目をメールに書いていただくと、ご返信がスムーズです。いただいた情報は、お問い合わせへの対応にのみ使用します。</p>
  </div>
</section>
''' + FOOT

for name, html in [("index.html", INDEX), ("services.html", SERVICES), ("company.html", COMPANY), ("contact.html", CONTACT)]:
    with open(os.path.join(D, name), "w", encoding="utf-8") as f:
        f.write(html)
    print("書き出し:", name, len(html))
