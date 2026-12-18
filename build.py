# ルミセンズ合同会社 HP v3（白地に黒の文字・本体は index.html の1ページ）
# 使い方: python3 build.py
import os
D = os.path.dirname(os.path.abspath(__file__))
MAIL = "ryoya.kawaguchi@lumiscends.com"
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
<link rel="stylesheet" href="style.css">
</head>
<body>
<header><div class="w">
  <a class="logo" href="./"><img src="assets/mark.svg" alt=""><span>ルミセンズ合同会社</span></a>
  <nav><a href="./#work">事業内容</a><a href="./#company">会社概要</a><a href="./#contact">お問い合わせ</a></nav>
</div></header>
{body}
<footer><div class="w"><span>© 2026 ルミセンズ合同会社</span><a href="privacy.html">個人情報の取り扱い</a></div></footer>
</body>
</html>
'''

INDEX = page("ルミセンズ合同会社", "業務の整理と AI の導入を、小さい規模からお受けしています。", f'''
<main>
<div class="lead"><div class="w">
  <h1><span class="nb">業務の整理と、</span><span class="nb">AI の導入を、</span><br><span class="nb">小さい規模から</span><span class="nb">お受けしています。</span></h1>
  <p>ルミセンズ合同会社は、プロジェクトの進行管理と、業務の仕組みづくりを手伝う会社です。</p>
</div></div>

<section id="work"><div class="w row">
  <h2>事業内容</h2>
  <div>
    <ul class="items">
      <li><h3>プロジェクトの推進（PMO）</h3><p>新規事業やシステム導入のプロジェクトで、工程と課題の管理、会議の進行、関係者との調整を受け持ちます。</p></li>
      <li><h3>業務の整理と手順書づくり</h3><p>受発注・顧客対応・集計など、毎日くり返す仕事の流れを書き出し、手順と担当を決め直します。外注に出せる形まで整えます。</p></li>
      <li><h3>AI・自動化の導入</h3><p>生成 AI、スプレッドシート、GAS、各種 API を組み合わせて、転記や集計などの手作業を減らします。小さく試してから広げます。</p></li>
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

<section id="contact"><div class="w row">
  <h2>お問い合わせ</h2>
  <div>
    <p>ご相談・お見積りはメールでお寄せください。</p>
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
