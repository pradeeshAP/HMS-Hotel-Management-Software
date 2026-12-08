/* Aviv searchable dropdowns (user request 2026-11-14 B: "search option for all the needed drop-down fields").
   Loaded by js/theme/theme-studio.js on every page – no page markup changes.
   Any <select> with 6 or more choices opens a small panel with a search box instead of the plain list:
   type to narrow the list, arrow keys + Enter to pick, Esc to close. The real <select> keeps its value,
   so forms, validation and the CSS :has() rules that react to the chosen option keep working.
   Plain JavaScript, no library. */
(function () {
  "use strict";
  if (window.__avivSelectSearch) return;
  window.__avivSelectSearch = true;

  var MIN = 6;
  var css = [
    ".zss{position:fixed;z-index:2147483000;min-width:220px;max-width:min(440px,94vw);background:var(--pearl,#fff);color:var(--ink,#0E1A2B);",
    "border:1px solid var(--mist,#E7E3DA);border-radius:12px;box-shadow:0 18px 40px -12px rgb(14 26 43 / .28),0 2px 6px rgb(14 26 43 / .08);",
    "padding:6px;display:flex;flex-direction:column;gap:4px;font:inherit;font-size:13px}",
    ".zss__q{display:flex;align-items:center;gap:6px;border:1px solid var(--mist,#E7E3DA);border-radius:9px;padding:0 8px;height:34px;background:var(--ivory,#F7F4EE)}",
    ".zss__q:focus-within{border-color:var(--em-600,#1F3D33);box-shadow:0 0 0 3px rgb(var(--gold-rgb,200 169 106) / .35)}",
    ".zss__q svg{flex:none;opacity:.55}",
    ".zss__q input{flex:1;min-width:0;border:0;outline:0;background:transparent;font:inherit;color:inherit;height:100%}",
    ".zss__l{list-style:none;margin:0;padding:0;overflow:auto;max-height:280px;overscroll-behavior:contain}",
    ".zss__g{padding:8px 10px 3px;font-size:11px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--stone,#6B7280)}",
    ".zss__o{padding:7px 10px;border-radius:8px;cursor:pointer;line-height:1.3}",
    ".zss__o[aria-selected=true]{font-weight:600;color:var(--em-600,#1F3D33)}",
    ".zss__o.is-act{background:color-mix(in srgb,var(--em-600,#1F3D33) 9%,transparent)}",
    ".zss__o[aria-disabled=true]{opacity:.45;cursor:default}",
    ".zss__o mark{background:rgb(var(--gold-rgb,200 169 106) / .35);color:inherit;border-radius:3px}",
    ".zss__none{padding:10px;color:var(--stone,#6B7280)}",
    "select.zss-on{cursor:pointer}"
  ].join("");
  var st = document.createElement("style");
  st.textContent = css;
  document.head.appendChild(st);

  var pop = null, cur = null, items = [], act = -1, input = null, list = null;

  function eligible(s) {
    if (!s || s.tagName !== "SELECT" || s.multiple || s.disabled || (s.size && s.size > 1)) return false;
    if (s.closest(".dpk, .zt, .zt-studio, [data-no-search]")) return false;
    var n = 0;
    for (var i = 0; i < s.options.length; i++) if (!s.options[i].disabled) n++;
    return n >= MIN;
  }
  function esc(t) {
    return String(t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; });
  }
  function close(refocus) {
    if (!pop) return;
    pop.remove();
    pop = null;
    if (refocus && cur) cur.focus();
    cur = null;
  }
  function render(q) {
    q = (q || "").trim().toLowerCase();
    list.innerHTML = "";
    items = [];
    var lastGroup = null;
    for (var i = 0; i < cur.options.length; i++) {
      var o = cur.options[i];
      if (o.hidden) continue;
      var t = o.text;
      if (o.disabled && !o.value && i === 0) continue; // "Choose…" placeholder
      if (q && t.toLowerCase().indexOf(q) < 0) continue;
      var g = o.parentNode && o.parentNode.tagName === "OPTGROUP" ? o.parentNode.label : null;
      if (g && g !== lastGroup) {
        var gl = document.createElement("li");
        gl.className = "zss__g";
        gl.textContent = g;
        gl.setAttribute("role", "presentation");
        list.appendChild(gl);
      }
      lastGroup = g;
      var li = document.createElement("li");
      li.className = "zss__o";
      li.setAttribute("role", "option");
      li.setAttribute("aria-selected", o.selected ? "true" : "false");
      if (o.disabled) li.setAttribute("aria-disabled", "true");
      if (q) {
        var k = t.toLowerCase().indexOf(q);
        li.innerHTML = esc(t.slice(0, k)) + "<mark>" + esc(t.slice(k, k + q.length)) + "</mark>" + esc(t.slice(k + q.length));
      } else li.textContent = t;
      li.__opt = o;
      list.appendChild(li);
      items.push(li);
    }
    if (!items.length) {
      var none = document.createElement("li");
      none.className = "zss__none";
      none.textContent = "No match";
      list.appendChild(none);
    }
    act = -1;
    for (var j = 0; j < items.length; j++) if (items[j].getAttribute("aria-selected") === "true") { act = j; break; }
    if (act < 0 && items.length) act = 0;
    mark();
  }
  function mark() {
    for (var i = 0; i < items.length; i++) items[i].classList.toggle("is-act", i === act);
    if (items[act]) items[act].scrollIntoView({ block: "nearest" });
  }
  function pick(li) {
    if (!li || li.getAttribute("aria-disabled") === "true") return;
    var s = cur;
    s.value = li.__opt.value;
    li.__opt.selected = true;
    s.dispatchEvent(new Event("input", { bubbles: true }));
    s.dispatchEvent(new Event("change", { bubbles: true }));
    close(true);
  }
  function place() {
    if (!pop || !cur) return;
    var r = cur.getBoundingClientRect();
    pop.style.minWidth = Math.max(220, Math.min(r.width, 420)) + "px";
    var h = pop.offsetHeight, below = innerHeight - r.bottom;
    pop.style.left = Math.max(8, Math.min(r.left, innerWidth - pop.offsetWidth - 8)) + "px";
    pop.style.top = (below < h + 12 && r.top > below ? Math.max(8, r.top - h - 4) : r.bottom + 4) + "px";
  }
  function open(s) {
    close(false);
    cur = s;
    pop = document.createElement("div");
    pop.className = "zss";
    pop.setAttribute("role", "dialog");
    pop.setAttribute("aria-label", "Search " + ((s.labels && s.labels[0] && s.labels[0].textContent.trim()) || "choices"));
    pop.innerHTML = '<label class="zss__q"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input type="search" placeholder="Search…" aria-label="Search the list" autocomplete="off"></label><ul class="zss__l" role="listbox"></ul>';
    input = pop.querySelector("input");
    list = pop.querySelector("ul");
    (s.closest("dialog[open], .modal:target") || document.body).appendChild(pop);
    render("");
    place();
    input.focus();
    input.addEventListener("input", function () { render(input.value); place(); });
    input.addEventListener("keydown", function (e) {
      if (e.key === "ArrowDown") { e.preventDefault(); if (items.length) { act = (act + 1) % items.length; mark(); } }
      else if (e.key === "ArrowUp") { e.preventDefault(); if (items.length) { act = (act - 1 + items.length) % items.length; mark(); } }
      else if (e.key === "Enter") { e.preventDefault(); pick(items[act]); }
      else if (e.key === "Escape") { e.preventDefault(); close(true); }
      else if (e.key === "Tab") close(false);
    });
    list.addEventListener("mousedown", function (e) { e.preventDefault(); });
    list.addEventListener("click", function (e) {
      var li = e.target.closest(".zss__o");
      if (li) pick(li);
    });
  }

  document.addEventListener("mousedown", function (e) {
    var s = e.target.closest && e.target.closest("select");
    if (s && eligible(s)) {
      e.preventDefault();
      s.classList.add("zss-on");
      if (cur === s) close(false); else { s.focus({ preventScroll: true }); open(s); }
      return;
    }
    if (pop && !pop.contains(e.target)) close(false);
  }, true);
  document.addEventListener("click", function (e) {
    var s = e.target.closest && e.target.closest("select");
    if (s && eligible(s)) e.preventDefault();
  }, true);
  document.addEventListener("keydown", function (e) {
    var s = e.target;
    if (pop || !eligible(s)) return;
    if (e.key === "Enter" || e.key === " " || (e.altKey && e.key === "ArrowDown")) { e.preventDefault(); open(s); }
  }, true);
  window.addEventListener("resize", function () { close(false); });
  document.addEventListener("scroll", function (e) { if (pop && !pop.contains(e.target)) place(); }, true);
  window.addEventListener("hashchange", function () { close(false); });
})();
