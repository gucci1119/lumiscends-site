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
<link rel="stylesheet" href="style.css?v=8.7">
</head>
<body>
<header><div class="w">
  <a class="logo" href="./"><img src="assets/mark.svg" alt=""><span>ルミセンズ合同会社</span></a>
  <nav><a href="./#work"><span>お手伝いできること</span><small>Service</small></a><a href="./#price"><span>進め方と料金</span><small>Price</small></a><a href="./#ec"><span>自社の実践</span><small>Our EC</small></a><a href="./#works"><span>代表の経歴</span><small>Career</small></a><a href="./#faq"><span>よくある質問</span><small>FAQ</small></a><a class="navcta" href="./#contact">無料相談</a></nav>
</div></header>
{body}
<footer><div class="w"><span>© 2026 ルミセンズ合同会社</span><a href="privacy.html">個人情報の取り扱い</a></div></footer>
<script>
var f=document.getElementById('cf');if(f){{var mk=function(){{var t='';[].forEach.call(f.elements,function(el){{if(!el.name)return;t+='【'+el.name+'】'+(el.value||'')+'\\n';}});return t;}};
f.addEventListener('submit',function(e){{e.preventDefault();if(!f.reportValidity())return;var c=(f.elements['会社名'].value||'');location.href='mailto:{MAIL}?subject='+encodeURIComponent('無料相談のご依頼（'+c+'）')+'&body='+encodeURIComponent(mk());}});
f.querySelector('.cf-copy').addEventListener('click',function(){{var m=f.querySelector('.cf-msg');navigator.clipboard.writeText('宛先：{MAIL}\\n件名：無料相談のご依頼\\n\\n'+mk()).then(function(){{m.textContent='コピーしました';}},function(){{m.textContent='コピーできませんでした';}});}});}}
(function(){{if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var els=document.querySelectorAll('section .w, .facts .w');document.documentElement.classList.add('js');
var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target);}}}});}},{{rootMargin:'0px 0px -8% 0px'}});
els.forEach(function(el){{el.classList.add('rv');io.observe(el);}});
var cs=document.querySelectorAll('.cnt');var io2=new IntersectionObserver(function(es){{es.forEach(function(e){{if(!e.isIntersecting)return;io2.unobserve(e.target);var el=e.target,to=+el.dataset.to,t0=null;function st(t){{if(!t0)t0=t;var k=Math.min(1,(t-t0)/1200);el.textContent=Math.round(to*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(st);}}el.textContent='0';requestAnimationFrame(st);}});}},{{threshold:.6}});cs.forEach(function(c){{io2.observe(c);}});}})();
</script>
</body>
</html>
'''

INDEX = page("ルミセンズ合同会社", "毎日くり返す仕事を、人が休んでも回る仕組みに。業務の棚卸しから現場との合意づくり、AI・IT の定着まで伴走するコンサルティング会社です。", f'''
<main>
<div class="lead dark"><div class="w hero">
  <div class="hero-t">
    <p class="eyebrow">業務改革と AI・IT 活用の伴走</p>
    <h1><span class="nb">毎日くり返す仕事を、</span><br><span class="nb">人が休んでも回る</span><span class="nb">仕組みに。</span></h1>
    <p class="lede">ツールを入れて終わり、にはしません。業務の棚卸しから始め、現場に入り込み、業界の慣習や社内の事情まで踏まえて合意をつくる。AI と IT が仕事に根づくまで、最後まで伴走します。</p>
    <p class="cta"><a class="btn" href="#contact">無料相談（30分）を申し込む</a><a class="tlink" href="#price">進め方と料金</a></p>
    <p class="cta-note">お試し 10万円〜／月額 5万円〜（税別）</p>
  </div>
</div></div>

<div class="facts"><div class="w">
  <p class="facts-h">代表が自分で運営している越境 EC</p>
  <dl>
    <div><dt>運営の開始</dt><dd><span>2020</span><small>年から</small></dd></div>
    <div><dt>販売している国</dt><dd><span class="cnt" data-to="7">7</span><small>か国</small></dd></div>
    <div><dt>常時の出品</dt><dd><small>約</small><span class="cnt" data-to="500">500</span><small>品目</small></dd></div>
  </dl>
</div></div>

<section class="why-s"><div class="w">
  <div class="sh"><span class="no">01</span><span class="en">Our Approach</span></div>
  <h2><span class="nb">AI を入れる前に、</span><span class="nb">仕事と人に向き合う。</span></h2>
  <p class="sub"><span class="nb">「AI で効率化」をうたう提案は増えました。</span><span class="nb">それでも現場で使われずに終わるのは、</span><span class="nb">仕事の実態と、人の事情を見ていないからです。</span></p>
  <ol class="why">
    <li><div class="ill">
      <svg viewBox="0 0 240 140" role="img" aria-label="業務を書き出して、残す物とやめる物に分ける図">
      <rect x="60" y="14" width="120" height="120" rx="6" fill="#fff" stroke="#142642" stroke-width="2.5" class="d" pathLength="1" style="--dl:0.00s"/>
      <rect x="98" y="7" width="44" height="14" rx="3" fill="#142642"/>
      <rect x="74" y="36" width="15" height="15" rx="2" fill="none" stroke="#142642" stroke-width="2"/>
      <path d="M100 44 H164" fill="none" stroke="#c9d0dc" stroke-width="6" stroke-linecap="round" class="d" pathLength="1" style="--dl:0.30s"/>
      <path d="M76.5 44 l4.5 4.5 l8.5 -10" fill="none" stroke="#E8B03A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" class="d" pathLength="1" style="--dl:1.10s"/>
      <rect x="74" y="60" width="15" height="15" rx="2" fill="none" stroke="#142642" stroke-width="2"/>
      <path d="M100 68 H150" fill="none" stroke="#c9d0dc" stroke-width="6" stroke-linecap="round" class="d" pathLength="1" style="--dl:0.48s"/>
      <path d="M95 68 H158" fill="none" stroke="#142642" stroke-width="2" class="d" pathLength="1" style="--dl:1.30s"/>
      <rect x="74" y="84" width="15" height="15" rx="2" fill="none" stroke="#142642" stroke-width="2"/>
      <path d="M100 92 H158" fill="none" stroke="#c9d0dc" stroke-width="6" stroke-linecap="round" class="d" pathLength="1" style="--dl:0.66s"/>
      <path d="M76.5 92 l4.5 4.5 l8.5 -10" fill="none" stroke="#E8B03A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" class="d" pathLength="1" style="--dl:1.40s"/>
      <rect x="74" y="108" width="15" height="15" rx="2" fill="none" stroke="#142642" stroke-width="2"/>
      <path d="M100 116 H142" fill="none" stroke="#c9d0dc" stroke-width="6" stroke-linecap="round" class="d" pathLength="1" style="--dl:0.84s"/>
      <path d="M76.5 116 l4.5 4.5 l8.5 -10" fill="none" stroke="#E8B03A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" class="d" pathLength="1" style="--dl:1.55s"/>
      </svg>
      </div><b>01</b><h3>棚卸しから始める</h3><p>いきなりツールを選びません。誰が・いつ・何を・なぜしているかを一つずつ書き出し、変える所と残す所を見極めてから手を付けます。</p></li>
    <li><div class="ill">
      <svg viewBox="0 0 240 140" role="img" aria-label="三人の線が真ん中の合意に集まる図">
      <path d="M58 52 L101 60" fill="none" stroke="#142642" stroke-width="2.5" stroke-linecap="round" class="d" pathLength="1" style="--dl:0.20s"/>
      <path d="M182 52 L139 60" fill="none" stroke="#142642" stroke-width="2.5" stroke-linecap="round" class="d" pathLength="1" style="--dl:0.45s"/>
      <path d="M120 100 L120 81" fill="none" stroke="#142642" stroke-width="2.5" stroke-linecap="round" class="d" pathLength="1" style="--dl:0.70s"/>
      <circle cx="38" cy="40" r="9" fill="#fff" stroke="#142642" stroke-width="2.5"/>
      <path d="M23 67 a15 13 0 0 1 30 0" fill="none" stroke="#142642" stroke-width="2.5" stroke-linecap="round"/>
      <circle cx="202" cy="40" r="9" fill="#fff" stroke="#142642" stroke-width="2.5"/>
      <path d="M187 67 a15 13 0 0 1 30 0" fill="none" stroke="#142642" stroke-width="2.5" stroke-linecap="round"/>
      <circle cx="120" cy="108" r="9" fill="#fff" stroke="#142642" stroke-width="2.5"/>
      <path d="M105 135 a15 13 0 0 1 30 0" fill="none" stroke="#142642" stroke-width="2.5" stroke-linecap="round"/>
      <circle cx="120" cy="62" r="18" fill="#E8B03A" class="f" style="--dl:.95s"/>
      <path d="M111 62 l6 6 l12 -13" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" class="d" pathLength="1" style="--dl:1.25s"/>
      </svg>
      </div><b>02</b><h3>現場に入り込み、合意をつくる</h3><p>外から提案書を渡して終わりにはしません。現場の方と何度も話し、経営と現場、部署と部署のあいだで納得のいく形を一緒につくります。</p></li>
    <li><div class="ill">
      <svg viewBox="0 0 240 140" role="img" aria-label="水面の下の見えない部分まで光を当てる図">
      <path d="M100 46 L78 70 L68 100 L90 128 L152 132 L178 102 L170 72 L148 46 Z" fill="#eef1f6" stroke="#142642" stroke-width="2"/>
      <path d="M100 46 L114 22 L124 32 L134 16 L148 46 Z" fill="#fff" stroke="#142642" stroke-width="2.5" stroke-linejoin="round"/>
      <path d="M8 46 H232" fill="none" stroke="#c9d0dc" stroke-width="2"/>
      <path d="M82 74 H166" fill="none" stroke="#c9d0dc" stroke-width="2" class="d" pathLength="1" style="--dl:0.20s"/>
      <path d="M74 98 H172" fill="none" stroke="#c9d0dc" stroke-width="2" class="d" pathLength="1" style="--dl:0.35s"/>
      <path d="M90 120 H158" fill="none" stroke="#c9d0dc" stroke-width="2" class="d" pathLength="1" style="--dl:0.50s"/>
      <path d="M124 2 V126" fill="none" stroke="#E8B03A" stroke-width="3" stroke-linecap="round" class="d" pathLength="1" style="--dl:0.80s"/>
      <circle cx="124" cy="74" r="4.5" fill="#E8B03A" class="f" style="--dl:1.20s"/>
      <circle cx="124" cy="98" r="4.5" fill="#E8B03A" class="f" style="--dl:1.40s"/>
      <circle cx="124" cy="120" r="4.5" fill="#E8B03A" class="f" style="--dl:1.60s"/>
      </svg>
      </div><b>03</b><h3>業界と社内の事情まで汲む</h3><p>マニュアル通りに進むのは、仕組みの整った大企業だけです。業界の慣習、取引先との関係、社内のしがらみ。泥臭い部分も前提にして、続けられる形を選びます。</p></li>
  </ol>
</div></div></section>

<section><div class="w">
  <div class="sh"><span class="no">02</span><span class="en">Case</span></div>
  <h2>たとえば、こう変わります</h2>
  <p class="sub"><span class="nb">よくあるご相談を、例として並べました。</span><span class="nb">どこから手を付けるかは、無料相談でいっしょに決めます。</span></p>
  <table class="tb cmp">
    <thead><tr><th>仕事</th><th>いま</th><th>仕組みにした後</th></tr></thead>
    <tbody>
      <tr><th>毎月の集計</th><td data-l="いま">いくつもの表から数字を集めて、手で足している</td><td data-l="後">表が自動でまとまり、月初には集計が出来上がっている</td></tr>
      <tr><th>受注の転記</th><td data-l="いま">メールや注文の画面を見ながら、管理表へ書き写している</td><td data-l="後">注文が入ると管理表に行が増え、人は中身を確かめるだけ</td></tr>
      <tr><th>お客様への返信</th><td data-l="いま">似た質問に、毎回いちから返事を書いている</td><td data-l="後">AI が返事の下書きを作り、人が確かめて送る</td></tr>
      <tr><th>担当の休み</th><td data-l="いま">やり方がその人の頭の中にしかない</td><td data-l="後">手順書があり、ほかの人や外注先でも同じように回る</td></tr>
    </tbody>
  </table>
</div></section>

<section id="work" class="paper"><div class="w">
  <div class="sh"><span class="no">03</span><span class="en">Service</span></div>
  <h2>お手伝いできること</h2>
  <div class="svc">
    <div><span class="k">A</span><h3>業務の整理と手順書づくり</h3><p>受発注・顧客対応・集計など、毎日くり返す仕事の流れを書き出し、手順と担当を決め直します。外注に出せる形まで整えます。</p></div>
    <div><span class="k">B</span><h3>AI・自動化の導入</h3><p>生成 AI、スプレッドシート、GAS、各種 API を組み合わせて、転記や集計などの手作業を減らします。小さく試してから広げます。</p></div>
    <div><span class="k">C</span><h3>IT 顧問</h3><p>社内に IT の担当がいない会社の相談役です。ツールの選び方、業者の見積もりの読み方、AI の使い方や社内の決まりづくりを、月額で継続してご相談いただけます。</p></div>
    <div><span class="k">D</span><h3>プロジェクトの推進（PMO）</h3><p>新規事業やシステム導入のプロジェクトで、工程と課題の管理、会議の進行、関係者との調整を受け持ちます。</p></div>
  </div>
  <p class="scope-line"><b>お受けしないこと</b>大きなシステム開発の一括請負／常駐での作業</p>
</div></section>

<section id="tech"><div class="w">
  <div class="sh"><span class="no">04</span><span class="en">Tools</span></div>
  <h2>新しいシステムは買わず、<br class="pc">いまの道具をつないで動かします</h2>
  <table class="tb tools">
    <thead><tr><th>種類</th><th>道具の例</th><th>使う場面</th></tr></thead>
    <tbody>
      <tr><th>表計算</th><td data-l="道具">Google スプレッドシート・Excel</td><td data-l="場面">台帳・集計・一覧</td></tr>
      <tr><th>自動化</th><td data-l="道具">Google Apps Script（GAS）・各種 API</td><td data-l="場面">転記・集計・通知を自動で回す</td></tr>
      <tr><th>生成 AI</th><td data-l="道具">ChatGPT・Claude など</td><td data-l="場面">返信の下書き・問い合わせの分類・要約</td></tr>
      <tr><th>見える化</th><td data-l="道具">Power BI・スプレッドシートのグラフ</td><td data-l="場面">売上や作業の数字を毎朝見られる形に</td></tr>
      <tr><th>共有</th><td data-l="道具">Google ドライブ・手順書</td><td data-l="場面">担当が替わっても回るように残す</td></tr>
    </tbody>
  </table>
  <p class="note">道具は例です。いまお使いのものを優先し、合わないものは無理に入れません。</p>
</div></section>

<section id="price" class="paper"><div class="w">
  <div class="sh"><span class="no">05</span><span class="en">Price</span></div>
  <h2>最初の1か月で効果を確かめてから、<br class="pc">続けるかを決められます</h2>
  <figure class="stair" aria-label="1か月のお試しで進めること。書き出す、選ぶ、動かす、残すの4段">
    <figcaption>1か月のお試しで進めること</figcaption>
    <ol>
      <li style="--i:1"><span class="n">01</span><b>書き出す</b><small>いまの仕事の流れ</small></li>
      <li style="--i:2"><span class="n">02</span><b>選ぶ</b><small>減らせる所の一覧</small></li>
      <li style="--i:3"><span class="n">03</span><b>動かす</b><small>仕組みを1つ</small></li>
      <li style="--i:4"><span class="n">04</span><b>残す</b><small>手順書と続け方</small></li>
    </ol>
  </figure>
  <ol class="plan">
    <li style="--i:1"><p class="pl-n">STEP 1　はじめに</p><h3>無料相談</h3><p class="pl-y">0<small>円・30分</small></p><p>いまの仕事の流れと、困っていることをお聞きします。オンラインで行います。</p></li>
    <li style="--i:2"><p class="pl-n">STEP 2　1か月</p><h3>お試し</h3><p class="pl-y">10<small>万円〜</small></p><p>聞き取り（2回）のあと、仕事の流れの図と減らせる所の一覧を作り、そのうち1つを実際に動く形にしてお渡しします。</p></li>
    <li style="--i:3"><p class="pl-n">STEP 3　その後</p><h3>月額の伴走</h3><p class="pl-y">5<small>万円〜／月</small></p><p>動かした仕組みの見回り、小さな改善、手順書の更新を続けます。月に1回、何がどれだけ減ったかをご報告します。</p></li>
  </ol>
  <p class="note">金額は税別です。生成 AI などのツールの利用料は別にかかります。IT 顧問とプロジェクトの進行管理（PMO）は、内容に合わせてお見積りします。</p>
</div></section>

<section id="ec"><div class="w">
  <div class="sh"><span class="no">06</span><span class="en">Our own EC</span></div>
  <h2>ご提案するのは、自分の事業で<br class="pc">毎日使っている仕組みです</h2>
  <p class="sub">代表は 2020年から、国内と海外のモールで物販と越境 EC を運営しています。</p>
  <table class="tb ec">
    <thead><tr><th>販路</th><th>地域</th><th>取り組み</th></tr></thead>
    <tbody>
      <tr><th>Shopee</th><td data-l="地域">東南アジア・台湾・ブラジルの7か国</td><td data-l="取り組み">複数の店舗を運営。注文・入金・利益の集計を自動化</td></tr>
      <tr><th>eBay</th><td data-l="地域">北米ほか</td><td data-l="取り組み">海外のお客様への出品と発送</td></tr>
      <tr><th>Coupang</th><td data-l="地域">韓国</td><td data-l="取り組み">韓国向けの出品と発送</td></tr>
      <tr><th>Shopify</th><td data-l="地域">海外</td><td data-l="取り組み">自社の通販サイト</td></tr>
      <tr><th>Amazon・メルカリ・ヤフオク</th><td data-l="地域">日本</td><td data-l="取り組み">国内の販売と仕入れ</td></tr>
    </tbody>
  </table>
  <ul class="own">
    <li><b>集計の自動化</b>注文と入金の情報を集め、利益の表へ自動で書き写す</li>
    <li><b>AI の下書き</b>お客様への返信を AI が下書きし、人が確かめて送る</li>
    <li><b>手順書と外注</b>発送や問い合わせ対応を手順書にして、外注に任せる</li>
  </ul>
</div></section>

<section id="works" class="paper"><div class="w two">
  <div><div class="sh"><span class="no">07</span><span class="en">Career</span></div><h2>代表の経歴</h2><p class="side">会社員と、フリーランスの PMO・コンサルタントとして参加したプロジェクトです。お客様の名前は伏せています。</p></div>
  <ul class="wk">
    <li><span>大手 SIer（会社員）</span>官公庁・防衛関連の案件で、PMO と法人営業。入札の準備から納品・保守まで</li>
    <li><span>エネルギー</span>SAP 稼働後の問い合わせ窓口の運営。問い合わせを分類して FAQ を整え、問い合わせ数を約8割削減</li>
    <li><span>自動車</span>小型モビリティの新規事業の PMO。実証実験の運営と自治体との調整</li>
    <li><span>製造</span>生産スケジューラ導入の要件定義、Power BI での操業データの分析</li>
    <li><span>インフラの維持管理</span>基幹システム刷新の PMO。全社へのヒアリングと業務フローの作成</li>
  </ul>
</div></section>

<section id="company"><div class="w two">
  <div>
    <div class="sh"><span class="no">08</span><span class="en">Message</span></div><h2>代表より</h2>
    <p class="name">川口 凌矢<small>代表社員</small></p>
  </div>
  <div class="msg">
    <p>大手 SIer で官公庁・防衛関連の案件に携わったあと、フリーランスの PMO・コンサルタントとして、エネルギー・自動車・製造・インフラの各社のプロジェクトに参加してきました。</p>
    <p>並行して、自分で越境 EC の事業を運営しています。注文や入金の情報を利益の表へ自動で書き写す、お客様への返信を AI に下書きさせる、発送や問い合わせ対応を手順書にして外注に任せる。どれも、自分の事業で毎日使っている仕組みです。</p>
    <p><span class="nb">お客様に提案するのは、</span><span class="nb">こうして自分で使い、</span><span class="nb">効果を確かめたやり方だけです。</span></p>
  </div>
</div></section>

<section id="faq" class="paper"><div class="w two">
  <div><div class="sh"><span class="no">09</span><span class="en">FAQ</span></div><h2>よくある質問</h2></div>
  <dl class="faq">
    <dt>小さい会社や個人事業でも頼めますか。</dt><dd>はい。1つの仕事から、小さく始められます。</dd>
    <dt>打合せはどのように行いますか。</dt><dd>オンラインが中心です。日時はご相談のうえ決めます。夕方以降や土曜日も承ります。</dd>
    <dt>社内の情報の扱いが心配です。</dt><dd>必要に応じて秘密保持契約を結びます。AI に入れてよい情報の決まりづくりからお手伝いします。</dd>
    <dt>相談役（IT 顧問）だけをお願いできますか。</dt><dd>はい。月に1回の打合せと、メールでのご相談から始められます。</dd>
  </dl>
</div></section>

<section><div class="w two">
  <div><div class="sh"><span class="no">10</span><span class="en">Company</span></div><h2>会社概要</h2></div>
  <div>
  <dl class="co">
    <dt>商号</dt><dd>ルミセンズ合同会社（Lumiscends LLC）</dd>
    <dt>代表</dt><dd>川口 凌矢</dd>
    <dt>設立</dt><dd>2026年12月</dd>
    <dt>所在地</dt><dd>{ADDR}</dd>
    <dt>法人番号</dt><dd>7010003053608</dd>
  </dl>
  <ul class="news">
    <li><time>2026.12.19</time>ホームページを公開しました。</li>
    <li><time>2026.12</time>ルミセンズ合同会社を設立しました。</li>
  </ul>
  </div>
</div></section>

<section id="contact" class="contact"><div class="w">
  <div class="sh"><span class="no">11</span><span class="en">Contact</span></div>
  <h2>まずは30分、いまの仕事の流れを<br class="pc">お聞かせください</h2>
  <p>下の欄に入れて「メールの画面を開く」を押すと、入れた内容が入ったメールが開きます。そのまま送ってください。わかる所だけで大丈夫です。</p>
  <form id="cf" class="cf" action="mailto:{MAIL}" method="post" enctype="text/plain">
    <label><span>会社名<em>必須</em></span><input name="会社名" required placeholder="例：株式会社ルミ商事（個人事業の方は屋号）"></label>
    <label><span>お名前<em>必須</em></span><input name="お名前" required placeholder="例：山田 太郎" autocomplete="name"></label>
    <label><span>お電話<i>任意</i></span><input name="お電話" type="tel" placeholder="例：03-1234-5678" autocomplete="tel"></label>
    <label><span>ご相談したいこと</span><select name="ご相談したいこと"><option>まだ決まっていない</option><option>業務の整理と手順書づくり</option><option>AI・自動化の導入</option><option>IT 顧問</option><option>プロジェクトの推進（PMO）</option></select></label>
    <label class="full"><span>お困りの仕事<em>必須</em></span><textarea name="お困りの仕事" required rows="4" placeholder="例：毎月の売上の集計に、2人で2日かかっています。注文はメールと EC の画面の2か所から来ます。"></textarea></label>
    <label><span>いまお使いの道具<i>任意</i></span><input name="いまお使いの道具" placeholder="例：Excel、Google スプレッドシート、freee"></label>
    <label><span>ご希望の日時<i>任意</i></span><input name="ご希望の日時" placeholder="例：平日の18時以降、土曜の午前"></label>
    <div class="full cf-act"><button class="btn btn-y" type="submit">メールの画面を開く</button><button class="cf-copy" type="button">文面をコピーする</button><span class="cf-msg" aria-live="polite"></span></div>
  </form>
  <p class="mailtxt-l">メールの画面が開かない場合は、「文面をコピーする」を押して <a href="mailto:{MAIL}?subject=%E7%84%A1%E6%96%99%E7%9B%B8%E8%AB%87%E3%81%AE%E3%81%94%E4%BE%9D%E9%A0%BC&body=%E3%80%90%E4%BC%9A%E7%A4%BE%E5%90%8D%E3%80%91%0A%E3%80%90%E3%81%8A%E5%90%8D%E5%89%8D%E3%80%91%0A%E3%80%90%E3%81%8A%E9%9B%BB%E8%A9%B1%EF%BC%88%E4%BB%BB%E6%84%8F%EF%BC%89%E3%80%91%0A%E3%80%90%E3%81%94%E7%9B%B8%E8%AB%87%E3%81%97%E3%81%9F%E3%81%84%E3%81%93%E3%81%A8%E3%80%91%E6%A5%AD%E5%8B%99%E3%81%AE%E6%95%B4%E7%90%86%EF%BC%8FAI%E3%83%BB%E8%87%AA%E5%8B%95%E5%8C%96%EF%BC%8FIT%20%E9%A1%A7%E5%95%8F%EF%BC%8FPMO%EF%BC%8F%E3%81%BE%E3%81%A0%E6%B1%BA%E3%81%BE%E3%81%A3%E3%81%A6%E3%81%84%E3%81%AA%E3%81%84%0A%E3%80%90%E3%81%8A%E5%9B%B0%E3%82%8A%E3%81%AE%E4%BB%95%E4%BA%8B%E3%80%91%E4%BE%8B%EF%BC%9A%E6%AF%8E%E6%9C%88%E3%81%AE%E5%A3%B2%E4%B8%8A%E3%81%AE%E9%9B%86%E8%A8%88%E3%81%AB%E3%80%812%E6%97%A5%E3%81%8B%E3%81%8B%E3%81%A3%E3%81%A6%E3%81%84%E3%82%8B%0A%E3%80%90%E3%81%84%E3%81%BE%E3%81%8A%E4%BD%BF%E3%81%84%E3%81%AE%E9%81%93%E5%85%B7%EF%BC%88%E4%BB%BB%E6%84%8F%EF%BC%89%E3%80%91%E4%BE%8B%EF%BC%9AExcel%E3%80%81Google%20%E3%82%B9%E3%83%97%E3%83%AC%E3%83%83%E3%83%89%E3%82%B7%E3%83%BC%E3%83%88%0A%E3%80%90%E3%81%94%E5%B8%8C%E6%9C%9B%E3%81%AE%E6%97%A5%E6%99%82%EF%BC%88%E4%BB%BB%E6%84%8F%EF%BC%89%E3%80%91%E4%BE%8B%EF%BC%9A%E5%B9%B3%E6%97%A5%E3%81%AE18%E6%99%82%E4%BB%A5%E9%99%8D%0A">{MAIL}</a> へお送りください。</p>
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
