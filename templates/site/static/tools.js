/* The interactive tools. Each one is a function from its sliders to a result:
   a big number, a sentence, and a picture. No library. */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg", A = "var(--viz-a)", B = "var(--viz-b)";
  var $$ = function (s, el) { return [].slice.call((el || document).querySelectorAll(s)); };

  /* ---- words and numbers ---- */
  function trim(n, d) { return n.toFixed(d).replace(/\.0+$/, "").replace(/(\.\d*[1-9])0+$/, "$1"); }
  function yen(n) {
    var a = Math.abs(n), s = n < 0 ? "-" : "";
    if (a >= 999.5e6) return s + "¥" + trim(a / 1e9, 2) + " billion";
    if (a >= 999500) return s + "¥" + trim(a / 1e6, a >= 1e8 ? 0 : 1) + " million";
    return s + "¥" + (a >= 1e4 ? Math.round(a / 1000) * 1000 : Math.round(a)).toLocaleString("en");
  }
  function short(n) {
    var a = Math.abs(n), s = n < 0 ? "-" : "";
    if (a >= 1e9) return s + "¥" + trim(a / 1e9, 1) + "B";
    if (a >= 1e6) return s + "¥" + trim(a / 1e6, 1) + "M";
    if (a >= 1e3) return s + "¥" + trim(a / 1e3, 0) + "K";
    return s + "¥" + Math.round(a);
  }
  function pct(n) { return (Math.abs(n) < 10 && n % 1 ? n.toFixed(1) : Math.round(n)) + "%"; }
  function years(n) { return n + (n === 1 ? " year" : " years"); }

  /* ---- drawing ---- */
  function el(tag, attrs, text) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (text != null) e.textContent = text;
    return e;
  }
  function ticks(lo, hi) {
    var raw = (hi - lo) / 4 || 1, p = Math.pow(10, Math.floor(Math.log10(raw)));
    var step = [1, 2, 2.5, 5, 10].map(function (m) { return m * p; }).filter(function (m) { return m >= raw; })[0];
    var out = [];
    for (var t = Math.ceil(lo / step) * step; t <= hi + step * 1e-6; t += step) out.push(Math.abs(t) < step * 1e-6 ? 0 : t);
    return out;
  }
  function stage(host, mini, wantH) {
    host.textContent = "";
    var w = Math.max(240, host.clientWidth || 600);
    var h = mini ? 110 : (wantH || Math.round(Math.min(360, Math.max(240, w * 0.52))));
    var svg = el("svg", {viewBox: "0 0 " + w + " " + h, width: w, height: h, "aria-hidden": "true"});
    host.appendChild(svg);
    return {svg: svg, w: w, h: h};
  }
  /* A pointer or finger over the chart shows the exact numbers there. */
  function hover(host, s, box, n, at) {
    var line = el("line", {y1: box.t, y2: box.b, stroke: "var(--ink-3)", "stroke-width": 1, visibility: "hidden"});
    s.svg.appendChild(line);
    var tip = document.createElement("div");
    tip.className = "tip"; tip.hidden = true; host.appendChild(tip);
    function move(e) {
      var r = s.svg.getBoundingClientRect(), x = (e.clientX - r.left) * s.w / r.width;
      var i = Math.max(0, Math.min(n - 1, Math.round((x - box.l) / (box.r - box.l) * (n - 1))));
      var p = at(i);
      line.setAttribute("x1", p.x); line.setAttribute("x2", p.x); line.setAttribute("visibility", "visible");
      tip.textContent = "";
      p.rows.forEach(function (t, k) { var d = document.createElement(k ? "div" : "b"); d.textContent = t; tip.appendChild(d); });
      tip.hidden = false;
      var half = tip.offsetWidth / 2, px = p.x * r.width / s.w;
      tip.style.left = Math.max(half, Math.min(r.width - half, px)) + "px";
    }
    function off() { tip.hidden = true; line.setAttribute("visibility", "hidden"); }
    s.svg.addEventListener("pointermove", move); s.svg.addEventListener("pointerdown", move);
    s.svg.addEventListener("pointerleave", off);
  }
  function axes(s, box, Y, lo, hi, fmt, xl, xr, mini) {
    if (mini) return;
    ticks(lo, hi).forEach(function (t) {
      s.svg.appendChild(el("line", {x1: box.l, x2: box.r, y1: Y(t), y2: Y(t), stroke: t === 0 ? "var(--ink-3)" : "var(--line)", "stroke-width": 1}));
      s.svg.appendChild(el("text", {x: box.l - 8, y: Y(t) + 5, "text-anchor": "end"}, fmt(t)));
    });
    s.svg.appendChild(el("text", {x: box.l, y: box.b + 22}, xl));
    s.svg.appendChild(el("text", {x: box.r, y: box.b + 22, "text-anchor": "end"}, xr));
  }
  function frame(s, mini) {
    return mini ? {l: 4, r: s.w - 8, t: 8, b: s.h - 6} : {l: 62, r: s.w - 10, t: 24, b: s.h - 30};
  }

  /* lines: o = {series:[{name,color,pts,wash}], x:[left,right], xf, yf, ref:{y,text}, dot:x, sink} */
  function lines(host, o, mini) {
    var s = stage(host, mini), box = frame(s, mini), all = [];
    o.series.forEach(function (q) { all = all.concat(q.pts); });
    var xs = all.map(function (p) { return p[0]; }), ys = all.map(function (p) { return p[1]; });
    var x0 = Math.min.apply(0, xs), x1 = Math.max.apply(0, xs);
    var lo = Math.min(0, Math.min.apply(0, ys)), hi = Math.max.apply(0, ys.concat(o.ref ? [o.ref.y] : []));
    if (hi === lo) hi = lo + 1;
    hi += (hi - lo) * 0.06;
    var X = function (v) { return box.l + (v - x0) / (x1 - x0 || 1) * (box.r - box.l); };
    var Y = function (v) { return box.b - (v - lo) / (hi - lo) * (box.b - box.t); };
    axes(s, box, Y, lo, hi, o.yf || short, o.x[0], o.x[1], mini);
    if (o.ref) {
      s.svg.appendChild(el("line", {x1: box.l, x2: box.r, y1: Y(o.ref.y), y2: Y(o.ref.y), stroke: "var(--ink-2)", "stroke-width": 1.5, "stroke-dasharray": "6 4"}));
      if (!mini) s.svg.appendChild(el("text", {x: box.r, y: Y(o.ref.y) - 8, "text-anchor": "end"}, o.ref.text));
    }
    var path = function (pts) { return pts.map(function (p, i) { return (i ? "L" : "M") + X(p[0]).toFixed(1) + " " + Y(p[1]).toFixed(1); }).join(""); };
    o.series.forEach(function (q) {
      if (q.wash) s.svg.appendChild(el("path", {d: path(q.pts) + "L" + X(q.pts[q.pts.length - 1][0]) + " " + Y(0) + "L" + X(q.pts[0][0]) + " " + Y(0) + "Z", fill: q.color, opacity: 0.12}));
      s.svg.appendChild(el("path", {d: path(q.pts), fill: "none", stroke: q.color, "stroke-width": mini ? 3 : 2.5, "stroke-linejoin": "round", "stroke-linecap": "round"}));
    });
    if (o.sink && lo < 0) {
      var under = o.sink.map(function (p) { return [p[0], Math.min(0, p[1])]; });
      s.svg.appendChild(el("path", {d: path(under) + "L" + X(under[under.length - 1][0]) + " " + Y(0) + "L" + X(under[0][0]) + " " + Y(0) + "Z", fill: B, opacity: 0.28}));
    }
    var ends = [];
    o.series.forEach(function (q) {
      var p = o.dot == null ? q.pts[q.pts.length - 1] :
        q.pts.reduce(function (a, b) { return Math.abs(b[0] - o.dot) < Math.abs(a[0] - o.dot) ? b : a; });
      s.svg.appendChild(el("circle", {cx: X(p[0]), cy: Y(p[1]), r: mini ? 5 : 6, fill: q.color, stroke: "var(--surface)", "stroke-width": 2}));
      var e = q.pts[q.pts.length - 1];
      ends.push({q: q, x: X(e[0]), y: Y(e[1]) - 12});
    });
    if (mini) return;
    /* names at the line ends, kept apart when two ends meet */
    ends.sort(function (a, b) { return a.y - b.y; });
    if (ends[1] && Math.abs(ends[1].y - ends[0].y) < 18 && Math.abs(ends[1].x - ends[0].x) < 150) ends[1].y = ends[0].y + 42;
    /* one line next to a named reference needs no name of its own */
    if (!o.ref) ends.forEach(function (e) {
      var right = e.x > s.w * 0.6;
      s.svg.appendChild(el("text", {"class": "name", x: e.x + (right ? 4 : -4), y: Math.max(14, e.y), "text-anchor": right ? "end" : "start",
        stroke: "var(--surface)", "stroke-width": 4, "paint-order": "stroke", "stroke-linejoin": "round"}, e.q.name));
    });
    var longest = o.series.reduce(function (a, b) { return b.pts.length > a.pts.length ? b : a; });
    hover(host, s, box, longest.pts.length, function (i) {
      var x = longest.pts[i][0], rows = [o.xf(x)];
      o.series.forEach(function (q) {
        var last = q.pts[q.pts.length - 1];
        if (x > last[0] + 1e-9) return;
        var p = q.pts.reduce(function (a, b) { return Math.abs(b[0] - x) < Math.abs(a[0] - x) ? b : a; });
        rows.push(q.name + ": " + (o.vf || yen)(p[1]));
      });
      return {x: X(x), rows: rows};
    });
  }

  /* two-part columns, one a year */
  function columns(host, o, mini) {
    var s = stage(host, mini), box = frame(s, mini), n = o.rows.length;
    var hi = Math.max.apply(0, o.rows.map(function (r) { return r[0] + r[1]; })) * 1.04 || 1;
    var Y = function (v) { return box.b - v / hi * (box.b - box.t); };
    var step = (box.r - box.l) / n, bw = Math.max(2, Math.min(24, step - 2));
    axes(s, box, Y, 0, hi, short, o.x[0], o.x[1], mini);
    o.rows.forEach(function (r, i) {
      var x = box.l + step * i + (step - bw) / 2, h1 = box.b - Y(r[0]), h2 = Y(r[0]) - Y(r[0] + r[1]);
      if (h1 > 0.3) s.svg.appendChild(el("rect", {x: x, y: Y(r[0]), width: bw, height: h1, rx: h2 > 3 ? 0 : Math.min(3, bw / 3), fill: A}));
      if (h2 > 2) s.svg.appendChild(el("rect", {x: x, y: Y(r[0] + r[1]), width: bw, height: Math.max(0.5, h2 - 2), rx: Math.min(3, bw / 3), fill: B}));
    });
    if (mini) return;
    hover(host, s, {l: box.l + step / 2, r: box.r - step / 2, t: box.t, b: box.b}, n, function (i) {
      return {x: box.l + step * (i + 0.5), rows: ["After " + years(i + 1), o.names[0] + ": " + yen(o.rows[i][0]), o.names[1] + ": " + yen(o.rows[i][1])]};
    });
  }

  /* a banknote that gets shorter as prices rise */
  function notes(host, o, mini) {
    var rows = mini ? o.rows.filter(function (_, i) { return i % 2 === 0; }) : o.rows;
    var s = stage(host, mini, 58 * rows.length), rh = s.h / rows.length, lab = mini ? 0 : 92, val = mini ? 0 : 112;
    var full = s.w - lab - val - 4;
    rows.forEach(function (r, i) {
      var y = rh * i + rh * 0.1, h = rh * 0.8, w = Math.max(3, full * r.part);
      s.svg.appendChild(el("rect", {x: lab + 1, y: y, width: full, height: h, rx: 6, fill: "none", stroke: "var(--line)", "stroke-width": 1.5}));
      s.svg.appendChild(el("rect", {x: lab + 1, y: y, width: w, height: h, rx: 6, fill: A}));
      if (w > 60) {
        s.svg.appendChild(el("rect", {x: lab + 6, y: y + 5, width: w - 10, height: h - 10, rx: 3, fill: "none", stroke: "#fff", "stroke-opacity": 0.55}));
        [0.36, 0.24, 0.12].forEach(function (k) { s.svg.appendChild(el("circle", {cx: lab + 1 + w / 2, cy: y + h / 2, r: h * k, fill: "none", stroke: "#fff", "stroke-opacity": 0.75})); });
      }
      if (!mini) {
        s.svg.appendChild(el("text", {x: 0, y: y + h / 2 + 5}, r.when));
        s.svg.appendChild(el("text", {"class": "name", x: s.w, y: y + h / 2 + 5, "text-anchor": "end"}, r.value));
      }
    });
  }

  /* a hundred looks at the account: filled dots are losses */
  function dots(host, o, mini) {
    var groups = mini ? o.groups.slice(0, 2) : o.groups, narrow = !mini && host.clientWidth < 520;
    var s = stage(host, mini, narrow ? 640 : 300), cols = narrow ? 1 : groups.length;
    var gw = s.w / cols, gh = narrow ? s.h / groups.length : s.h;
    groups.forEach(function (g, i) {
      var ox = narrow ? 0 : gw * i, oy = narrow ? gh * i : 0;
      var size = narrow ? gh - 40 : mini ? s.h - 8 : Math.min(gw - 26, gh - 70), c = size / 10;
      var x0 = ox + (mini ? (gw - size) / 2 : 0), y0 = oy + (mini ? 4 : 0);
      for (var k = 0; k < 100; k++) {
        /* 37 and 100 share no factor, so losses scatter evenly */
        var loss = (k * 37 + 11) % 100 < g.n;
        s.svg.appendChild(el("circle", {cx: x0 + c * (k % 10 + 0.5), cy: y0 + c * (Math.floor(k / 10) + 0.5), r: c * 0.36,
          fill: loss ? B : "none", stroke: loss ? B : A, "stroke-width": mini ? 1 : 1.5}));
      }
      if (mini) return;
      var tx = narrow ? size + 18 : x0 + 2, ty = narrow ? oy + 40 : size + 28;
      s.svg.appendChild(el("text", {"class": "name", x: tx, y: ty, style: "font-size:17px"}, g.n + " of 100"));
      s.svg.appendChild(el("text", {x: tx, y: ty + 21, style: "font-size:15px"}, g.name));
    });
  }

  /* ---- the sums ---- */
  function grow(rate, yrs, amount) {
    var r = rate / 100 / 12, bal = 0, out = [[0, 0]];
    for (var m = 1; m <= yrs * 12; m++) { bal = bal * (1 + r) + amount; if (m % 12 === 0) out.push([m / 12, bal]); }
    return out;
  }
  function below(z) {   /* normal curve, area below z */
    var x = Math.abs(z) / Math.SQRT2, t = 1 / (1 + 0.3275911 * x);
    var e = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x);
    return 0.5 * (1 + (z < 0 ? -e : e));
  }

  var TOOLS = {
    compound: function (v) {
      var pts = grow(v.ret, v.yrs, v.amt), end = pts[v.yrs][1], put = v.amt * 12 * v.yrs, gain = Math.max(0, end - put);
      var cross = 0;
      pts.forEach(function (p) { if (!cross && p[0] && p[1] >= 2 * v.amt * 12 * p[0]) cross = p[0]; });
      return {
        out: {amt: yen(v.amt), ret: pct(v.ret), yrs: years(v.yrs)},
        big: yen(end), label: "after " + years(v.yrs),
        keys: [[A, "You put in", yen(put)], [B, "Growth added", yen(gain)]],
        cap: "Each column is one year.",
        say: gain < put * 0.02 ? "With almost no growth, the habit of saving does all the work."
          : cross ? "In year " + cross + ", growth passes everything you put in. Before that, it looks slow."
          : "Growth is " + pct(gain / end * 100) + " of the total so far. Add more years and it speeds up.",
        draw: function (h, mini) {
          columns(h, {rows: pts.slice(1).map(function (p) { var c = v.amt * 12 * p[0]; return [c, Math.max(0, p[1] - c)]; }),
            names: ["You put in", "Growth"], x: ["Year 1", "Year " + v.yrs]}, mini);
        }
      };
    },
    inflation: function (v) {
      var at = function (y) { return 1 / Math.pow(1 + v.rate / 100, y); }, end = at(v.yrs);
      var steps = v.yrs < 4 ? Array.from({length: v.yrs + 1}, function (_, i) { return i; })
        : [0, 0.25, 0.5, 0.75, 1].map(function (f) { return Math.round(v.yrs * f); });
      return {
        out: {amt: yen(v.amt), rate: pct(v.rate), yrs: years(v.yrs)},
        big: yen(v.amt * end), label: "is what your " + yen(v.amt) + " will buy in " + years(v.yrs),
        keys: [[A, "Buying power left", pct(end * 100)]],
        cap: "The same money, and how much of today's shopping it covers.",
        say: v.rate === 0 ? "With no inflation, nothing is lost."
          : "At " + pct(v.rate) + " a year, cash loses half its value in about " + years(Math.round(Math.log(2) / Math.log(1 + v.rate / 100))) + ".",
        draw: function (h, mini) {
          notes(h, {rows: steps.map(function (y) { return {part: at(y), when: y ? years(y) : "Today", value: yen(v.amt * at(y))}; })}, mini);
        }
      };
    },
    leverage: function (v) {
      var f = function (m) { return Math.max(0, v.eq * (1 + v.x * m / 100)); }, end = f(v.mv), plain = v.eq * (1 + v.mv / 100);
      var a = [], b = [];
      for (var m = -50; m <= 50; m++) { a.push([m, v.eq * (1 + m / 100)]); b.push([m, f(m)]); }
      return {
        out: {eq: yen(v.eq), x: v.x === 1 ? "no loan" : trim(v.x, 1) + " times", mv: (v.mv > 0 ? "+" : "") + v.mv + "%"},
        big: end === 0 ? "All gone" : yen(end), label: end === 0 ? "You lose everything you put in" : "is what you have left from " + yen(v.eq),
        keys: [[A, "Without a loan", yen(plain)], [B, "With the loan", yen(end)]],
        cap: "Your money for every price move from -50% to +50%. Loan interest is left out.",
        say: v.x === 1 ? "With no loan, a fall hurts but you stay in the game."
          : "At " + trim(v.x, 1) + " times, a fall of " + pct(100 / v.x) + " wipes you out. You can be right later and still be out now.",
        draw: function (h, mini) {
          lines(h, {series: [{name: "Without a loan", color: A, pts: a}, {name: "With the loan", color: B, pts: b}], dot: v.mv,
            x: ["Price falls 50%", "Price rises 50%"], xf: function (x) { return "Price " + (x > 0 ? "+" : "") + x + "%"; }}, mini);
        }
      };
    },
    cash: function (v) {
      var g = v.g / 100, mg = v.m / 100, lag = Math.round(v.d / 30), hist = [], P = [], C = [], p = 0, c = 0;
      for (var m = 0; m <= 24; m++) {
        var s = 1e6 * Math.pow(1 + g, m);
        hist.push(s); p += s * mg; c -= s * (1 - mg);
        if (m >= lag) c += hist[m - lag];
        P.push([m, p]); C.push([m, c]);
      }
      var low = Math.min.apply(0, C.map(function (q) { return q[1]; })), out = C.filter(function (q) { return q[1] < 0; }).length;
      return {
        out: {g: pct(v.g), d: v.d ? v.d + " days" : "at once", m: pct(v.m)},
        big: low < 0 ? yen(-low) : "No gap", label: low < 0 ? "short of cash at the worst point" : "Cash never drops below zero",
        keys: [[A, "Profit so far", yen(p)], [B, "Cash in the bank", yen(c)]],
        cap: "Two years of a business that starts with ¥1 million in monthly sales.",
        say: low < 0 ? "It makes a profit every month, but cash is below zero for " + out + (out === 1 ? " month" : " months") + ". Getting paid sooner closes the gap."
          : "Customers pay soon enough to cover the costs. Make them pay later and watch the gap open.",
        draw: function (h, mini) {
          lines(h, {series: [{name: "Profit", color: A, pts: P}, {name: "Cash", color: B, pts: C}], sink: C,
            x: ["Month 0", "Month 24"], xf: function (x) { return "Month " + x; }}, mini);
        }
      };
    },
    drawdown: function (v) {
      var floor = 1 - v.loss / 100, need = (1 / floor - 1) * 100, yrs = Math.log(1 / floor) / Math.log(1 + v.ret / 100);
      var span = Math.max(1, yrs * 0.06), pts = [[-span, 100], [0, floor * 100]];
      for (var i = 1; i <= 60; i++) pts.push([yrs * i / 60, floor * 100 * Math.pow(1 + v.ret / 100, yrs * i / 60)]);
      return {
        out: {loss: "-" + v.loss + "%", ret: pct(v.ret)},
        big: trim(yrs, 1) + (trim(yrs, 1) === "1" ? " year" : " years"), label: "to get back to where you started",
        keys: [[A, "Gain you need", "+" + pct(need)]],
        cap: "Value of 100 before the fall.",
        say: "A fall of " + v.loss + "% needs a gain of " + pct(need) + ". Many people sell during the climb, because nothing seems to happen.",
        draw: function (h, mini) {
          lines(h, {series: [{name: "Your money", color: A, pts: pts, wash: true}], ref: {y: 100, text: "Where you started"},
            x: ["The fall", trim(yrs, 1) + " years later"], yf: function (n) { return String(Math.round(n)); },
            vf: function (n) { return String(Math.round(n)); }, xf: function (x) { return x <= 0 ? "The fall" : "Year " + trim(x, 1); }}, mini);
        }
      };
    },
    timerate: function (v) {
      var a = grow(v.r1, v.y1, 20000), b = grow(v.r2, v.y2, 20000), va = a[v.y1][1], vb = b[v.y2][1], slow = va >= vb;
      return {
        out: {r1: pct(v.r1), y1: years(v.y1), r2: pct(v.r2), y2: years(v.y2)},
        big: slow ? "Patience wins" : "Speed wins", label: "by " + yen(Math.abs(va - vb)),
        keys: [[A, "Patient", yen(va)], [B, "Fast", yen(vb)]],
        cap: "Both save ¥20,000 a month and stop when their years are up.",
        say: slow ? pct(v.r1) + " for " + years(v.y1) + " beats " + pct(v.r2) + " for " + years(v.y2) + ". The extra years did it."
          : "The higher return wins here. But it needs " + pct(v.r2) + " every year for " + years(v.y2) + ", and very few people manage that.",
        draw: function (h, mini) {
          lines(h, {series: [{name: "Patient", color: A, pts: a}, {name: "Fast", color: B, pts: b}],
            x: ["Start", "Year " + Math.max(v.y1, v.y2)], xf: function (x) { return x ? "Year " + x : "Start"; }}, mini);
        }
      };
    },
    checking: function (v) {
      var p = function (y) { return Math.round(100 * below(-(v.r / 100 * y) / (v.v / 100 * Math.sqrt(y)))); };
      var d = p(1 / 252), y1 = p(1), y10 = p(10);
      return {
        out: {r: pct(v.r), v: pct(v.v)},
        big: d + " of 100", label: "daily looks show a loss",
        keys: [[B, "A look that shows a loss", ""], [A, "A look that shows a gain", ""]],
        cap: "One dot is one look at the same investment. This assumes returns follow a normal curve, which real markets only roughly do.",
        say: "Look once a year and " + y1 + " of 100 show a loss. Look every ten years and it is " + y10 + ". The investment did not change.",
        draw: function (h, mini) {
          dots(h, {groups: mini ? [{n: d}, {n: y10}] : [{n: d, name: "Every day"}, {n: y1, name: "Every year"}, {n: y10, name: "Every 10 years"}]}, mini);
        }
      };
    },
    fees: function (v) {
      var gross = grow(v.ret, v.yrs, 20000), net = grow(v.ret - v.fee, v.yrs, 20000), G = gross[v.yrs][1], N = net[v.yrs][1];
      return {
        out: {fee: trim(v.fee, 2) + "%", ret: pct(v.ret), yrs: years(v.yrs)},
        big: pct((G - N) / G * 100), label: "of your final money goes to the fee",
        keys: [[A, "You keep", yen(N)], [B, "The fee takes", yen(G - N)]],
        cap: "Saving ¥20,000 a month. Each column is one year.",
        say: v.fee === 0 ? "No fee, so you keep everything."
          : "A " + trim(v.fee, 2) + "% yearly fee costs " + yen(G - N) + " over " + years(v.yrs) + ". Most of it goes in the last years.",
        draw: function (h, mini) {
          columns(h, {rows: gross.slice(1).map(function (q, i) { return [net[i + 1][1], q[1] - net[i + 1][1]]; }),
            names: ["You keep", "The fee takes"], x: ["Year 1", "Year " + v.yrs]}, mini);
        }
      };
    }
  };
  window.LUMINA_TOOLS = TOOLS;

  /* ---- wiring ---- */
  $$("[data-tool]").forEach(function (box) {
    var run = TOOLS[box.dataset.tool], inputs = $$("[data-in]", box), chart = box.querySelector("[data-chart]"), timer;
    function read() { var v = {}; inputs.forEach(function (i) { v[i.dataset.in] = +i.value; }); return v; }
    function show() {
      var r = run(read());
      inputs.forEach(function (i) {
        box.querySelector('[data-out="' + i.dataset.in + '"]').textContent = r.out[i.dataset.in];
        i.setAttribute("aria-valuetext", r.out[i.dataset.in]);
      });
      box.querySelector("[data-big]").textContent = r.big;
      box.querySelector("[data-big-label]").textContent = r.label;
      var keys = box.querySelector("[data-keys]"); keys.textContent = "";
      r.keys.forEach(function (k) {
        var li = document.createElement("li"), sw = document.createElement("i"), b = document.createElement("b");
        sw.style.background = k[0]; b.textContent = k[2];
        li.append(sw, k[1] + (k[2] ? " " : ""), b); keys.appendChild(li);
      });
      box.querySelector("[data-cap]").textContent = r.cap;
      r.draw(chart, false);
      /* read aloud only after the slider rests */
      clearTimeout(timer);
      timer = setTimeout(function () { box.querySelector("[data-say]").textContent = r.say; }, timer ? 250 : 0);
    }
    inputs.forEach(function (i) { i.addEventListener("input", show); });
    var w = chart.clientWidth;
    addEventListener("resize", function () { if (chart.clientWidth !== w) { w = chart.clientWidth; show(); } });
    show();
  });
  $$("[data-mini]").forEach(function (host) {
    var v = {};
    $$('[data-defaults="' + host.dataset.mini + '"] i').forEach(function (i) { v[i.dataset.id] = +i.dataset.v; });
    TOOLS[host.dataset.mini](v).draw(host, true);
  });
})();
