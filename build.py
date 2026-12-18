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
<link rel="stylesheet" href="style.css?v=4.1">
</head>
<body>
<header><div class="w">
  <a class="logo" href="./"><img src="assets/mark.svg" alt=""><span>ルミセンズ合同会社</span></a>
  <nav><a href="./#work">事業内容</a><a href="./#price">進め方と料金</a><a href="./#faq">よくある質問</a><a href="./#company">会社概要</a><a class="navcta" href="./#contact">無料相談</a></nav>
</div></header>
{body}
<footer><div class="w"><span>© 2026 ルミセンズ合同会社</span><a href="privacy.html">個人情報の取り扱い</a></div></footer>
</body>
</html>
'''

INDEX = page("ルミセンズ合同会社", "業務の整理と AI の導入を、小さい規模からお受けしています。", f'''
<main>
<div class="lead"><div class="w hero">
  <div>
    <p class="eyebrow">業務の整理 × AI・自動化</p>
    <h1><span class="nb">業務の整理と、</span><span class="nb">AI の導入を、</span><br><span class="nb">小さい規模から</span><span class="nb">お受けしています。</span></h1>
    <p>ルミセンズ合同会社は、プロジェクトの進行管理と、業務の仕組みづくりを手伝う会社です。</p>
    <p class="cta"><a class="btn" href="mailto:{MAIL}?subject=%E7%84%A1%E6%96%99%E7%9B%B8%E8%AB%87%E3%81%AE%E3%81%94%E4%BE%9D%E9%A0%BC">無料相談（30分）を申し込む</a><span class="cta-note">お試しは10万円〜・月額は5万円〜（税別）</span></p>
  </div>
  <div class="hero-img"><img src="assets/work.jpg" alt="ノートとパソコンで仕事の流れを書き出している様子"></div>
</div></div>

<section><div class="w row">
  <h2>こんなご相談に</h2>
  <div>
    <ul class="checks">
      <li>毎月の集計や転記に、何時間もかかっている</li>
      <li>担当の人が休むと、回らなくなる仕事がある</li>
      <li>AI を使ってみたいが、どの仕事から始めればよいか分からない</li>
      <li>外注したいが、手順がまとまっていない</li>
    </ul>
  </div>
</div></section>

<section id="work"><div class="w row">
  <h2>事業内容</h2>
  <div>
    <ul class="items">
      <li><span class="ic">01</span><h3>プロジェクトの推進（PMO）</h3><p>新規事業やシステム導入のプロジェクトで、工程と課題の管理、会議の進行、関係者との調整を受け持ちます。</p></li>
      <li><span class="ic">02</span><h3>業務の整理と手順書づくり</h3><p>受発注・顧客対応・集計など、毎日くり返す仕事の流れを書き出し、手順と担当を決め直します。外注に出せる形まで整えます。</p></li>
      <li><span class="ic">03</span><h3>AI・自動化の導入</h3><p>生成 AI、スプレッドシート、GAS、各種 API を組み合わせて、転記や集計などの手作業を減らします。小さく試してから広げます。</p></li>
    </ul>
  </div>
</div></section>

<section id="price"><div class="w row">
  <h2>進め方と料金</h2>
  <div>
    <ol class="steps">
      <li><div class="sh"><h3>無料相談</h3><span class="yen">0円・30分</span></div><p>いまの仕事の流れと、困っていることをお聞きします。オンラインで行います。</p></li>
      <li><div class="sh"><h3>1か月のお試し</h3><span class="yen">10万円〜</span></div><p>聞き取り（2回）→ 仕事の流れを図にする → 減らせる所の一覧 → そのうち1つを、実際に動く形にしてお渡しします。</p></li>
      <li><div class="sh"><h3>月額の伴走</h3><span class="yen">月5万円〜</span></div><p>動かした仕組みの見回り、小さな改善、手順書の更新を続けます。月に1回、何がどれだけ減ったかをご報告します。</p></li>
    </ol>
    <p class="note">金額は税別です。生成 AI などのツールの利用料は別にかかります。プロジェクトの進行管理（PMO）は、内容に合わせてお見積りします。</p>
  </div>
</div></section>

<section><div class="w row">
  <h2>お受けすること</h2>
  <div>
    <table class="scope">
      <tr><th>お受けします</th><td>仕事の流れの書き出しと手順書づくり／スプレッドシート・GAS・API での自動化／生成 AI の使い方の型づくりと社内での説明／外注に出すための準備</td></tr>
      <tr><th>お受けしません</th><td>大きなシステム開発の一括請負／常駐での作業</td></tr>
    </table>
    <p class="note">いまお使いの道具（Google Workspace・Excel など）を優先して使い、新しいツールを増やしすぎないようにします。</p>
  </div>
</div></section>

<section><div class="w row">
  <h2>自社での実践</h2>
  <div>
    <p>代表は自ら越境 EC の事業を運営し、毎日の仕事を次のように仕組みにしてきました。お客様に提案するのは、自社で使って効果を確かめたやり方です。</p>
    <ul class="checks">
      <li>注文・入金の情報を集めて、利益の表へ自動で転記</li>
      <li>商品の登録を、決めた手順に沿って自動化</li>
      <li>お客様への返信を AI が下書きし、人が確かめて送る形に</li>
      <li>発送やお客様対応を手順書にして、外注に任せられる形に</li>
    </ul>
  </div>
</div></section>

<section id="company"><div class="w row">
  <h2>代表</h2>
  <div>
    <p><strong>川口 凌矢</strong></p>
    <p>システム開発会社で、官公庁向けを含むシステムの提案・導入に携わる。その後フリーランスのコンサルタントとして、新規事業の立ち上げや基幹システム導入のプロジェクトで PMO を担当。</p>
    <p>並行して自ら越境 EC 事業を立ち上げ、受発注や顧客対応を手順書にして外注し、生成 AI・GAS・API で自動化してきました。2026 年にルミセンズ合同会社を設立。</p>
  </div>
</div></section>

<section><div class="w row">
  <h2>会社概要</h2>
  <div>
    <dl>
      <dt>商号</dt><dd>ルミセンズ合同会社（Lumiscends LLC）</dd>
      <dt>代表</dt><dd>川口 凌矢</dd>
      <dt>設立</dt><dd>2026年12月</dd>
      <dt>所在地</dt><dd>{ADDR}</dd>
      <dt>法人番号</dt><dd>7010003053608</dd>
    </dl>
  </div>
</div></section>

<section id="faq"><div class="w row">
  <h2>よくある質問</h2>
  <div>
    <dl class="faq">
      <dt>小さい会社や個人事業でも頼めますか。</dt><dd>はい。1つの仕事から、小さく始められます。</dd>
      <dt>打合せはどのように行いますか。</dt><dd>オンラインが中心です。日時はご相談のうえ決めます。夕方以降や土曜日も承ります。</dd>
      <dt>社内の情報の扱いが心配です。</dt><dd>必要に応じて秘密保持契約を結びます。AI に入れてよい情報の決まりづくりからお手伝いします。</dd>
      <dt>月額の伴走だけをお願いできますか。</dt><dd>はじめに、いまの仕事の流れを知るためのお試しをお願いしています。</dd>
    </dl>
  </div>
</div></section>

<section id="contact" class="dark"><div class="w row">
  <h2>お問い合わせ</h2>
  <div>
    <p>ご相談・お見積りはメールでお寄せください。会社名、お困りの仕事、ご希望の日時をお書きいただくと、話が早く進みます。</p>
    <p><a class="mail" href="mailto:{MAIL}">{MAIL}</a></p>
    <p class="note">いただいた情報は、お問い合わせへの回答のためにだけ使います（<a href="privacy.html">個人情報の取り扱い</a>）。</p>
  </div>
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
