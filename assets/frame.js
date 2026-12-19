// 3本柱の絵を、オレンジの細い線で1枚ずつ囲み、次の絵へつないでいく演出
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
  var PAD = 9, R = 12, SPEED = 900; // px／秒
  var played = false;

  function seg(d) {
    var p = document.createElementNS(NS, 'path');
    p.setAttribute('d', d);
    svg.appendChild(p);
    return p;
  }
  function box(el, o) {
    var b = el.getBoundingClientRect();
    return { x: b.left - o.left - PAD, y: b.top - o.top - PAD, w: b.width + PAD * 2, h: b.height + PAD * 2 };
  }
  // 入る辺から出る辺へ、2本の線（上回りと下回り／左回りと右回り）で囲む
  function halves(b, dir) {
    var x = b.x, y = b.y, w = b.w, h = b.h, cx = x + w / 2, cy = y + h / 2, r = R;
    if (dir === 'h') {
      return [
        'M' + x + ' ' + cy + 'L' + x + ' ' + (y + r) + 'Q' + x + ' ' + y + ' ' + (x + r) + ' ' + y + 'L' + (x + w - r) + ' ' + y + 'Q' + (x + w) + ' ' + y + ' ' + (x + w) + ' ' + (y + r) + 'L' + (x + w) + ' ' + cy,
        'M' + x + ' ' + cy + 'L' + x + ' ' + (y + h - r) + 'Q' + x + ' ' + (y + h) + ' ' + (x + r) + ' ' + (y + h) + 'L' + (x + w - r) + ' ' + (y + h) + 'Q' + (x + w) + ' ' + (y + h) + ' ' + (x + w) + ' ' + (y + h - r) + 'L' + (x + w) + ' ' + cy
      ];
    }
    // 縦に積まれている時（スマホ）：左上から入り、左の辺と、上・右・下を回る線の2本で囲み、左下から次へ
    return [
      'M' + x + ' ' + (y + r) + 'L' + x + ' ' + (y + h - r),
      'M' + x + ' ' + (y + r) + 'Q' + x + ' ' + y + ' ' + (x + r) + ' ' + y + 'L' + (x + w - r) + ' ' + y + 'Q' + (x + w) + ' ' + y + ' ' + (x + w) + ' ' + (y + r) + 'L' + (x + w) + ' ' + (y + h - r) + 'Q' + (x + w) + ' ' + (y + h) + ' ' + (x + w - r) + ' ' + (y + h) + 'L' + (x + r) + ' ' + (y + h) + 'Q' + x + ' ' + (y + h) + ' ' + x + ' ' + (y + h - r)
    ];
  }
  function build(animate) {
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var o = wrap.getBoundingClientRect();
    svg.setAttribute('width', o.width);
    svg.setAttribute('height', o.height);
    svg.setAttribute('viewBox', '0 0 ' + o.width + ' ' + o.height);
    var ills = [].slice.call(ol.querySelectorAll('.ill'));
    var bs = ills.map(function (el) { return box(el, o); });
    // 横に並んでいれば左右、縦に積まれていれば上下でつなぐ
    var dir = bs.length > 1 && bs[1].x > bs[0].x + bs[0].w / 2 ? 'h' : 'v';
    var steps = [];
    bs.forEach(function (b, i) {
      var hs = halves(b, dir);
      steps.push([seg(hs[0]), seg(hs[1])]);
      var n = bs[i + 1];
      if (n) {
        var d = dir === 'h'
          ? 'M' + (b.x + b.w) + ' ' + (b.y + b.h / 2) + 'L' + n.x + ' ' + (n.y + n.h / 2)
          : 'M' + b.x + ' ' + (b.y + b.h - R) + 'L' + n.x + ' ' + (n.y + R);
        steps.push([seg(d)]);
      }
    });
    var t = 0.1;
    steps.forEach(function (group) {
      var dur = 0;
      group.forEach(function (p) {
        var len = p.getTotalLength();
        p.style.strokeDasharray = len + ' ' + len;
        if (!animate) { p.style.strokeDashoffset = 0; return; }
        var d = len / SPEED;
        dur = Math.max(dur, d);
        p.style.strokeDashoffset = len;
        p.style.transition = 'stroke-dashoffset ' + d.toFixed(2) + 's linear ' + t.toFixed(2) + 's';
      });
      t += dur;
    });
    if (animate) {
      svg.getBoundingClientRect();
      requestAnimationFrame(function () {
        [].forEach.call(svg.querySelectorAll('path'), function (p) { p.style.strokeDashoffset = 0; });
      });
    }
    // 描き終えたら、今の位置で引き直す（他の動きで位置がずれていても合わせる）
    if (animate) setTimeout(function () { build(false); }, (t + 0.4) * 1000);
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
  window.addEventListener('load', function () { if (played) build(false); });
})();
