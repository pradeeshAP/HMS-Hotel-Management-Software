/* Aviv document export (user request 2026-11-16)
   One small shared script for every screen. Every Export / Print / Download control carries data-doc="…":
     data-doc="export"  – opens an A4 preview of what is on this screen (title, figures, every table) with PDF · Word · Excel · Print
     data-doc="pdf" | "word" | "excel" | "print" – saves / prints the report or document it sits on
   Real files are written in the browser: .pdf (own writer), .docx and .xlsx (own store-only zip). Print uses the browser print dialog
   and prints only the document, never the menus.
   Optional attributes: data-doc-scope="css selector" (what to export), data-doc-title="Title" (file and sheet title),
   data-doc-formats="pdf excel print" (only these downloads), data-doc-landscape (always landscape),
   data-doc-skip="Balance|Status" (table columns left out of the document) – added 2026-12-03 (client notes, RS-26).
   Plain JavaScript, no library. The Theme Studio script loads this file on every page. */
(function () {
  "use strict";
  if (window.__avivDoc) return;
  window.__avivDoc = true;

  var BRAND = "The Aviv Kochi";
  var ADDRESS = "Bristow Road, Willingdon Island, Kochi 682 003, Kerala · GSTIN 32AACCE1226H1Z9";
  var SPRITE = "/assets/icons/sprite.svg#";
  var state = { model: null, lastTrigger: null };

  /* ───────── helpers ───────── */
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; });
  }
  function ico(name, size) {
    size = size || 16;
    return '<svg class="icon" width="' + size + '" height="' + size + '" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="' + SPRITE + name + '"/></svg>';
  }
  function squash(s) { return String(s == null ? "" : s).replace(/\s+/g, " ").trim(); }
  function slug(s) { return squash(s).toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "") || "report"; }
  function pad2(n) { return (n < 10 ? "0" : "") + n; }

  /* ───────── reading the page into a model ───────── */
  var SKIP_TAG = /^(SCRIPT|STYLE|SVG|INPUT|SELECT|TEXTAREA|BUTTON|NOSCRIPT|TEMPLATE|IFRAME|CANVAS|LINK|META|FORM|NAV)$/;
  var SKIP_CLASS = /(^|\s)(sr-only|no-print|modal|fd-toast|page-header|hfilter|hctl|dpk|dpk-pop|stabs__list|rv-acts|rep-dl|rep-top|paper-bar|breadcrumb|hk-sys|rt__menu|rt__more|variants-nav|btn|pg|pgw__pager|code-chip|nav__list|paper__foot)(\s|$)/;
  var BLOCK = /^(DIV|P|SECTION|ARTICLE|HEADER|FOOTER|ASIDE|UL|OL|LI|DL|DT|DD|TR|TBODY|THEAD|TFOOT|FIGURE|FIGCAPTION|MAIN|ADDRESS|BLOCKQUOTE|DETAILS|SUMMARY|FIELDSET|LEGEND|H[1-6])$/;

  function skipNode(n, needVisible) {
    if (n.nodeType !== 1) return true;
    if (SKIP_TAG.test(n.tagName.toUpperCase())) return true;
    if (n.hasAttribute("hidden") || n.getAttribute("aria-hidden") === "true") return true;
    var c = n.getAttribute("class") || "";
    if (c && SKIP_CLASS.test(c)) return true;
    if (needVisible && n.getClientRects().length === 0) return true;
    return false;
  }

  /* plain text of a node, without buttons, icons, screen-reader helpers or hidden duplicates */
  function plain(n, needVisible) {
    if (n.nodeType === 3) return n.nodeValue;
    if (skipNode(n, needVisible)) return "";
    var out = "";
    for (var i = 0; i < n.childNodes.length; i++) {
      var ch = n.childNodes[i];
      var t = plain(ch, needVisible);
      if (ch.nodeType === 1 && t) {
        var tag = ch.tagName.toUpperCase();
        out += " " + t + " ";
      } else out += t;
    }
    return out;
  }
  function clean(n, needVisible) { return squash(plain(n, needVisible)); }

  function headText(th) {
    var a = th.querySelector(".srt-l--a");
    return clean(a || th, false).replace(/[▲▼↑↓]+/g, "").trim();
  }

  var DROP_HEAD = /^(select|actions?|open|more|view|edit|print|download|#|✓|)$/i;
  function tableBlock(tb, needVisible) {
    var head = [], rows = [], foot = [];
    var hr = tb.querySelector("thead tr");
    if (!hr) {
      var first = tb.querySelector("tr");
      if (first && first.children.length && Array.prototype.every.call(first.children, function (c) { return c.tagName === "TH"; })) hr = first;
    }
    if (hr) {
      Array.prototype.forEach.call(hr.children, function (c) { head.push(headText(c)); });
    }
    function takeRows(sec, into) {
      Array.prototype.forEach.call(sec.querySelectorAll(":scope > tr"), function (tr) {
        if (tr === hr) return;
        if (tr.hidden || tr.getAttribute("aria-hidden") === "true") return;
        if (needVisible && tr.getClientRects().length === 0) return;
        if (/(^|\s)(fd-empty-row|fd-after)(\s|$)/.test(tr.className || "")) return;
        var cells = [];
        Array.prototype.forEach.call(tr.children, function (c) {
          var t = clean(c, false);
          var span = parseInt(c.getAttribute("colspan") || "1", 10) || 1;
          cells.push(t);
          for (var k = 1; k < span; k++) cells.push("");
        });
        if (cells.some(function (x) { return x; })) into.push(cells);
      });
    }
    var bodies = tb.tBodies.length ? Array.prototype.slice.call(tb.tBodies) : [tb];
    bodies.forEach(function (b) { takeRows(b, rows); });
    if (tb.tFoot) takeRows(tb.tFoot, foot);
    var width = Math.max(head.length, rows.reduce(function (m, r) { return Math.max(m, r.length); }, 0), foot.reduce(function (m, r) { return Math.max(m, r.length); }, 0));
    function fit(r) { while (r.length < width) r.push(""); return r; }
    head = fit(head.slice()); rows.forEach(fit); foot.forEach(fit);
    // drop columns that only hold actions / ticks / nothing
    var keep = [];
    for (var c = 0; c < width; c++) {
      var any = rows.some(function (r) { return r[c]; }) || foot.some(function (r) { return r[c]; });
      var drop = DROP_HEAD.test(head[c] || "") && (!head[c] || !any || /^(select|actions?)$/i.test(head[c]));
      if (any && !drop) keep.push(c);
      else if (!any && head[c] && !drop) keep.push(c);
    }
    if (!keep.length) keep = head.map(function (_, i) { return i; });
    function pick(r) { return keep.map(function (i) { return r[i]; }); }
    var cap = tb.querySelector("caption");
    return { t: "table", caption: cap ? squash(cap.textContent) : "", head: pick(head), rows: rows.map(pick), foot: foot.map(pick) };
  }

  function kvBlock(dl, needVisible) {
    var items = [], k = "";
    Array.prototype.forEach.call(dl.querySelectorAll("dt, dd"), function (n) {
      var t = clean(n, needVisible);
      if (n.tagName === "DT") k = t; else { if (k || t) items.push([k, t]); k = ""; }
    });
    return { t: "kv", items: items };
  }

  /* walks the content in reading order: headings, text lines, key/value lists and tables */
  function walkInto(root, out, opts) {
    var buf = [];
    function flush() {
      var t = squash(buf.join(" "));
      buf = [];
      if (t.length > 1 && !/^[·•\-–|/]+$/.test(t)) out.push({ t: "p", text: t });
    }
    function go(el) {
      for (var i = 0; i < el.childNodes.length; i++) {
        var n = el.childNodes[i];
        if (n.nodeType === 3) { buf.push(n.nodeValue); continue; }
        if (skipNode(n, opts.visible)) continue;
        var tag = n.tagName.toUpperCase();
        if (tag === "TABLE") {
          flush();
          if (opts.tablesOnly && n.closest(".variants, .modal, .hfilter, .dpk, details")) continue;
          var tb = tableBlock(n, opts.visible);
          if (tb.rows.length || tb.foot.length) { tb.heading = opts.pendingHeading || ""; opts.pendingHeading = ""; out.push(tb); }
          continue;
        }
        if (tag === "DL") { flush(); var kv = kvBlock(n, opts.visible); if (kv.items.length) out.push(kv); continue; }
        if (/(^|\s)rep-summary(\s|$)/.test(n.getAttribute("class") || "")) {
          flush();
          var its = [];
          Array.prototype.forEach.call(n.children, function (d) {
            var v = d.querySelector("strong"), l = d.querySelector("span");
            if (v && l) its.push([clean(l, false), clean(v, false)]);
          });
          if (its.length) out.push({ t: "kv", items: its });
          continue;
        }
        if (/^H[1-6]$/.test(tag)) { flush(); var h = clean(n, opts.visible); if (h) { out.push({ t: "h", text: h }); opts.pendingHeading = h; } continue; }
        if (BLOCK.test(tag)) { flush(); go(n); flush(); continue; }
        buf.push(" " + clean(n, opts.visible) + " ");
      }
    }
    go(root);
    flush();
  }

  function tidy(blocks) {
    var res = [];
    blocks.forEach(function (b) {
      var last = res[res.length - 1];
      if (b.t === "p" && last && last.t === "p" && last.text === b.text) return;
      if (b.t === "h" && last && last.t === "h" && last.text === b.text) return;
      if (b.t === "h") {
        // a heading with nothing under it
        var p = res[res.length - 1];
        if (p && p.t === "h") res.pop();
      }
      res.push(b);
    });
    if (res.length && res[res.length - 1].t === "h") res.pop();
    return res;
  }

  function topbarInfo() {
    var d = document.querySelector(".topbar__date time");
    var clock = document.querySelector(".topbar__clock");
    var user = document.querySelector(".topbar__user-name");
    return {
      date: d ? squash(d.textContent) : "Thu 22 Oct 2026",
      iso: d && d.getAttribute("datetime") ? d.getAttribute("datetime") : "2026-10-22",
      time: clock ? squash(clock.textContent) : "09:42",
      user: user ? squash(user.textContent) : "Anita Mohan"
    };
  }
  function dmy(iso) { var p = iso.split("-"); return p[2] + "-" + p[1] + "-" + p[0]; }

  function baseModel(title, code, sub) {
    var tb = topbarInfo();
    return {
      title: title, code: code, sub: sub || "",
      meta: ["Business date " + dmy(tb.iso), "Run by " + tb.user + " · " + dmy(tb.iso) + " " + tb.time],
      fileDate: dmy(tb.iso), blocks: []
    };
  }

  /* the whole screen */
  function pageModel(scope, titleOverride) {
    var main = scope || document.getElementById("main") || document.querySelector("main") || document.body;
    var h1 = document.querySelector(".page-header__title");
    var title = titleOverride || (h1 ? clean(h1, false) : squash(document.title.split("·")[0]));
    var code = (document.body.getAttribute("data-screen") || (main.getAttribute && main.getAttribute("data-code")) || "").trim();
    var m = baseModel(title, code, "");
    var out = [], opts = { visible: true, pendingHeading: "" };
    walkInto(main, out, opts);
    if (!out.some(function (b) { return b.t === "table"; })) {
      // tables hidden by a view switch (e.g. the list view of a board): take them too
      var seen = out, hiddenOut = [];
      walkInto(main, hiddenOut, { visible: false, pendingHeading: "", tablesOnly: true });
      hiddenOut = hiddenOut.filter(function (b) { return b.t === "table"; });
      // keep what is on screen when no hidden table exists
      out = hiddenOut.length ? hiddenOut : seen;
    }
    m.blocks = tidy(out);
    // a screen with the title only
    if (m.blocks.filter(function (b) { return b.t !== "h"; }).length === 0) m.blocks.push({ t: "p", text: "No rows are shown on this screen at the moment." });
    return m;
  }

  /* a paper document (voucher, report page, notice …) */
  function paperModel(paper, titleOverride) {
    var strong = paper.querySelector(".paper__meta strong, .paper__title, h1, h2");
    var title = titleOverride || (strong ? clean(strong, false) : "");
    var docNo = "";
    if (!title || /^[A-Z]{1,6}[- ]?[\d][\w\-\/]*$/.test(title)) {
      // the paper only carries a document number: the screen title names the file
      docNo = title;
      var h1 = document.querySelector(".page-header__title");
      title = h1 ? clean(h1, false) : squash(document.title.split("·")[0]);
    }
    var code = (document.body.getAttribute("data-screen") || "").trim();
    var m = baseModel(title, code, "");
    var meta = paper.querySelector(".paper__meta");
    if (meta) {
      var mc = meta.cloneNode(true);
      Array.prototype.forEach.call(mc.querySelectorAll("br"), function (br) { br.replaceWith("|"); });
      var st = mc.querySelector("strong");
      if (st) st.remove();
      var lines = mc.textContent.split("|").map(squash).filter(Boolean);
      if (lines.length) m.meta = lines;
    }
    if (docNo) m.meta.unshift("No. " + docNo);
    var brand = paper.querySelector(".paper__brand");
    if (brand) {
      var b = brand.cloneNode(true), sm = b.querySelector("small");
      m.brand = squash(b.firstChild ? b.firstChild.textContent : "") || BRAND;
      m.address = sm ? squash(sm.textContent) : ADDRESS;
    }
    var out = [], opts = { visible: false, pendingHeading: "" };
    Array.prototype.forEach.call(paper.children, function (ch) {
      if (/(^|\s)(paper__head|paper__foot)(\s|$)/.test(ch.className || "")) return;
      if (skipNode(ch, false)) return;
      var tag = ch.tagName.toUpperCase();
      var holder = document.createElement("div");
      holder.appendChild(ch.cloneNode(true));
      // cloned nodes have no layout: read them without the visibility test
      walkInto(holder, out, opts);
    });
    m.blocks = tidy(out);
    return m;
  }

  /* ───────── the A4 preview ───────── */
  function blockHtml(b) {
    if (b.t === "h") return '<h3 class="rep-h">' + esc(b.text) + "</h3>";
    if (b.t === "p") return '<p class="doc-line">' + esc(b.text) + "</p>";
    if (b.t === "kv") {
      return '<dl class="doc-kv">' + b.items.map(function (kv) { return "<div><dt>" + esc(kv[0]) + "</dt><dd>" + esc(kv[1]) + "</dd></div>"; }).join("") + "</dl>";
    }
    if (b.t === "table") {
      var h = b.heading ? "" : (b.caption ? '<h3 class="rep-h">' + esc(b.caption) + "</h3>" : "");
      var th = b.head.some(function (x) { return x; }) ? "<thead><tr>" + b.head.map(function (x) { return '<th scope="col">' + esc(x) + "</th>"; }).join("") + "</tr></thead>" : "";
      var tr = b.rows.map(function (r) { return "<tr>" + r.map(function (x, i) { return '<td class="dt__td" data-label="' + esc(b.head[i] || "") + '">' + esc(x) + "</td>"; }).join("") + "</tr>"; }).join("");
      var tf = b.foot.length ? "<tfoot>" + b.foot.map(function (r) { return "<tr>" + r.map(function (x) { return "<th>" + esc(x) + "</th>"; }).join("") + "</tr>"; }).join("") + "</tfoot>" : "";
      return h + '<div class="s-scroll"><table class="dt__table rep-table doc-table">' + th + "<tbody>" + tr + "</tbody>" + tf + "</table></div>";
    }
    return "";
  }

  function wide(m) {
    if (m.land) return true;
    return m.blocks.some(function (b) { return b.t === "table" && b.head.length > 6; });
  }

  function ensureStyle() {
    if (document.getElementById("docpv-style")) return;
    var st = document.createElement("style");
    st.id = "docpv-style";
    st.textContent =
      ".docpv{display:none}.docpv.is-open{display:grid;animation:av-fade 200ms ease-out}" +
      ".docpv .doc-line{margin:6px 0;font-size:13px;color:#1a1f1c}" +
      ".docpv .doc-kv{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px 16px;margin:10px 0}" +
      ".docpv .doc-kv>div{padding:8px 10px;border:1px solid #e1ddd0;border-radius:8px}.docpv .doc-kv dt{font-size:11.5px;color:#5d665f}.docpv .doc-kv dd{margin:2px 0 0;font-weight:700}" +
      ".docpv .doc-table{width:100%;border-collapse:collapse;font-size:12px}.docpv .doc-table th,.docpv .doc-table td{padding:5px 8px;border-bottom:1px solid #e7e3da;text-align:left;vertical-align:top;white-space:normal}" +
      ".docpv .doc-table thead th{background:#f3f1ea;font-weight:700}.docpv .doc-table tfoot th{border-top:1px solid #cfc9b8;background:#f3f1ea}" +
      ".docpv .doc-note{display:inline-flex;align-items:center;gap:6px;margin-right:auto;color:var(--ink-3,#5d665f);font-size:12.5px}" +
      ".docpv .paper-bar.rep-dl{justify-content:flex-end}" +
      "@media print{" +
      "body.docpv-printing>*:not(.docpv):not(#docpv-print){display:none!important}" +
      "body.docpv-printing .docpv.modal{display:block!important;position:static!important;inset:auto!important;padding:0!important;background:#fff!important;animation:none!important}" +
      "body.docpv-printing .docpv .modal__box{display:block!important;height:auto!important;max-height:none!important;overflow:visible!important;background:#fff!important;box-shadow:none!important;animation:none!important}" +
      "body.docpv-printing .docpv .modal__head,body.docpv-printing .docpv .paper-bar,body.docpv-printing .docpv .modal__backdrop{display:none!important}" +
      "body.docpv-printing .docpv .modal__body{display:block!important;max-width:none!important;padding:0!important;overflow:visible!important}" +
      "body.docpv-printing .docpv .paper{box-shadow:none!important;max-width:none!important;padding:0!important;border-radius:0!important}" +
      "body.docpv-printing #docpv-print{display:block!important;padding:0!important}" +
      "body.docpv-printing #docpv-print .paper{box-shadow:none!important;max-width:none!important;padding:0!important;border-radius:0!important;margin:0!important}" +
      "body.docpv-printing #docpv-print .paper-bar{display:none!important}" +
      "body.docpv-printing #docpv-print .paper{break-after:page;break-inside:auto}body.docpv-printing #docpv-print .paper:last-child{break-after:auto}" +
      ".docpv .doc-table tr{break-inside:avoid}.docpv .doc-table thead{display:table-header-group}}" +
      "#docpv-print{display:none}";
    document.head.appendChild(st);
  }

  function setPage(landscape) {
    var s = document.getElementById("docpv-page");
    if (!s) { s = document.createElement("style"); s.id = "docpv-page"; document.head.appendChild(s); }
    s.textContent = "@media print{@page{size:A4 " + (landscape ? "landscape" : "portrait") + ";margin:12mm}}";
  }

  function closePreview() {
    var p = document.getElementById("docpv");
    if (p) p.parentNode.removeChild(p);
    document.documentElement.classList.remove("docpv-lock");
    if (state.lastTrigger && state.lastTrigger.focus) { try { state.lastTrigger.focus(); } catch (e) { /* ignore */ } }
  }

  function openPreview(model, trigger) {
    ensureStyle();
    closePreview();
    // an export started from a pop-up (e.g. "Export … – Download"): close that pop-up so the preview is not hidden behind it
    var tg = location.hash.length > 1 ? document.getElementById(decodeURIComponent(location.hash.slice(1))) : null;
    if (tg && tg.classList && tg.classList.contains("modal")) location.hash = "#main";
    state.model = model;
    state.lastTrigger = trigger || null;
    var w = wide(model);
    function ok(f) { return !model.formats || model.formats.indexOf(f) >= 0; }
    var brand = model.brand || BRAND, addr = model.address || ADDRESS;
    var box = document.createElement("div");
    box.className = "modal modal--full rep-pv docpv";
    box.id = "docpv";
    box.setAttribute("role", "dialog");
    box.setAttribute("aria-modal", "true");
    box.setAttribute("aria-labelledby", "docpv-t");
    box.innerHTML =
      '<a class="modal__backdrop" href="#" data-docpv-close aria-label="Close" tabindex="-1"></a>' +
      '<div class="modal__box"><div class="modal__head"><div><h2 class="modal__title" id="docpv-t">' + esc(model.title) + ' – preview</h2>' +
      '<p class="modal__desc">' + esc(model.code ? model.code + " · " : "") + 'A4 ' + (w ? "landscape " : "") + 'preview of the document · choose ' + (model.formats ? model.formats.map(function (f) { return f === "pdf" ? "PDF" : f.charAt(0).toUpperCase() + f.slice(1); }).join(", ") : "PDF, Word, Excel or Print") + ' below</p></div>' +
      '<a class="modal__close" href="#" data-docpv-close aria-label="Close"></a></div>' +
      '<div class="modal__body rep-pv__body">' +
      '<div class="paper-bar rep-pv__bar rep-top"><a class="btn" href="#" data-docpv-close>' + ico("chevron-left") + "Back</a></div>" +
      '<article class="paper rep-paper doc-paper"' + (w ? ' style="max-width:1180px"' : "") + ' data-code="' + esc(model.code) + '-doc">' +
      '<header class="paper__head"><div><div class="paper__brand">' + esc(brand) + "<small>" + esc(addr) + '</small></div></div>' +
      '<div class="paper__meta"><strong>' + esc(model.title) + "</strong><br>" + esc(model.code ? model.code + " · " : "") + model.meta.map(esc).join("<br>") + "</div></header>" +
      model.blocks.map(blockHtml).join("") +
      '<footer class="paper__foot"><span class="paper__small">Aviv PMS · ' + esc(model.title) + "</span></footer></article>" +
      '<div class="paper-bar rep-pv__bar rep-dl"><span class="doc-note" role="status" aria-live="polite" id="docpv-note"></span><span class="field__hint">Download as</span>' +
      (ok("pdf") ? '<a class="btn" href="#" data-doc="pdf">' + ico("file-text") + "PDF</a>" : "") +
      (ok("word") ? '<a class="btn" href="#" data-doc="word">' + ico("file-text") + "Word</a>" : "") +
      (ok("excel") ? '<a class="btn" href="#" data-doc="excel">' + ico("download") + "Excel</a>" : "") +
      (ok("print") ? '<a class="btn btn--primary" href="#" data-doc="print">' + ico("printer") + "Print</a>" : "") + "</div>" +
      "</div></div>";
    document.body.appendChild(box);
    box.classList.add("is-open");
    var body = box.querySelector(".modal__body");
    if (body) body.scrollTop = 0;
    var first = box.querySelector('[data-doc="pdf"]');
    if (first) first.focus({ preventScroll: true });
  }

  function note(msg) {
    var n = document.getElementById("docpv-note");
    if (n) { n.innerHTML = ico("check", 14) + esc(msg); return; }
    var t = document.getElementById("docpv-toast");
    if (!t) {
      t = document.createElement("div");
      t.id = "docpv-toast";
      t.className = "fd-toast";
      t.setAttribute("role", "status");
      t.setAttribute("aria-live", "polite");
      t.style.cssText = "display:flex;position:fixed;right:28px;bottom:28px;z-index:300";
      document.body.appendChild(t);
    }
    t.innerHTML = ico("download", 18) + '<div class="fd-toast__text">' + esc(msg) + "</div>";
    t.style.display = "flex";
    clearTimeout(note._t);
    note._t = setTimeout(function () { t.style.display = "none"; }, 3500);
  }

  /* ───────── printing ───────── */
  function doPrint(els, landscape) {
    ensureStyle();
    setPage(landscape);
    var box = null;
    els = (els || []).filter(Boolean);
    if (els.length && !els[0].closest(".docpv")) {
      box = document.createElement("div");
      box.id = "docpv-print";
      box.className = "app__content";
      els.forEach(function (el) { box.appendChild(el.cloneNode(true)); });
      document.body.appendChild(box);
    }
    document.body.classList.add("docpv-printing");
    var done = function () {
      document.body.classList.remove("docpv-printing");
      if (box && box.parentNode) box.parentNode.removeChild(box);
      window.removeEventListener("afterprint", done);
    };
    window.addEventListener("afterprint", done);
    setTimeout(function () { window.print(); }, 30);
    setTimeout(done, 60000);
  }

  /* ───────── zip (store only) for .docx and .xlsx ───────── */
  var CRC = null;
  function crc32(bytes) {
    if (!CRC) {
      CRC = new Uint32Array(256);
      for (var n = 0; n < 256; n++) { var c = n; for (var k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; CRC[n] = c >>> 0; }
    }
    var crc = 0xffffffff;
    for (var i = 0; i < bytes.length; i++) crc = CRC[(crc ^ bytes[i]) & 255] ^ (crc >>> 8);
    return (crc ^ 0xffffffff) >>> 0;
  }
  function utf8(s) { return new TextEncoder().encode(s); }
  function zip(files) {
    var parts = [], central = [], offset = 0;
    var u16 = function (v) { return [v & 255, (v >>> 8) & 255]; };
    var u32 = function (v) { return [v & 255, (v >>> 8) & 255, (v >>> 16) & 255, (v >>> 24) & 255]; };
    var now = new Date();
    var time = (now.getHours() << 11) | (now.getMinutes() << 5) | (now.getSeconds() >> 1);
    var date = ((now.getFullYear() - 1980) << 9) | ((now.getMonth() + 1) << 5) | now.getDate();
    files.forEach(function (f) {
      var name = utf8(f.name), data = typeof f.data === "string" ? utf8(f.data) : f.data;
      var crc = crc32(data);
      var local = [].concat(u32(0x04034b50), u16(20), u16(0x0800), u16(0), u16(time), u16(date), u32(crc), u32(data.length), u32(data.length), u16(name.length), u16(0));
      parts.push(new Uint8Array(local), name, data);
      central.push({ crc: crc, size: data.length, name: name, offset: offset });
      offset += local.length + name.length + data.length;
    });
    var cdStart = offset, cdSize = 0;
    central.forEach(function (c) {
      var h = [].concat(u32(0x02014b50), u16(20), u16(20), u16(0x0800), u16(0), u16(time), u16(date), u32(c.crc), u32(c.size), u32(c.size), u16(c.name.length), u16(0), u16(0), u16(0), u16(0), u32(0), u32(c.offset));
      parts.push(new Uint8Array(h), c.name);
      cdSize += h.length + c.name.length;
    });
    parts.push(new Uint8Array([].concat(u32(0x06054b50), u16(0), u16(0), u16(central.length), u16(central.length), u32(cdSize), u32(cdStart), u16(0))));
    return new Blob(parts);
  }
  function xml(s) {
    return String(s == null ? "" : s).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g, "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  /* ───────── Excel (.xlsx) ───────── */
  function colName(i) { var s = ""; i++; while (i > 0) { var m = (i - 1) % 26; s = String.fromCharCode(65 + m) + s; i = Math.floor((i - 1) / 26); } return s; }
  function toXlsx(m) {
    var rows = [], widths = [];
    function put(cells, bold) {
      rows.push(cells.map(function (v) { return { v: v, b: !!bold }; }));
      cells.forEach(function (v, i) { widths[i] = Math.max(widths[i] || 8, Math.min(48, String(v == null ? "" : v).length + 2)); });
    }
    put([m.title], true);
    put([(m.code ? m.code + " · " : "") + BRAND]);
    m.meta.forEach(function (x) { put([x]); });
    put([]);
    m.blocks.forEach(function (b) {
      if (b.t === "h") put([b.text], true);
      else if (b.t === "p") put([b.text]);
      else if (b.t === "kv") b.items.forEach(function (kv) { put([kv[0], kv[1]]); });
      else if (b.t === "table") {
        if (b.heading === "" && b.caption) put([b.caption], true);
        if (b.head.some(function (x) { return x; })) put(b.head, true);
        b.rows.forEach(function (r) { put(r); });
        b.foot.forEach(function (r) { put(r, true); });
      }
      put([]);
    });
    var NUM = /^-?(?:₹\s?|Rs\.?\s?)?(?:0|[1-9]\d{0,2}(?:,\d{2,3})*|[1-9]\d*)(?:\.\d+)?$/;
    var sheet = rows.map(function (r, ri) {
      if (!r.length) return '<row r="' + (ri + 1) + '"/>';
      return '<row r="' + (ri + 1) + '">' + r.map(function (c, ci) {
        var ref = colName(ci) + (ri + 1), v = c.v == null ? "" : String(c.v);
        if (!v) return "";
        var s = c.b ? ' s="1"' : "";
        if (NUM.test(v) && !c.b) {
          var n = v.replace(/[^0-9.\-]/g, "");
          return '<c r="' + ref + '"' + s + "><v>" + n + "</v></c>";
        }
        return '<c r="' + ref + '" t="inlineStr"' + s + '><is><t xml:space="preserve">' + xml(v) + "</t></is></c>";
      }).join("") + "</row>";
    }).join("");
    var cols = widths.map(function (w, i) { return '<col min="' + (i + 1) + '" max="' + (i + 1) + '" width="' + w + '" customWidth="1"/>'; }).join("");
    var H = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n';
    return zip([
      { name: "[Content_Types].xml", data: H + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/></Types>' },
      { name: "_rels/.rels", data: H + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>' },
      { name: "xl/workbook.xml", data: H + '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="Report" sheetId="1" r:id="rId1"/></sheets></workbook>' },
      { name: "xl/_rels/workbook.xml.rels", data: H + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>' },
      { name: "xl/styles.xml", data: H + '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font></fonts><fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills><borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="2"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/><xf numFmtId="0" fontId="1" fillId="0" borderId="0" xfId="0" applyFont="1"/></cellXfs></styleSheet>' },
      { name: "xl/worksheets/sheet1.xml", data: H + '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><cols>' + cols + "</cols><sheetData>" + sheet + "</sheetData></worksheet>" }
    ]);
  }

  /* ───────── Word (.docx) ───────── */
  function toDocx(m) {
    var land = wide(m);
    var pageW = land ? 16838 : 11906, pageH = land ? 11906 : 16838, margin = 720, usable = pageW - 2 * margin;
    function run(t, o) {
      o = o || {};
      return "<w:r><w:rPr>" + (o.b ? "<w:b/>" : "") + (o.color ? '<w:color w:val="' + o.color + '"/>' : "") + '<w:sz w:val="' + (o.sz || 20) + '"/></w:rPr><w:t xml:space="preserve">' + xml(t) + "</w:t></w:r>";
    }
    function para(t, o) {
      o = o || {};
      return "<w:p><w:pPr><w:spacing w:before=\"" + (o.before || 0) + '" w:after="' + (o.after == null ? 80 : o.after) + '"/></w:pPr>' + run(t, o) + "</w:p>";
    }
    var body = "";
    body += para(m.brand || BRAND, { b: 1, sz: 32, color: "1F3D33", after: 20 });
    body += para(m.address || ADDRESS, { sz: 16, color: "5D665F", after: 140 });
    body += para(m.title, { b: 1, sz: 28, after: 40 });
    body += para((m.code ? m.code + " · " : "") + m.meta.join(" · "), { sz: 17, color: "5D665F", after: 160 });
    m.blocks.forEach(function (b) {
      if (b.t === "h") body += para(b.text, { b: 1, sz: 22, before: 160, after: 60 });
      else if (b.t === "p") body += para(b.text, { sz: 19 });
      else if (b.t === "kv") b.items.forEach(function (kv) { body += para(kv[0] + ": " + kv[1], { sz: 19, after: 20 }); });
      else if (b.t === "table") {
        if (b.heading === "" && b.caption) body += para(b.caption, { b: 1, sz: 22, before: 160, after: 60 });
        var n = Math.max(1, b.head.length), cw = Math.floor(usable / n);
        var bd = '<w:tblBorders>' + ["top", "left", "bottom", "right", "insideH", "insideV"].map(function (s) { return '<w:' + s + ' w:val="single" w:sz="4" w:space="0" w:color="BDB8A8"/>'; }).join("") + "</w:tblBorders>";
        var t = "<w:tbl><w:tblPr><w:tblW w:w=\"" + usable + "\" w:type=\"dxa\"/>" + bd + '<w:tblLayout w:type="fixed"/><w:tblCellMar><w:left w:w="70" w:type="dxa"/><w:right w:w="70" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblGrid>';
        for (var i = 0; i < n; i++) t += '<w:gridCol w:w="' + cw + '"/>';
        t += "</w:tblGrid>";
        function trow(cells, head) {
          return "<w:tr>" + (head ? "<w:trPr><w:tblHeader/></w:trPr>" : "") + cells.map(function (c) {
            return '<w:tc><w:tcPr><w:tcW w:w="' + cw + '" w:type="dxa"/>' + (head ? '<w:shd w:val="clear" w:color="auto" w:fill="F3F1EA"/>' : "") + "</w:tcPr>" + para(c, { sz: land ? 15 : 17, b: head, after: 0 }) + "</w:tc>";
          }).join("") + "</w:tr>";
        }
        if (b.head.some(function (x) { return x; })) t += trow(b.head, true);
        b.rows.forEach(function (r) { t += trow(r, false); });
        b.foot.forEach(function (r) { t += trow(r, true); });
        t += "</w:tbl>";
        body += t + para("", { after: 80 });
      }
    });
    var H = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n';
    return zip([
      { name: "[Content_Types].xml", data: H + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>' },
      { name: "_rels/.rels", data: H + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>' },
      { name: "word/document.xml", data: H + '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>' + body + '<w:sectPr><w:pgSz w:w="' + pageW + '" w:h="' + pageH + '"' + (land ? ' w:orient="landscape"' : "") + '/><w:pgMar w:top="' + margin + '" w:right="' + margin + '" w:bottom="' + margin + '" w:left="' + margin + '" w:header="400" w:footer="400" w:gutter="0"/></w:sectPr></w:body></w:document>' }
    ]);
  }

  /* ───────── PDF (own writer: A4, Helvetica, wrapped table cells, repeated header row) ───────── */
  var WIN = { 0x20b9: "Rs.", 0x2013: "\x96", 0x2014: "\x97", 0x2018: "\x91", 0x2019: "\x92", 0x201c: "\x93", 0x201d: "\x94", 0x2022: "\x95", 0x2026: "\x85", 0x00b7: "\xb7", 0x00d7: "\xd7", 0x2192: "->", 0x2190: "<-", 0x2264: "<=", 0x2265: ">=", 0x2713: "ok", 0x2714: "ok", 0x2715: "x", 0x00a0: " ", 0x2212: "-", 0x25cf: "\x95" };
  function winAnsi(s) {
    var o = "";
    s = String(s == null ? "" : s);
    for (var i = 0; i < s.length; i++) {
      var cp = s.charCodeAt(i);
      if (WIN[cp] != null) o += WIN[cp];
      else if (cp >= 32 && cp < 127) o += s.charAt(i);
      else if (cp >= 160 && cp <= 255) o += s.charAt(i);
      else if (cp === 9 || cp === 10 || cp === 13) o += " ";
      else if (cp > 255) o += "?";
    }
    return o;
  }
  function pdfStr(s) { return "(" + s.replace(/\\/g, "\\\\").replace(/\(/g, "\\(").replace(/\)/g, "\\)") + ")"; }

  var MEASURE = null;
  function measurer() {
    if (!MEASURE) { var c = document.createElement("canvas"); MEASURE = c.getContext("2d"); }
    return MEASURE;
  }
  function textW(s, size, bold) {
    var ctx = measurer();
    ctx.font = (bold ? "bold " : "") + size + "px Helvetica, Arial, sans-serif";
    return ctx.measureText(s).width;
  }
  function wrap(s, maxW, size, bold) {
    s = winAnsi(s);
    var lines = [], words = s.split(" "), cur = "";
    words.forEach(function (w) {
      var test = cur ? cur + " " + w : w;
      if (textW(test, size, bold) <= maxW || !cur) {
        if (textW(test, size, bold) > maxW && !cur) {
          // a single long word: break it
          var piece = "";
          for (var i = 0; i < test.length; i++) {
            if (textW(piece + test[i], size, bold) > maxW && piece) { lines.push(piece); piece = test[i]; } else piece += test[i];
          }
          cur = piece;
        } else cur = test;
      } else { lines.push(cur); cur = w; }
    });
    if (cur || !lines.length) lines.push(cur);
    return lines;
  }

  function toPdf(m) {
    var land = wide(m);
    var PW = land ? 842 : 595, PH = land ? 595 : 842, MX = 34, MT = 36, MB = 40;
    var usable = PW - 2 * MX;
    var pages = [], ops = null, y = 0;
    function newPage() { ops = []; pages.push(ops); y = PH - MT; }
    function text(x, yy, s, size, bold, gray) {
      ops.push((gray != null ? gray + " g " : "0.1 g ") + "BT /" + (bold ? "F2" : "F1") + " " + size + " Tf " + x.toFixed(2) + " " + yy.toFixed(2) + " Td " + pdfStr(s) + " Tj ET");
    }
    function line(x1, y1, x2, y2, gray, w) { ops.push((w || 0.5) + " w " + (gray || 0.75) + " G " + x1.toFixed(2) + " " + y1.toFixed(2) + " m " + x2.toFixed(2) + " " + y2.toFixed(2) + " l S"); }
    function rect(x, yy, w, h, gray) { ops.push(gray + " g " + x.toFixed(2) + " " + yy.toFixed(2) + " " + w.toFixed(2) + " " + h.toFixed(2) + " re f"); }
    function need(h) { if (y - h < MB) { newPage(); return true; } return false; }

    newPage();
    text(MX, y - 14, winAnsi(m.brand || BRAND), 15, true, 0.12);
    var meta = winAnsi(m.title);
    var tw = textW(meta, 12, true);
    text(PW - MX - tw, y - 12, meta, 12, true, 0.1);
    text(MX, y - 26, winAnsi(m.address || ADDRESS).replace(/\?/g, "-"), 7.5, false, 0.4);
    var metaLine = winAnsi((m.code ? m.code + " · " : "") + m.meta.join(" · "));
    var mw = textW(metaLine, 7.5, false);
    if (mw > usable * 0.62) { metaLine = metaLine.slice(0, 120); mw = textW(metaLine, 7.5, false); }
    text(PW - MX - mw, y - 26, metaLine, 7.5, false, 0.4);
    line(MX, y - 33, PW - MX, y - 33, 0.7, 0.8);
    y -= 46;

    m.blocks.forEach(function (b) {
      if (b.t === "h") {
        need(30);
        text(MX, y - 11, winAnsi(b.text), 11, true, 0.1);
        y -= 20;
      } else if (b.t === "p") {
        var ls = wrap(b.text, usable, 9, false);
        ls.forEach(function (l) { need(14); text(MX, y - 10, l, 9, false, 0.15); y -= 13; });
        y -= 3;
      } else if (b.t === "kv") {
        b.items.forEach(function (kv) {
          need(14);
          text(MX, y - 10, winAnsi(kv[0]), 9, false, 0.4);
          text(MX + 150, y - 10, winAnsi(kv[1]), 9, true, 0.1);
          y -= 13;
        });
        y -= 4;
      } else if (b.t === "table") {
        if (b.heading === "" && b.caption) { need(30); text(MX, y - 11, winAnsi(b.caption), 11, true, 0.1); y -= 20; }
        var n = b.head.length, size = n > 9 ? 6.5 : n > 6 ? 7.2 : 8, padX = 3.5, padY = 3, lh = size + 2.6;
        var all = [b.head].concat(b.rows, b.foot);
        var nat = [], minw = [];
        for (var c = 0; c < n; c++) {
          var mx = 0, longest = 0;
          all.forEach(function (r, ri) {
            var s = winAnsi(r[c] || "");
            mx = Math.max(mx, textW(s, size, ri === 0));
            s.split(" ").forEach(function (w) { longest = Math.max(longest, textW(w, size, ri === 0)); });
          });
          nat.push(Math.min(mx, usable * 0.5) + 2 * padX);
          minw.push(Math.min(longest, 70) + 2 * padX);
        }
        var sum = nat.reduce(function (a, v) { return a + v; }, 0), widths;
        if (sum <= usable) {
          var extra = (usable - sum) / n;
          widths = nat.map(function (v) { return v + extra; });
        } else {
          // shrink the wide columns first, never below the longest word
          widths = nat.slice();
          for (var pass = 0; pass < 6; pass++) {
            var total = widths.reduce(function (a, v) { return a + v; }, 0);
            if (total <= usable + 0.5) break;
            var over = total - usable, room = 0;
            widths.forEach(function (w, i) { room += Math.max(0, w - minw[i]); });
            if (room <= 0) { var f = usable / total; widths = widths.map(function (w) { return w * f; }); break; }
            widths = widths.map(function (w, i) { return w - over * (Math.max(0, w - minw[i]) / room); });
          }
        }
        var xs = [MX];
        widths.forEach(function (w) { xs.push(xs[xs.length - 1] + w); });
        function rowH(cells, bold) {
          var mxl = 1;
          var wrapped = cells.map(function (s, i) { var l = wrap(s || "", widths[i] - 2 * padX, size, bold); mxl = Math.max(mxl, l.length); return l; });
          return { lines: wrapped, h: mxl * lh + 2 * padY };
        }
        function drawRow(cells, bold, fill) {
          var r = rowH(cells, bold);
          if (y - r.h < MB) { newPage(); if (b.head.some(function (x) { return x; })) drawHead(); }
          if (fill != null) rect(xs[0], y - r.h, xs[n] - xs[0], r.h, fill);
          r.lines.forEach(function (ls, i) { ls.forEach(function (l, k) { text(xs[i] + padX, y - padY - size - k * lh + 1, l, size, bold, 0.12); }); });
          line(xs[0], y - r.h, xs[n], y - r.h, 0.82, 0.4);
          y -= r.h;
        }
        function drawHead() { drawRow(b.head, true, 0.94); }
        need(40);
        var startY = y;
        if (b.head.some(function (x) { return x; })) drawHead();
        b.rows.forEach(function (r) { drawRow(r, false, null); });
        b.foot.forEach(function (r) { drawRow(r, true, 0.94); });
        y -= 10;
        void startY;
      }
    });

    // footers
    pages.forEach(function (p, i) {
      ops = p;
      var f = winAnsi("Aviv PMS · " + m.title);
      text(MX, 22, f, 7.5, false, 0.45);
      var pg = "Page " + (i + 1) + " of " + pages.length;
      text(PW - MX - textW(pg, 7.5, false), 22, pg, 7.5, false, 0.45);
    });

    // objects
    var objs = [];
    objs[1] = "<< /Type /Catalog /Pages 2 0 R >>";
    var kids = [];
    objs[3] = "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>";
    objs[4] = "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>";
    pages.forEach(function (p, i) {
      var pid = 5 + i * 2, cid = 6 + i * 2;
      kids.push(pid + " 0 R");
      var stream = p.join("\n");
      objs[pid] = "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 " + PW + " " + PH + "] /Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents " + cid + " 0 R >>";
      objs[cid] = "<< /Length " + stream.length + " >>\nstream\n" + stream + "\nendstream";
    });
    objs[2] = "<< /Type /Pages /Kids [" + kids.join(" ") + "] /Count " + pages.length + " >>";
    var out = "%PDF-1.4\n", offs = [];
    for (var i = 1; i < objs.length; i++) { offs[i] = out.length; out += i + " 0 obj\n" + objs[i] + "\nendobj\n"; }
    var xref = out.length;
    out += "xref\n0 " + objs.length + "\n0000000000 65535 f \n";
    for (var j = 1; j < objs.length; j++) out += ("0000000000" + offs[j]).slice(-10) + " 00000 n \n";
    out += "trailer\n<< /Size " + objs.length + " /Root 1 0 R >>\nstartxref\n" + xref + "\n%%EOF";
    var bytes = new Uint8Array(out.length);
    for (var k = 0; k < out.length; k++) bytes[k] = out.charCodeAt(k) & 255;
    return new Blob([bytes], { type: "application/pdf" });
  }

  /* ───────── saving ───────── */
  function save(blob, name) {
    var a = document.createElement("a");
    var url = URL.createObjectURL(blob);
    a.href = url; a.download = name; a.style.display = "none";
    document.body.appendChild(a);
    a.click();
    setTimeout(function () { URL.revokeObjectURL(url); if (a.parentNode) a.parentNode.removeChild(a); }, 4000);
  }
  function fileName(m, ext) { return slug(m.title) + "-" + m.fileDate.replace(/-/g, "") + "." + ext; }

  function deliver(kind, m) {
    var name;
    if (kind === "pdf") { name = fileName(m, "pdf"); save(toPdf(m), name); note("PDF saved: " + name); }
    else if (kind === "word") {
      name = fileName(m, "docx");
      save(new Blob([toDocx(m)], { type: "application/vnd.openxmlformats-officedocument.wordprocessingml.document" }), name);
      note("Word file saved: " + name);
    } else if (kind === "excel") {
      name = fileName(m, "xlsx");
      save(new Blob([toXlsx(m)], { type: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" }), name);
      note("Excel file saved: " + name);
    }
  }

  /* ───────── what a button works on ───────── */
  function all(list) { return Array.prototype.slice.call(list); }
  /* the papers (documents) a button works on: its own scope, the pop-up it sits in, or what is on the screen */
  function papersFor(btn) {
    var sel = btn.getAttribute("data-doc-scope");
    if (sel) {
      var s = document.querySelector(sel);
      if (s) return s.classList.contains("paper") ? [s] : all(s.querySelectorAll(".paper"));
    }
    var host = btn.closest(".rep-pv, .modal");
    if (host) return all(host.querySelectorAll(".paper"));
    var par = btn.closest(".paper");
    if (par) return [par];
    var main = document.getElementById("main") || document.body;
    var papers = all(main.querySelectorAll(".paper")).filter(function (p) { return !p.closest(".modal"); });
    if (!papers.length) return [];
    var hashed = location.hash.length > 1 ? document.getElementById(decodeURIComponent(location.hash.slice(1))) : null;
    if (hashed) {
      var pick = hashed.classList && hashed.classList.contains("paper") ? [hashed] : all(hashed.querySelectorAll(".paper"));
      if (pick.length) return pick;
    }
    var vis = papers.filter(function (p) { return p.getClientRects().length; });
    return vis.length ? vis : papers;
  }
  /* one model for one or many papers (many: one section per record) */
  function papersModel(list, title) {
    if (list.length === 1) return paperModel(list[0], title);
    var h1 = document.querySelector(".page-header__title");
    var m = baseModel(title || (h1 ? clean(h1, false) : squash(document.title.split("·")[0])), (document.body.getAttribute("data-screen") || "").trim(), "");
    list.forEach(function (p, i) {
      var pm = paperModel(p, "");
      var tag = pm.meta[0] && /^No\. /.test(pm.meta[0]) ? pm.meta[0] : pm.title;
      m.blocks.push({ t: "h", text: (i + 1) + ". " + tag });
      pm.blocks.forEach(function (b) { m.blocks.push(b); });
    });
    return m;
  }
  function modelFor(btn) {
    var title = btn.getAttribute("data-doc-title") || "";
    if (btn.closest(".docpv") && state.model) return state.model;
    var ps = papersFor(btn);
    return ps.length ? papersModel(ps, title) : pageModel(null, title);
  }

  /* per-trigger options: formats, landscape, columns left out (2026-12-03) */
  function tailor(model, btn) {
    if (!btn || !model) return model;
    var skip = (btn.getAttribute("data-doc-skip") || "").split("|").map(function (x) { return x.trim().toLowerCase(); }).filter(Boolean);
    if (skip.length) { // the first column names the rows and always stays
      model.blocks.forEach(function (b) {
        if (b.t !== "table") return;
        var keep = b.head.map(function (h, i) { return i === 0 || skip.indexOf(String(h).trim().toLowerCase()) < 0 ? i : -1; }).filter(function (i) { return i >= 0; });
        var pk = function (r) { return keep.map(function (i) { return r[i]; }); };
        b.head = pk(b.head); b.rows = b.rows.map(pk); b.foot = b.foot.map(pk);
      });
    }
    if (btn.hasAttribute("data-doc-landscape")) model.land = true;
    var f = (btn.getAttribute("data-doc-formats") || "").trim();
    if (f) model.formats = f.split(/\s+/);
    return model;
  }

  document.addEventListener("click", function (e) {
    var close = e.target.closest && e.target.closest("[data-docpv-close]");
    if (close) { e.preventDefault(); closePreview(); return; }
    var btn = e.target.closest && e.target.closest("[data-doc]");
    if (!btn) return;
    e.preventDefault();
    var act = btn.getAttribute("data-doc");
    try {
      if (act === "export") {
        var sel = btn.getAttribute("data-doc-scope"), sc = sel ? document.querySelector(sel) : null;
        var ps = sc && !sc.classList.contains("paper") && !sc.querySelector(".paper") ? [] : papersFor(btn);
        // a screen that is itself a document (voucher, notice, report page) exports its documents, any other screen exports its tables
        var model = ps.length ? papersModel(ps, btn.getAttribute("data-doc-title") || "") : pageModel(sc, btn.getAttribute("data-doc-title") || "");
        openPreview(tailor(model, btn), btn);
      } else if (act === "print") {
        if (btn.closest(".docpv")) {
          doPrint([btn.closest(".docpv").querySelector(".paper")], wide(state.model));
        } else {
          var s2 = papersFor(btn);
          if (s2.length) { doPrint(s2, false); }
          else { var mm = tailor(pageModel(null, btn.getAttribute("data-doc-title") || ""), btn); openPreview(mm, btn); setTimeout(function () { var p = document.querySelector(".docpv .paper"); if (p) doPrint([p], wide(mm)); }, 120); }
        }
      } else if (act === "pdf" || act === "word" || act === "excel") {
        deliver(act, modelFor(btn));
      }
    } catch (err) {
      if (window.console) console.error("doc-export", err);
      note("The file could not be created: " + err.message);
    }
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && document.getElementById("docpv")) closePreview();
  });

  window.AvDoc = { pageModel: pageModel, paperModel: paperModel, toPdf: toPdf, toDocx: toDocx, toXlsx: toXlsx, open: openPreview, close: closePreview };
})();
