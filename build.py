# ルミセンズ合同会社 HP v3（白地に黒の文字・本体は index.html の1ページ）
# 使い方: python3 build.py
import os
D = os.path.dirname(os.path.abspath(__file__))
MAIL = "info@lumiscends.com"
ADDR = "〒104-0061 東京都中央区銀座一丁目12番4号 N&amp;E BLD. 7階"

FRAME = open(os.path.join(D, "assets", "frame.js"), encoding="utf-8").read()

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
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@700;800&text=%E7%84%A1%E7%90%86%E3%81%AF%E3%81%95%E3%81%9B%E3%81%AA%E3%81%84%E3%80%82%E5%8F%96%E3%82%8A%E3%81%93%E3%81%BC%E6%9C%80%E5%BE%8C%E3%81%BE%E3%81%A7%E3%80%81%E4%B8%80%E7%B7%92%E3%81%AB&display=swap">
<link rel="stylesheet" href="style.css?v=11.9">
</head>
<body>
<header><div class="w">
  <a class="logo" href="./"><img src="assets/mark.svg" alt=""><span>ルミセンズ合同会社</span></a>
  <nav><a href="./#ec"><span>自社の実践</span><small>Our EC</small></a><a href="./#work"><span>お手伝いできること</span><small>Service</small></a><a href="./#price"><span>進め方と料金</span><small>Price</small></a><a href="./#works"><span>代表の経歴</span><small>Career</small></a><a href="./#faq"><span>よくある質問</span><small>FAQ</small></a><a class="navcta" href="./#contact">無料相談</a></nav>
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
<script>
{FRAME}</script>
</body>
</html>
'''

INDEX = page("ルミセンズ合同会社", "無理はさせない。取りこぼさない。最後まで、一緒に。EC モールで売る会社の業務改善と AI・IT 活用を、自らもモールで売る目線で伴走するコンサルティング会社です。街の小さな会社のご相談もお受けします。", f'''
<main>
<div class="lead town"><div class="deco" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div><svg class="mlines" aria-hidden="true" viewBox="0 0 375 760" preserveAspectRatio="none"><path d="M-20 150 L395 38" pathLength="1"/><path d="M-20 470 L395 250" pathLength="1"/><path d="M40 790 L395 600" pathLength="1"/><path class="glow" d="M-20 150 L395 38" pathLength="1"/><path class="glow" d="M-20 470 L395 250" pathLength="1"/><path class="glow" d="M40 790 L395 600" pathLength="1"/></svg><div class="w hero">
  <div class="hero-t">
    <p class="eyebrow">EC モール運営の、業務改善と AI・IT 活用</p>
    <h1><span class="nb">無理はさせない。</span><br><span class="nb">取りこぼさない。</span><br><span class="nb">最後まで、一緒に。</span></h1>
    <p class="lede">Amazon・楽天・Shopee などのモールで売る会社の、受注・在庫・出品・問い合わせの手間を、自らも毎日モールで売る目線で、いまの人数と道具のまま一緒に減らします。街の小さな会社のご相談もお受けします。</p>
    <p class="cta"><a class="btn" href="#contact">無料相談（30分）を申し込む</a><a class="tlink" href="#price">進め方と料金</a></p>
    <p class="cta-note">お試し 10万円〜／月額 5万円〜（税別）</p>
    <ul class="tags" aria-label="減らせる手間の例"><li class="t1">受注</li><li class="t2">在庫</li><li class="t3">出品</li><li class="t4">問い合わせ</li><li class="t5">発送</li></ul>
  </div>
</div></div>

<section class="phil"><div class="w">
  <div class="sh"><span class="en">Philosophy</span></div>
  <p class="phil-q"><span class="nb">小さな店と会社が元気なら、</span><br><span class="nb">この国は、まだまだいける。</span></p>
  <p class="phil-t"><span class="nb">日本の会社のほとんどは、モールで売る小さな店や、街の小さな会社です。</span><span class="nb">人が足りない、時間がない、詳しい人がいない。</span><span class="nb">その一つひとつを一緒にほどいていけば、</span><span class="nb">小さな店も会社も、もっと強くなる。</span><span class="nb">私たちは、その隣で汗をかく会社でいます。</span></p>
</div></section>

<section class="why-s"><div class="w">
  <div class="sh"><span class="en">Our Approach</span></div>
  <h2><span class="nb">現場の「言いにくい」から、</span><span class="nb">始めます。</span></h2>
  <p class="sub"><span class="nb">人も時間も限られた会社に、</span><span class="nb">大企業向けのやり方をそのまま当てはめても続きません。</span><span class="nb">だから私たちは、次の3つを守ります。</span></p>
  <ol class="why">
    <li><div class="ill"><img src="assets/approach1.jpg?v=4" width="720" height="720" loading="lazy" alt="EC の事務所のホワイトボードに、注文・在庫・出品・問い合わせ・梱包の作業を付箋で貼り、スタッフとコンサルタントが流れを書き出す絵"></div><b>01</b><h3>細かな手間まで、拾い上げる</h3><p>いきなりツールを選びません。誰が・いつ・何を・なぜしているかを一つずつ書き出し、小さな手間や言いにくい困りごとまで拾ってから手を付けます。</p></li>
    <li><div class="ill"><img src="assets/approach2.jpg?v=3" width="720" height="720" loading="lazy" alt="EC の梱包センターで、いつもの道具で箱詰めするスタッフの横で、コンサルタントが「ここだけ変えましょう」と送り状のプリンターを指す絵"></div><b>02</b><h3>無理な変え方は、させない</h3><p>いまの人数・道具・予算で続けられる形を、現場の方と話しながら決めます。急に全部を変えず、納得できた所から一つずつ進めます。</p></li>
    <li><div class="ill"><img src="assets/approach3.jpg?v=3" width="720" height="720" loading="lazy" alt="EC の事務所の片隅の打合せテーブルで、スタッフの打ち明け話にコンサルタントがうなずきながらメモを取る絵"></div><b>03</b><h3>言いにくい事情まで、汲み取る</h3><p>マニュアル通りに進むのは、仕組みの整った大企業だけです。業界の慣習、取引先との関係、社内のしがらみ。表に出にくい事情も前提にして、明日からも回る形を選びます。</p></li>
  </ol>
</div></div></section>

<section class="paper" id="ec"><div class="w">
  <div class="sh"><span class="en">Our own EC</span></div>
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
  <div class="sys">
    <p class="sys-h">実際に使っている仕組みの画面（イメージ）</p>
    <figure class="sys-main"><a href="assets/sys/portal.jpg" target="_blank" rel="noopener"><img src="assets/sys/portal.jpg" width="1600" height="1013" loading="lazy" alt="販売管理ポータルの画面のイメージ。今月の売上・粗利・注文・発送待ちの数字、販路ごとの売上と粗利のグラフ、今日やることの一覧が1つの画面に並ぶ"></a><figcaption><b>販売管理ポータル</b>モールごとの注文・在庫・入金を1つの画面に集め、今日やることを期日の近い順に並べます。</figcaption></figure>
    <div class="sys-two">
      <figure><a href="assets/sys/shopee.jpg" target="_blank" rel="noopener"><img src="assets/sys/shopee.jpg" width="1600" height="1013" loading="lazy" alt="モールのチャットの横に返信の手助けの窓を出した画面のイメージ。AI が英語の返事の下書きと日本語訳を出し、ボタンで入力欄に入れる"></a><figcaption><b>Shopee のチャットの返信の手助け</b>AI が英語の下書きと日本語訳を出します。入力欄に入れるまでで、送るのは人です。</figcaption></figure>
      <figure><a href="assets/sys/wa.jpg" target="_blank" rel="noopener"><img src="assets/sys/wa.jpg" width="1600" height="1013" loading="lazy" alt="メッセージアプリの横に返信の手助けの窓を出した画面のイメージ。見積もりの下書きと、よく使う定型文の一覧が並ぶ"></a><figcaption><b>WhatsApp の返信の手助け</b>見積もりの下書きと、よく使う定型文を並べます。リピーターへの返事が早くなります。</figcaption></figure>
    </div>
    <p class="note">画面はイメージです。名前と数字は架空のものです。画面を押すと大きく開きます。</p>
  </div>
</div></section>

<section id="work"><div class="w">
  <div class="sh"><span class="en">Service</span></div>
  <h2>お手伝いできること</h2>
  <div class="svc">
    <div><h3>EC モール運営の仕組みづくり</h3><p>複数のモール・店舗の受注、在庫、出品、価格、問い合わせ、発送、入金と利益の集計。モールで毎日くり返す仕事を、表と自動化と AI でつなぎ、少ない人数で回る形にします。</p></div>
    <div><h3>業務の整理と手順書づくり</h3><p>受発注・顧客対応・集計など、毎日くり返す仕事の流れを書き出し、手順と担当を決め直します。外注に出せる形まで整えます。</p></div>
    <div><h3>AI・自動化の導入</h3><p>生成 AI、スプレッドシート、GAS、各種 API を組み合わせて、転記や集計などの手作業を減らします。小さく試してから広げます。</p></div>
    <div><h3>IT 顧問・プロジェクトの推進</h3><p>IT の担当がいない会社の相談役として、ツール選びや業者の見積もりの読み方を月額でお手伝いします。システム導入や新規事業では、工程と課題の管理、関係者との調整も受け持ちます。</p></div>
  </div>
  <p class="scope-line"><b>お受けしないこと</b>大きなシステム開発の一括請負／常駐での作業</p>
</div></section>

<section class="paper"><div class="w">
  <div class="sh"><span class="en">Case</span></div>
  <h2>たとえば、こう変わります</h2>
  <p class="sub"><span class="nb">よくあるご相談を、例として並べました。</span><span class="nb">どこから手を付けるかは、無料相談でいっしょに決めます。</span></p>
  <table class="tb cmp">
    <thead><tr><th>仕事</th><th>いま</th><th>仕組みにした後</th></tr></thead>
    <tbody>
      <tr><th>利益の集計</th><td data-l="いま">モールごとの売上と手数料と送料を集めて、手で足している</td><td data-l="後">注文ごとの利益が自動でまとまり、月初には集計が出来上がっている</td></tr>
      <tr><th>受注の転記</th><td data-l="いま">モールごとの注文画面を見ながら、管理表へ書き写している</td><td data-l="後">注文が入ると管理表に行が増え、人は中身を確かめるだけ</td></tr>
      <tr><th>お客様への返信</th><td data-l="いま">モールに届く似た質問に、毎回いちから返事を書いている</td><td data-l="後">AI が返事の下書きを作り、人が確かめて送る</td></tr>
      <tr><th>担当の休み</th><td data-l="いま">やり方がその人の頭の中にしかない</td><td data-l="後">手順書があり、ほかの人や外注先でも同じように回る</td></tr>
    </tbody>
  </table>
</div></section>

<section id="method"><div class="w">
  <div class="sh"><span class="en">Method</span></div>
  <h2><span class="nb">コンサルティングの現場で</span><span class="nb">使ってきた</span><br class="pc"><span class="nb">5つの手順で、</span><span class="nb">原因から片づけます</span></h2>
  <p class="sub"><span class="nb">代表がコンサルティングの仕事でくり返し使ってきた、問題解決の進め方です。</span><span class="nb">小さな会社でもそのまま使えるように、かみ砕いて進めます。</span></p>
  <ol class="steps5">
    <li style="--i:1"><span class="n">01</span><p class="q">What</p><h3>何に困っているか</h3><p>「忙しい」で止めず、いまの状態とありたい姿の差を、時間や件数で言葉にします。</p><p class="ex">例：問い合わせの返信に、毎日2時間かかっている</p></li>
    <li style="--i:2"><span class="n">02</span><p class="q">Where</p><h3>どこで起きているか</h3><p>注文・在庫・出品・問い合わせ・発送と仕事を分けて数え、効き目の大きい1〜2か所に絞ります。</p><p class="ex">例：時間の半分は、同じ質問への返事だった</p></li>
    <li style="--i:3"><span class="n">03</span><p class="q">Why</p><h3>なぜ起きているか</h3><p>「なぜ」を3回くり返します。人の頑張りのせいにせず、手順・道具・情報の受け渡しに原因を探します。</p><p class="ex">例：答えの決まった質問を、毎回いちから書いていた</p></li>
    <li style="--i:4"><span class="n">04</span><p class="q">How</p><h3>どう直すか</h3><p>打ち手をいくつか出し、効き目・手間・費用で比べて、いまの人数で続くものを選びます。</p><p class="ex">例：よくある質問は、AI の下書きと定型文で返す</p></li>
    <li style="--i:5"><span class="n">05</span><p class="q">Do・Check</p><h3>動かして確かめる</h3><p>誰が・何を・いつまでにを決めて動かし、数字で効果を確かめます。うまくいった形は手順書に残します。</p><p class="ex">例：返信の時間が、1日2時間から30分に</p></li>
  </ol>
  <p class="pit"><b>よくある失敗</b>原因を確かめる前に「ツールを入れる」から始めると、お金をかけても同じ困りごとが戻ってきます。私たちは必ず 01 から進めます。</p>
</div></section>

<section id="tech"><div class="w">
  <div class="sh"><span class="en">Tools</span></div>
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

<section class="paper" id="price"><div class="w">
  <div class="sh"><span class="en">Price</span></div>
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
    <li style="--i:2"><p class="pl-n">STEP 2　1か月</p><h3>お試し</h3><p class="pl-y"><span class="cnt" data-to="10">10</span><small>万円〜</small></p><p>聞き取り（2回）のあと、仕事の流れの図と減らせる所の一覧を作り、そのうち1つを実際に動く形にしてお渡しします。</p></li>
    <li style="--i:3"><p class="pl-n">STEP 3　その後</p><h3>月額の伴走</h3><p class="pl-y"><span class="cnt" data-to="5">5</span><small>万円〜／月</small></p><p>動かした仕組みの見回り、小さな改善、手順書の更新を続けます。月に1回、何がどれだけ減ったかをご報告します。</p></li>
  </ol>
  <p class="note">金額は税別です。生成 AI などのツールの利用料は別にかかります。IT 顧問とプロジェクトの進行管理（PMO）は、内容に合わせてお見積りします。</p>
</div></section>

<section id="works"><div class="w two">
  <div><div class="sh"><span class="en">Career</span></div><h2>代表の経歴</h2><p class="side">会社員と、フリーランスの PMO・コンサルタントとして参加したプロジェクトです。お客様の名前は伏せています。</p></div>
  <ul class="wk">
    <li><span>大手 SIer（会社員）</span>官公庁・防衛関連の案件で、PMO と法人営業。入札の準備から納品・保守まで</li>
    <li><span>エネルギー</span>SAP 稼働後の問い合わせ窓口の運営。問い合わせを分類して FAQ を整え、問い合わせ数を約8割削減</li>
    <li><span>自動車</span>小型モビリティの新規事業の PMO。実証実験の運営と自治体との調整</li>
    <li><span>製造</span>生産スケジューラ導入の要件定義、Power BI での操業データの分析</li>
    <li><span>インフラの維持管理</span>基幹システム刷新の PMO。全社へのヒアリングと業務フローの作成</li>
  </ul>
</div></section>

<section class="paper" id="company"><div class="w two">
  <div>
    <div class="sh"><span class="en">Message</span></div><h2>代表より</h2>
    <p class="name">川口 凌矢<small>代表社員</small></p>
  </div>
  <div class="msg">
    <p>大手 SIer で官公庁・防衛関連の案件に携わったあと、フリーランスの PMO・コンサルタントとして、エネルギー・自動車・製造・インフラの各社のプロジェクトに参加してきました。</p>
    <p>並行して、自分で越境 EC の事業を運営しています。注文や入金の情報を利益の表へ自動で書き写す、お客様への返信を AI に下書きさせる、発送や問い合わせ対応を手順書にして外注に任せる。どれも、自分の事業で毎日使っている仕組みです。</p>
    <p><span class="nb">お客様に提案するのは、</span><span class="nb">こうして自分で使い、</span><span class="nb">効果を確かめたやり方だけです。</span></p>
    <p class="msg-end"><span class="nb">無理はさせません。</span><span class="nb">細かいところまで拾って、</span><span class="nb">最後まで一緒にやります。</span></p>
  </div>
</div></section>

<section id="faq"><div class="w two">
  <div><div class="sh"><span class="en">FAQ</span></div><h2>よくある質問</h2></div>
  <dl class="faq">
    <dt>EC モールを使っていない会社でも頼めますか。</dt><dd>はい。街の小さな会社の業務改善もお受けしています。受発注、集計、問い合わせなど、毎日くり返す仕事はモールの運営と同じ考え方で減らせます。</dd>
    <dt>小さい会社や個人事業でも頼めますか。</dt><dd>はい。1つの仕事から、小さく始められます。</dd>
    <dt>打合せはどのように行いますか。</dt><dd>オンラインが中心です。日時はご相談のうえ決めます。夕方以降や土曜日も承ります。</dd>
    <dt>社内の情報の扱いが心配です。</dt><dd>必要に応じて秘密保持契約を結びます。AI に入れてよい情報の決まりづくりからお手伝いします。</dd>
    <dt>相談役（IT 顧問）だけをお願いできますか。</dt><dd>はい。月に1回の打合せと、メールでのご相談から始められます。</dd>
  </dl>
</div></section>

<section class="paper"><div class="w two">
  <div><div class="sh"><span class="en">Company</span></div><h2>会社概要</h2></div>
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
  <div class="sh"><span class="en">Contact</span></div>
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
