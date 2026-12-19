# ルミセンズ合同会社 HP v3（白地に黒の文字・本体は index.html の1ページ）
# 使い方: python3 build.py
import os
D = os.path.dirname(os.path.abspath(__file__))
MAIL = "info@lumiscends.com"
ADDR = "〒104-0061 東京都中央区銀座一丁目12番4号 N&amp;E BLD. 7階"

def page(title, desc, body, path=""):
    return f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://lumiscends.com/{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="icon" href="assets/favicon.png">
<link rel="stylesheet" href="style.css?v=7.3">
</head>
<body>
<header><div class="w">
  <a class="logo" href="./"><img src="assets/mark.svg" alt=""><span>ルミセンズ合同会社</span></a>
  <nav><a href="./#work"><span>お手伝いできること</span><small>Service</small></a><a href="./#price"><span>進め方と料金</span><small>Price</small></a><a href="./#works"><span>これまでの領域</span><small>Career</small></a><a href="./#company"><span>代表より</span><small>Message</small></a><a href="./#faq"><span>よくある質問</span><small>FAQ</small></a><a class="navcta" href="./#contact">無料相談</a></nav>
</div></header>
{body}
<footer><div class="w"><span>© 2026 ルミセンズ合同会社</span><a href="privacy.html">個人情報の取り扱い</a></div></footer>
<script>
(function(){{if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var els=document.querySelectorAll('section .w, .facts .w');document.documentElement.classList.add('js');
var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target);}}}});}},{{rootMargin:'0px 0px -8% 0px'}});
els.forEach(function(el){{el.classList.add('rv');io.observe(el);}});
var cs=document.querySelectorAll('.cnt');var io2=new IntersectionObserver(function(es){{es.forEach(function(e){{if(!e.isIntersecting)return;io2.unobserve(e.target);var el=e.target,to=+el.dataset.to,t0=null;function st(t){{if(!t0)t0=t;var k=Math.min(1,(t-t0)/1200);el.textContent=Math.round(to*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(st);}}el.textContent='0';requestAnimationFrame(st);}});}},{{threshold:.6}});cs.forEach(function(c){{io2.observe(c);}});}})();
</script>
</body>
</html>
'''

INDEX = page("ルミセンズ合同会社", "毎日くり返す仕事を、人が休んでも回る仕組みに。小さな会社の業務の整理と AI・自動化をお手伝いします。", f'''
<main>
<div class="lead"><div class="w hero">
  <div>
    <p class="eyebrow">小さな会社の業務改善と AI・自動化</p>
    <h1><span class="nb">毎日くり返す仕事を、</span><br><span class="nb">人が休んでも回る</span><em class="nb">仕組みに。</em></h1>
    <p>ルミセンズ合同会社は、小さな会社の業務を書き出して整え、AI とスプレッドシートで手作業を減らす会社です。大きなシステムは入れず、いまお使いの道具から始めます。</p>
    <p class="cta"><a class="btn" href="mailto:{MAIL}?subject=%E7%84%A1%E6%96%99%E7%9B%B8%E8%AB%87%E3%81%AE%E3%81%94%E4%BE%9D%E9%A0%BC">無料相談（30分）を申し込む</a><a class="tlink" href="#price">進め方と料金を見る</a></p>
    <p class="cta-note">お試し 10万円〜／月額 5万円〜（税別）</p>
  </div>
  <figure class="hero-fig sys" aria-label="仕組みにした後の流れの例。注文や問い合わせが自動で表へ入り、毎朝の集計が届き、人は確認と判断だけをする">
    <div class="sys-h"><span class="live"></span><span class="mono">仕組みにした後の流れ（例）</span></div>
    <ol class="pipe">
      <li style="--i:0"><code>MAIL / FORM</code><b>注文・問い合わせが届く</b></li>
      <li style="--i:1"><code>GAS / API</code><b>自動で表へ入る</b></li>
      <li style="--i:2"><code>SHEETS</code><b>毎朝の集計が届く</b></li>
      <li style="--i:3"><code>HUMAN</code><b>人は確認と判断だけ</b></li>
    </ol>
    <table class="mini" aria-hidden="true">
      <thead><tr><th>受付</th><th>内容</th><th>状態</th></tr></thead>
      <tbody>
        <tr style="--r:0"><td class="mono">09:02</td><td>注文（メール）</td><td><span class="st ok">表へ転記</span></td></tr>
        <tr style="--r:1"><td class="mono">09:15</td><td>問い合わせ（フォーム）</td><td><span class="st ai">AI が下書き</span></td></tr>
        <tr style="--r:2"><td class="mono">09:31</td><td>注文（EC 画面）</td><td><span class="st ok">表へ転記</span></td></tr>
      </tbody>
    </table>
  </figure>
</div></div>

<div class="facts"><div class="w">
  <dl>
    <div><dt>問い合わせ数の削減</dt><dd><small>約</small><span class="cnt" data-to="8">8</span><small>割</small></dd><p>大手エネルギー会社の問い合わせ窓口</p></div>
    <div><dt>担当案件の最高落札額</dt><dd><small>約</small><span class="cnt" data-to="6">6</span><small>億円</small></dd><p>官公庁・防衛関連の大型案件</p></div>
    <div><dt>自社 EC の運営</dt><dd><span class="cnt" data-to="7">7</span><small>か国</small></dd><p>手順書づくりと外注化、AI での自動化</p></div>
  </dl>
</div></div>

<section><div class="w">
  <p class="en">Case</p><h2>たとえば、こう変わります</h2>
  <p class="sub">よくあるご相談を、例として並べました。どこから手を付けるかは、無料相談でいっしょに決めます。</p>
  <div class="ba">
    <div class="ba-h"><span>いま</span><span>仕組みにした後</span></div>
    <div class="ba-r"><div><b>毎月の集計</b>いくつもの表から数字を集めて、手で足している</div><div>表が自動でまとまり、月初には集計が出来上がっている</div></div>
    <div class="ba-r"><div><b>受注の転記</b>メールや注文の画面を見ながら、管理表へ書き写している</div><div>注文が入ると管理表に行が増え、人は中身を確かめるだけ</div></div>
    <div class="ba-r"><div><b>お客様への返信</b>似た質問に、毎回いちから返事を書いている</div><div>AI が返事の下書きを作り、人が確かめて送る</div></div>
    <div class="ba-r"><div><b>担当の休み</b>やり方がその人の頭の中にしかない</div><div>手順書があり、ほかの人や外注先でも同じように回る</div></div>
  </div>
</div></section>

<section id="work"><div class="w">
  <p class="en">Service</p><h2>お手伝いできること</h2>
  <div class="svc">
    <div><h3>業務の整理と手順書づくり</h3><p>受発注・顧客対応・集計など、毎日くり返す仕事の流れを書き出し、手順と担当を決め直します。外注に出せる形まで整えます。</p></div>
    <div><h3>AI・自動化の導入</h3><p>生成 AI、スプレッドシート、GAS、各種 API を組み合わせて、転記や集計などの手作業を減らします。小さく試してから広げます。</p></div>
    <div><h3>IT 顧問</h3><p>社内に IT の担当がいない会社の相談役です。ツールやサービスの選び方、業者の見積もりの読み方、AI の使い方や社内の決まりづくりなどを、月額で継続してご相談いただけます。</p></div>
    <div><h3>プロジェクトの推進（PMO）</h3><p>新規事業やシステム導入のプロジェクトで、工程と課題の管理、会議の進行、関係者との調整を受け持ちます。</p></div>
  </div>
  <p class="scope-line"><b>お受けしないこと</b>大きなシステム開発の一括請負／常駐での作業</p>
</div></section>

<section id="tech"><div class="w">
  <p class="en">Technology</p><h2>使う道具と、仕組みの組み立て</h2>
  <p class="sub">新しいシステムは買わず、いまお使いの道具をつないで動かします。</p>
  <div class="layers">
    <div style="--i:0"><code>INPUT</code><b>集める</b><small>メール・フォーム・注文画面</small></div>
    <div style="--i:1"><code>FLOW</code><b>つなぐ</b><small>GAS・各種 API</small></div>
    <div style="--i:2"><code>DATA</code><b>貯める</b><small>スプレッドシート・Excel</small></div>
    <div style="--i:3"><code>AI</code><b>下書きする</b><small>生成 AI</small></div>
    <div style="--i:4"><code>HUMAN</code><b>確かめる</b><small>通知を見て人が判断</small></div>
  </div>
  <div class="tbl-wrap"><table class="tools">
    <thead><tr><th>種類</th><th>道具の例</th><th>使う場面</th></tr></thead>
    <tbody>
      <tr><td>表計算</td><td>Google スプレッドシート・Excel</td><td>台帳・集計・一覧</td></tr>
      <tr><td>自動化</td><td>Google Apps Script（GAS）・各種 API</td><td>転記・集計・通知を自動で回す</td></tr>
      <tr><td>生成 AI</td><td>ChatGPT・Claude など</td><td>返信の下書き・問い合わせの分類・要約</td></tr>
      <tr><td>見える化</td><td>Power BI・スプレッドシートのグラフ</td><td>売上や作業の数字を毎朝見られる形に</td></tr>
      <tr><td>共有</td><td>Google ドライブ・手順書</td><td>担当が替わっても回るように残す</td></tr>
    </tbody>
  </table></div>
  <p class="note">道具は例です。いまお使いのものを優先し、合わないものは無理に入れません。</p>
</div></section>

<section id="price"><div class="w">
  <p class="en">Price</p><h2>進め方と料金</h2>
  <ol class="tl">
    <li><p class="tl-n">はじめに</p><h3>無料相談</h3><p class="tl-y">0円<small>30分</small></p><p>いまの仕事の流れと、困っていることをお聞きします。オンラインで行います。</p></li>
    <li><p class="tl-n">1か月</p><h3>お試し</h3><p class="tl-y">10万円〜</p><p>聞き取り（2回）→ 仕事の流れを図にする → 減らせる所の一覧 → そのうち1つを、実際に動く形にしてお渡しします。</p></li>
    <li><p class="tl-n">その後</p><h3>月額の伴走</h3><p class="tl-y">月5万円〜</p><p>動かした仕組みの見回り、小さな改善、手順書の更新を続けます。月に1回、何がどれだけ減ったかをご報告します。</p></li>
  </ol>
  <p class="note">金額は税別です。生成 AI などのツールの利用料は別にかかります。いまお使いの道具（Google Workspace・Excel など）を優先して使います。IT 顧問とプロジェクトの進行管理（PMO）は、内容に合わせてお見積りします。</p>
</div></section>

<section id="works"><div class="w two">
  <div><p class="en">Career</p><h2>これまでに<br class="pc">携わった領域</h2><p class="side">お客様の名前は伏せています。</p></div>
  <ul class="wk">
    <li><span>官公庁・防衛関連</span>大手 SIer にて、大型案件の入札から納品・保守まで（最高落札額 約6億円）</li>
    <li><span>大手エネルギー会社</span>SAP 稼働後の問い合わせ窓口の統括。問い合わせを分類して FAQ を整え、問い合わせ数を約8割削減</li>
    <li><span>大手自動車メーカー</span>小型モビリティの新規事業の PMO。実証実験の運営と自治体との調整</li>
    <li><span>製造業の工場</span>生産スケジューラ導入の要件定義、Power BI での操業データの分析と課題の洗い出し</li>
    <li><span>インフラの維持管理会社</span>基幹システム刷新の PMO。全社へのヒアリング、業務フローの作成、システム選定の支援</li>
    <li><span>越境 EC（自社）</span>7か国・常時約500品目を運営。手順書づくりと外注化、AI・GAS・API での自動化</li>
  </ul>
</div></section>

<section id="company"><div class="w two">
  <div>
    <p class="en">Message</p><h2>代表より</h2>
    <p class="name">川口 凌矢<small>代表社員</small></p>
  </div>
  <div class="msg">
    <p>大手 SIer で、官公庁・防衛関連の大型案件を入札から納品まで担当しました。その後はコンサルタントとして、エネルギー・自動車・製造・インフラの各社で、新規事業や基幹システム導入のプロジェクトの PMO を務めています。SAP 稼働後の問い合わせ窓口では、問い合わせを分類して FAQ を整え、問い合わせ数を約8割減らしました。</p>
    <p>並行して、自分で越境 EC の事業を立ち上げ、7か国で常時約500品目を扱っています。注文や入金の情報を集めて利益の表へ自動で書き写す、お客様への返信を AI に下書きさせる、発送や問い合わせ対応を手順書にして外注に任せる。どれも、自分の事業で毎日使っている仕組みです。</p>
    <p><span class="nb">お客様に提案するのは、</span><span class="nb">こうして自分で使い、</span><span class="nb">効果を確かめたやり方だけです。</span></p>
  </div>
</div></section>

<section id="faq"><div class="w two">
  <div><p class="en">FAQ</p><h2>よくある質問</h2></div>
  <dl class="faq">
    <dt>小さい会社や個人事業でも頼めますか。</dt><dd>はい。1つの仕事から、小さく始められます。</dd>
    <dt>打合せはどのように行いますか。</dt><dd>オンラインが中心です。日時はご相談のうえ決めます。夕方以降や土曜日も承ります。</dd>
    <dt>社内の情報の扱いが心配です。</dt><dd>必要に応じて秘密保持契約を結びます。AI に入れてよい情報の決まりづくりからお手伝いします。</dd>
    <dt>相談役（IT 顧問）だけをお願いできますか。</dt><dd>はい。月に1回の打合せと、メールでのご相談から始められます。仕組みづくりまでお任せいただく場合は、はじめに1か月のお試しで、いまの仕事の流れを知るところから始めます。</dd>
  </dl>
</div></section>

<section><div class="w two">
  <div><p class="en">News</p><h2>お知らせ</h2></div>
  <ul class="news">
    <li><time>2026.12.19</time>ホームページを公開しました。</li>
    <li><time>2026.12</time>ルミセンズ合同会社を設立しました。</li>
  </ul>
</div></section>

<section><div class="w two">
  <div><p class="en">Company</p><h2>会社概要</h2></div>
  <dl class="co">
    <dt>商号</dt><dd>ルミセンズ合同会社（Lumiscends LLC）</dd>
    <dt>代表</dt><dd>川口 凌矢</dd>
    <dt>設立</dt><dd>2026年12月</dd>
    <dt>所在地</dt><dd>{ADDR}</dd>
    <dt>法人番号</dt><dd>7010003053608</dd>
  </dl>
</div></section>

<section id="contact" class="contact"><div class="w">
  <p class="en">Contact</p><h2>まずは30分、いまの仕事の流れを<br class="pc">お聞かせください。</h2>
  <p>ご相談・お見積りはメールでお寄せください。会社名、お困りの仕事、ご希望の日時をお書きいただくと、話が早く進みます。</p>
  <p><a class="btn" href="mailto:{MAIL}?subject=%E7%84%A1%E6%96%99%E7%9B%B8%E8%AB%87%E3%81%AE%E3%81%94%E4%BE%9D%E9%A0%BC">無料相談を申し込む</a></p>
  <p class="mailtxt">{MAIL}</p>
  <p class="note">いただいた情報は、お問い合わせへの回答のためにだけ使います（<a href="privacy.html">個人情報の取り扱い</a>）。</p>
</div></section>
</main>''')

PRIVACY = page("個人情報の取り扱い｜ルミセンズ合同会社", "ルミセンズ合同会社の個人情報の取り扱いについて。", f'''
<main><section><div class="w doc">
  <h1 style="font-size:20px;font-weight:600;margin:0 0 24px">個人情報の取り扱い</h1>
  <p>ルミセンズ合同会社（以下「当社」）は、お預かりした個人情報を、個人情報の保護に関する法律その他の法令に従って取り扱います。</p>
  <h2>利用目的</h2>
  <p>お問い合わせへの回答、お見積り・ご契約・業務の遂行とそれに伴うご連絡、請求などの事務手続きのために使います。</p>
  <h2>第三者への提供</h2>
  <p>法令に基づく場合を除き、ご本人の同意なく第三者に提供しません。</p>
  <h2>開示・訂正・削除のご請求</h2>
  <p>ご本人からのご請求には、ご本人であることを確認のうえ、法令に従って対応します。</p>
  <h2>窓口</h2>
  <p>ルミセンズ合同会社　{MAIL}</p>
  <p class="note" style="margin-top:36px">2026年12月19日 制定</p>
</div></section></main>''', "privacy.html")

def redirect(to):
    return f'<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url={to}"><a href="{to}">移動しました</a>\n'

files = {"index.html": INDEX, "privacy.html": PRIVACY,
         "services.html": redirect("./#work"), "company.html": redirect("./#company"), "contact.html": redirect("./#contact")}
for n, h in files.items():
    with open(os.path.join(D, n), "w", encoding="utf-8") as f:
        f.write(h)
    print("書き出し:", n)
