/* Theme, search, the wallet of notes, and the engraved line art. */
(function () {
  "use strict";
  var doc = document, root = doc.documentElement, base = doc.body.dataset.root || "";
  var calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $$ = function (sel, el) { return [].slice.call((el || doc).querySelectorAll(sel)); };

  /* ---- light or dark ---- */
  var dark = matchMedia("(prefers-color-scheme: dark)");
  var btn = doc.querySelector("[data-theme-btn]");
  function isDark() { return root.dataset.theme ? root.dataset.theme === "dark" : dark.matches; }
  function label() { btn.setAttribute("aria-label", "Switch to " + (isDark() ? "light" : "dark") + " colours"); }
  if (btn) {
    label();
    btn.addEventListener("click", function () {
      root.dataset.theme = isDark() ? "light" : "dark";
      try { localStorage.setItem("lumina-theme", root.dataset.theme); } catch (e) {}
      label();
      doc.dispatchEvent(new Event("lumina:theme"));
    });
  }

  /* ---- line art ----
     The pattern on a banknote is a family of closed curves, each the same wave
     shifted a little. Drawn together they weave. The seed is the lesson's id,
     so a lesson always gets its own pattern. */
  function rng(text) {
    var h = 2166136261;
    for (var i = 0; i < text.length; i++) h = Math.imul(h ^ text.charCodeAt(i), 16777619);
    return function () {
      h = Math.imul(h ^ (h >>> 15), 2246822507); h = Math.imul(h ^ (h >>> 13), 3266489909); h ^= h >>> 16;
      return (h >>> 0) / 4294967296;
    };
  }
  function band(ctx, cx, cy, r, amp, waves, lines, turn, upto) {
    var steps = Math.max(160, waves * 14);
    for (var k = 0; k < lines * upto; k++) {
      var shift = (k / lines) * Math.PI * 2;
      ctx.beginPath();
      for (var i = 0; i <= steps; i++) {
        var t = (i / steps) * Math.PI * 2;
        var d = r + amp * Math.cos(waves * t + shift) + amp * 0.35 * Math.cos(waves * 2 * t - shift);
        var x = cx + d * Math.cos(t + turn), y = cy + d * Math.sin(t + turn);
        if (i) ctx.lineTo(x, y); else ctx.moveTo(x, y);
      }
      ctx.stroke();
    }
  }
  function paint(canvas, upto) {
    var box = canvas.getBoundingClientRect(), w = canvas.offsetWidth, h = canvas.offsetHeight;
    if (!w || !h || !box.width) return false;
    var dpr = Math.min(2, window.devicePixelRatio || 1);
    if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
      canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr);
    }
    var ctx = canvas.getContext("2d");
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, w, h);
    var host = canvas.closest("[data-art]");
    var rand = rng(host ? host.dataset.art : "lumina");
    var n1 = 6 + Math.floor(rand() * 9), n2 = 9 + Math.floor(rand() * 14), n3 = 5 + Math.floor(rand() * 6);
    var big = w > 560, small = h < 130 && !big, cover = host && host.classList.contains("cover");
    var cx = big ? w * 0.81 : small ? w * 0.8 : w * (cover ? 0.5 : 0.86);
    var cy = big ? h * 0.52 : small ? h * 0.5 : h * (cover ? 0.56 : 0.2);
    var R = big ? Math.min(h * 0.62, w * 0.27) : small ? Math.max(h * 0.95, 50) : cover ? w * 0.62 : w * 0.52;
    ctx.strokeStyle = "#fff"; ctx.lineWidth = big ? 1 : 0.8;

    /* the long waves behind everything */
    var rows = small || cover ? 5 : 11, f = (2 + rand() * 2) * Math.PI / w, lift = h * (0.1 + rand() * 0.08);
    ctx.globalAlpha = big ? 0.13 : 0.12;
    for (var g = 0; g < rows * upto; g++) {
      ctx.beginPath();
      for (var x = 0; x <= w; x += 6) {
        var y = h * (g + 0.5) / rows + lift * Math.sin(f * x + g * 0.55) * Math.cos(f * 0.5 * x - g * 0.3);
        if (x) ctx.lineTo(x, y); else ctx.moveTo(x, y);
      }
      ctx.stroke();
    }
    /* the rosette: outer lace, middle weave, inner star */
    var dim = big ? 1 : small || cover ? 0.85 : 0.6;
    ctx.globalAlpha = 0.44 * dim; band(ctx, cx, cy, R * 0.82, R * 0.13, n2 * 2, big ? 9 : 5, rand(), upto);
    ctx.globalAlpha = 0.52 * dim; band(ctx, cx, cy, R * 0.5, R * 0.17, n1, big ? 14 : 7, rand(), upto);
    ctx.globalAlpha = 0.62 * dim; band(ctx, cx, cy, R * 0.2, R * 0.09, n3, big ? 8 : 5, rand(), upto);
    return true;
  }
  function engrave(canvas) {
    if (calm || !canvas.closest(".note")) { paint(canvas, 1); return; }
    var start = performance.now();
    (function step(now) {
      var p = Math.min(1, Math.max(0.03, (now - start) / 900));
      if (paint(canvas, 1 - Math.pow(1 - p, 3)) && p < 1) requestAnimationFrame(step);
    })(start);
  }
  var canvases = $$("canvas.art");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (seen) {
      seen.forEach(function (s) {
        if (!s.isIntersecting) return;
        io.unobserve(s.target); s.target.dataset.done = "1"; engrave(s.target);
      });
    }, {rootMargin: "200px"});
    canvases.forEach(function (c) { io.observe(c); });
  } else canvases.forEach(function (c) { c.dataset.done = "1"; paint(c, 1); });
  var again;
  addEventListener("resize", function () {
    clearTimeout(again);
    again = setTimeout(function () { canvases.forEach(function (c) { if (c.dataset.done) paint(c, 1); }); }, 150);
  });

  /* ---- the wallet: one note in front, the others behind it ---- */
  $$("[data-wallet]").forEach(function (wallet) {
    var notes = $$(".note", wallet);
    if (notes.length < 2) return;
    var order = notes.slice();
    function place(focus) {
      order.forEach(function (note, i) {
        note.style.setProperty("--i", i);
        note.classList.toggle("back", i > 0);
        note.querySelector(".note-body").inert = i > 0;
      });
      if (focus) {
        order[0].querySelector(".note-body a").focus({preventScroll: true});
        engrave(order[0].querySelector("canvas"));
      }
    }
    wallet.classList.add("on");
    place(false);
    notes.forEach(function (note) {
      note.querySelector(".note-tab").addEventListener("click", function () {
        order = [note].concat(order.filter(function (n) { return n !== note; }));
        place(true);
      });
    });
  });

  /* ---- search ---- */
  var box = doc.getElementById("search"), q = doc.getElementById("q");
  var list = doc.getElementById("q-list"), count = doc.getElementById("q-count");
  function open() {
    if (!window.LUMINA_INDEX && !doc.getElementById("idx")) {
      var s = doc.createElement("script");
      s.id = "idx"; s.src = base + "static/search-index.js?v=" + doc.body.dataset.v; s.onload = find;
      doc.head.appendChild(s);
    }
    box.showModal(); q.select();
  }
  function find() {
    var words = q.value.toLowerCase().split(/\s+/).filter(Boolean);
    list.textContent = ""; count.textContent = "";
    if (!words.length || !window.LUMINA_INDEX) return;
    var hits = [];
    window.LUMINA_INDEX.forEach(function (row) {
      var title = row[1].toLowerCase(), all = (title + " " + row[2] + " " + row[0] + " " + row[4]).toLowerCase();
      if (!words.every(function (w) { return all.indexOf(w) >= 0; })) return;
      hits.push([words.filter(function (w) { return title.indexOf(w) >= 0; }).length * 2 + (row[0] === "Reading" ? 0 : 1), row]);
    });
    hits.sort(function (a, b) { return b[0] - a[0]; });
    hits.slice(0, 30).forEach(function (h) {
      var r = h[1], li = doc.createElement("li"), a = doc.createElement("a");
      a.href = /^https?:/.test(r[3]) ? r[3] : base + r[3];
      [["span", r[0]], ["b", r[1]], ["em", r[2]]].forEach(function (part) {
        var e = doc.createElement(part[0]); e.textContent = part[1]; a.appendChild(e);
      });
      li.appendChild(a); list.appendChild(li);
    });
    count.textContent = hits.length ? hits.length + (hits.length === 1 ? " result" : " results") : "Nothing found. Try a shorter word.";
  }
  if (box && box.showModal) {
    $$("[data-search-open]").forEach(function (b) { b.addEventListener("click", open); });
    q.addEventListener("input", find);
    q.addEventListener("keydown", function (e) {
      if (e.key === "Enter") { e.preventDefault(); var first = list.querySelector("a"); if (first) first.click(); }
    });
    box.addEventListener("click", function (e) { if (e.target === box || e.target.closest("#q-list a")) box.close(); });
    doc.addEventListener("keydown", function (e) {
      if (e.key !== "/" || e.ctrlKey || e.metaKey || /^(INPUT|TEXTAREA|SELECT)$/.test(doc.activeElement.tagName)) return;
      e.preventDefault(); open();
    });
  }

  /* ---- left and right arrows move between days, weeks and lessons ---- */
  doc.addEventListener("keydown", function (e) {
    if (e.altKey || e.ctrlKey || e.metaKey || e.shiftKey || (box && box.open)) return;
    if (/^(INPUT|TEXTAREA|SELECT)$/.test(doc.activeElement.tagName)) return;
    var link = e.key === "ArrowLeft" ? doc.querySelector("nav a[rel=prev]") :
      e.key === "ArrowRight" ? doc.querySelector("nav a[rel=next]") : null;
    if (link) link.click();
  });

  /* ---- filters ---- */
  $$("[data-filter]").forEach(function (group) {
    $$("button", group).forEach(function (b) {
      b.addEventListener("click", function () {
        $$("button", group).forEach(function (o) { o.setAttribute("aria-pressed", String(o === b)); });
        $$(group.dataset.filter).forEach(function (el) { el.hidden = !!b.dataset.kind && el.dataset.kind !== b.dataset.kind; });
      });
    });
  });
  $$("[data-find]").forEach(function (input) {
    var items = $$(input.dataset.find), note = input.parentNode.querySelector("[data-find-count]");
    input.addEventListener("input", function () {
      var v = input.value.trim().toLowerCase(), n = 0;
      items.forEach(function (li) { var ok = !v || li.textContent.toLowerCase().indexOf(v) >= 0; li.hidden = !ok; n += ok; });
      note.textContent = v ? (n ? n + " found" : "Nothing found. Try a shorter word.") : "";
    });
  });
  /* a link to one book opens that book */
  function openTarget() {
    var el = location.hash.length > 1 && doc.getElementById(decodeURIComponent(location.hash.slice(1)));
    var d = el && el.classList.contains("book") && el.querySelector("details");
    if (d) d.open = true;
  }
  addEventListener("hashchange", openTarget); openTarget();
})();
