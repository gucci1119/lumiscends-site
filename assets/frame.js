// 3本柱の絵：1本のオレンジの線が、光る点をペン先にして1枚目を一周し、
// そのまま2枚目へ渡って一周し、3枚目へ…と、通った跡を残しながら進む演出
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
  var PAD = 9, R = 12, SPEED = 1150; // 線の速さ（px／秒）
  var played = false, raf = 0;

  function box(el, o) {
    var b = el.getBoundingClientRect();
    return { x: b.left - o.left - PAD, y: b.top - o.top - PAD, w: b.width + PAD * 2, h: b.height + PAD * 2 };
  }
  // 1つの枠を一周する線の部品。最初の部品は「つなぐ側の辺」（入口 s → 出口 e）
  // 横並び（PC）は上の辺、縦積み（スマホ）は左の辺がつなぐ側
  function ring(b, dir) {
    var x = b.x, y = b.y, w = b.w, h = b.h, r = R;
    if (dir === 'h') {
      return {
        s: [x + r, y], e: [x + w - r, y],
        P: [['L', x + w - r, y], ['Q', x + w, y, x + w, y + r], ['L', x + w, y + h - r], ['Q', x + w, y + h, x + w - r, y + h],
            ['L', x + r, y + h], ['Q', x, y + h, x, y + h - r], ['L', x, y + r], ['Q', x, y, x + r, y]]
      };
    }
    return {
      s: [x, y + r], e: [x, y + h - r],
      P: [['L', x, y + h - r], ['Q', x, y + h, x + r, y + h], ['L', x + w - r, y + h], ['Q', x + w, y + h, x + w, y + h - r],
          ['L', x + w, y + r], ['Q', x + w, y, x + w - r, y], ['L', x + r, y], ['Q', x, y, x, y + r]]
    };
  }
  function cmd(c) { return c[0] + c.slice(1).join(' '); }

  function pathD(bs, dir) {
    var d = '';
    bs.forEach(function (b, i) {
      var g = ring(b, dir), last = i === bs.length - 1;
      if (i === 0) {
        // 1枚目：出口から始めて一周し、出口に戻る
        d += 'M' + g.e.join(' ');
        g.P.slice(1).concat([g.P[0]]).forEach(function (c) { d += cmd(c); });
      } else {
        // 前の枠の出口から、この枠の入口へ渡る
        d += 'L' + g.s.join(' ');
        g.P.forEach(function (c) { d += cmd(c); });
        // 次がある時は、つなぐ側の辺をなぞって出口へ（一度引いた線の上を通るので見た目は1本のまま）
        if (!last) d += cmd(g.P[0]);
      }
    });
    return d;
  }

  function build(animate) {
    cancelAnimationFrame(raf);
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var o = wrap.getBoundingClientRect();
    svg.setAttribute('width', o.width);
    svg.setAttribute('height', o.height);
    svg.setAttribute('viewBox', '0 0 ' + o.width + ' ' + o.height);
    var bs = [].slice.call(ol.querySelectorAll('.ill')).map(function (el) { return box(el, o); });
    if (!bs.length) return;
    var dir = bs.length > 1 && bs[1].x > bs[0].x + bs[0].w / 2 ? 'h' : 'v';
    var p = document.createElementNS(NS, 'path');
    p.setAttribute('d', pathD(bs, dir));
    svg.appendChild(p);
    var len = p.getTotalLength();
    p.style.strokeDasharray = len + ' ' + len;
    if (!animate) { p.style.strokeDashoffset = 0; return; }
    p.style.strokeDashoffset = len;
    var dot = document.createElementNS(NS, 'circle');
    dot.setAttribute('class', 'pen');
    dot.setAttribute('r', 4.5);
    svg.appendChild(dot);
    var dur = len / SPEED * 1000, t0 = null;
    function step(t) {
      if (t0 === null) t0 = t;
      var k = Math.min(1, (t - t0) / dur);
      var at = len * k;
      p.style.strokeDashoffset = len - at;
      var pt = p.getPointAtLength(at);
      dot.setAttribute('cx', pt.x);
      dot.setAttribute('cy', pt.y);
      if (k < 1) { raf = requestAnimationFrame(step); }
      else { dot.style.opacity = 0; }
    }
    raf = requestAnimationFrame(step);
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
        if (e.isIntersecting) { io.disconnect(); setTimeout(start, 500); }
      });
    }, { threshold: 0.35 });
    io.observe(ol);
  }
  var rt;
  window.addEventListener('resize', function () {
    if (!played) return;
    clearTimeout(rt);
    rt = setTimeout(function () { build(false); }, 150);
  });
})();
