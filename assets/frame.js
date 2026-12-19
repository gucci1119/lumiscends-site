// 3本柱の絵：3枚をまとめて1本の凸凹の線で囲み、その上を光がずっと流れ続ける演出
// （線は最初にすっと引かれ、その後は光が線に沿って回り続ける）
(function () {
  var ol = document.querySelector('.why');
  if (!ol) return;
  var wrap = ol.parentNode;
  var NS = 'http://www.w3.org/2000/svg';
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var svg = document.createElementNS(NS, 'svg');
  svg.setAttribute('class', 'why-line');
  svg.setAttribute('aria-hidden', 'true');
  wrap.appendChild(svg);
  var PAD = 9, R = 12, NECK = 11; // 枠の余白・角の丸み・絵と絵をつなぐ細い所の半分の太さ
  var played = false;

  function box(el, o) {
    var b = el.getBoundingClientRect();
    return { x: b.left - o.left - PAD, y: b.top - o.top - PAD, w: b.width + PAD * 2, h: b.height + PAD * 2 };
  }
  // 横並びの枠を、上の辺→つなぎ目で下がる→次の上の辺…と回り、下の辺を戻って閉じる凸凹の線
  // 縦積み（スマホ）は x と y を入れ替えて同じ作り方をし、最後に戻す
  function outline(bs, swap) {
    var S = swap ? function (p) { return [p[1], p[0]]; } : function (p) { return p; };
    var B = bs.map(function (b) { return swap ? { x: b.y, y: b.x, w: b.h, h: b.w } : b; });
    var r = R, d = [], n = B.length;
    function M(p) { d.push('M' + S(p).join(' ')); }
    function L(p) { d.push('L' + S(p).join(' ')); }
    function Q(c, p) { d.push('Q' + S(c).join(' ') + ' ' + S(p).join(' ')); }
    function mid(i) { var a = B[i], c = B[i + 1]; return ((a.y + a.h / 2) + (c.y + c.h / 2)) / 2; }
    var b0 = B[0];
    M([b0.x + r, b0.y]);
    B.forEach(function (b, i) {
      L([b.x + b.w - r, b.y]);
      Q([b.x + b.w, b.y], [b.x + b.w, b.y + r]);
      if (i < n - 1) {
        var m = mid(i), c = B[i + 1];
        L([b.x + b.w, m - NECK]);
        L([c.x, m - NECK]);
        L([c.x, c.y + r]);
        Q([c.x, c.y], [c.x + r, c.y]);
      }
    });
    var bl = B[n - 1];
    L([bl.x + bl.w, bl.y + bl.h - r]);
    Q([bl.x + bl.w, bl.y + bl.h], [bl.x + bl.w - r, bl.y + bl.h]);
    for (var i = n - 1; i >= 0; i--) {
      var b = B[i];
      L([b.x + r, b.y + b.h]);
      Q([b.x, b.y + b.h], [b.x, b.y + b.h - r]);
      if (i > 0) {
        var m2 = mid(i - 1), a = B[i - 1];
        L([b.x, m2 + NECK]);
        L([a.x + a.w, m2 + NECK]);
        L([a.x + a.w, a.y + a.h - r]);
        Q([a.x + a.w, a.y + a.h], [a.x + a.w - r, a.y + a.h]);
      }
    }
    L([b0.x, b0.y + r]);
    Q([b0.x, b0.y], [b0.x + r, b0.y]);
    return d.join('') + 'Z';
  }

  function build(animate) {
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var o = wrap.getBoundingClientRect();
    svg.setAttribute('width', o.width);
    svg.setAttribute('height', o.height);
    svg.setAttribute('viewBox', '0 0 ' + o.width + ' ' + o.height);
    var bs = [].slice.call(ol.querySelectorAll('.ill')).map(function (el) { return box(el, o); });
    if (!bs.length) return;
    var swap = !(bs.length > 1 && bs[1].x > bs[0].x + bs[0].w / 2);
    // PC（横並び）は3枚まとめて1本の凸凹の線。スマホ（縦積み）は説明文をまたがないよう、1枚ずつ順に囲む
    var ds = bs.map(function (b) { return outline([b], false); }); // 1枚ずつ細い線で囲む（つなぎの橋はなし）
    ds.forEach(function (d, i) {
      ['base', 'glow'].forEach(function (cls) {
        var p = document.createElementNS(NS, 'path');
        p.setAttribute('d', d);
        p.setAttribute('pathLength', '1000');
        p.setAttribute('class', cls);
        if (cls === 'glow') p.style.animationDelay = (2.0 + i * 2.5) + 's'; // 7.5秒で1周：1枚ずつ順に光る
        if (cls === 'base') p.style.transitionDelay = (i * 0.45) + 's';
        svg.appendChild(p);
      });
    });
    svg.classList.toggle('still', !animate);
    if (animate) {
      svg.classList.remove('on');
      svg.getBoundingClientRect();
      requestAnimationFrame(function () { svg.classList.add('on'); });
    } else {
      svg.classList.add('on');
    }
  }
  function start() {
    if (played) return;
    played = true;
    build(!reduce);
  }
  if (reduce || !('IntersectionObserver' in window)) {
    start();
  } else {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { io.disconnect(); start(); }
      });
    }, { threshold: 0.15 });
    // 1枚目の絵が少し見えたらすぐ線を引き始める（スマホは3枚が縦に長く、全体の35%を待つと遅かった）
    io.observe(ol.querySelector('.ill') || ol);
  }
  var rt;
  window.addEventListener('resize', function () {
    if (!played) return;
    clearTimeout(rt);
    // 大きさが変わったら引き直す（光は流れ続け、線を引く動きだけ省く）
    rt = setTimeout(function () { build(false); }, 150);
  });
})();

// 開いた時・読み直した時・戻ってきた時は、いつも一番上から見せる（ブラウザが前の位置を覚えて下から始まるのを止める）
(function () {
  if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
  if (location.hash) history.replaceState(null, '', location.pathname + location.search);
  function top() { window.scrollTo(0, 0); }
  top();
  window.addEventListener('load', top);
  window.addEventListener('pageshow', function (e) { if (e.persisted) top(); });
})();
