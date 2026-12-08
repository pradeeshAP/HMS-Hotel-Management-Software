/* Aviv room-status code format (user request 2026-12-01).
   The hotel chooses in Housekeeping Setup > Status Rules (HKS-02) how room-status codes are written
   on the Housekeeping screens:
     short  (the old format)            VC  VI  VD  OC  OD  OI  PU  OOO  OOS
     long   (default)                   VAC-CLN  VAC-INS  VAC-DIR  OCC-CLN  OCC-DIR  OCC-INS  PICKUP  OUT-ORD  OUT-SRV
   Loaded by js/theme/theme-studio.js on every page, but it only acts on the screens listed in SCREENS below
   (Housekeeping, Housekeeping Setup, Front Desk Room Board FD-06, Front Desk Reports FD-22).
   The choice is kept in localStorage ("avivpms.statusFormat") until the backend stores it with the setup.
   Only text that is made of codes alone ("VD", "OC → OD", "1 OD") is changed, so names, notes and numbers
   such as OOS-2026-059 stay as they are. Add data-sf-keep to an element to leave it untouched, data-sf-all to convert every code inside it. */
(function () {
  "use strict";
  if (window.__avivStatusFormat) return;
  window.__avivStatusFormat = true;

  // screens that show a room's housekeeping status as a code; other places use the same letters for something else
  // (initials in avatars, state codes), so the screens are listed here instead of changing every page
  var path = location.pathname;
  var SCREENS = ["/housekeeping/", "/housekeeping-setup/", "/front-desk/fd-06-room-board/", "/front-desk/fd-22-front-desk-reports/"];
  if (!SCREENS.some(function (p) { return path.indexOf(p) === 0; }) || /registration-timeline/.test(path)) return;

  var KEY = "avivpms.statusFormat";
  var LONG = {
    VC: "VAC-CLN", VI: "VAC-INS", VD: "VAC-DIR",
    OC: "OCC-CLN", OD: "OCC-DIR", OI: "OCC-INS",
    PU: "PICKUP", OOO: "OUT-ORD", OOS: "OUT-SRV"
  };
  var CODE = /(^|[^\w-])(VC|VI|VD|OC|OD|OI|PU|OOO|OOS)(?![\w-])/g;
  var ONLY_CODES = /^[\s\d→>·,\/+()&-]*$/;       // digits, arrows, separators only, once codes are removed

  var originals = new Map();   // text node -> original text
  var attrs = [];              // [element, attribute, original]

  function format() {
    try { return localStorage.getItem(KEY) === "short" ? "short" : "long"; } catch (e) { return "long"; }
  }
  function isCodeText(s) {
    if (!s || s.length > 60) return false;
    var rest = s.replace(CODE, "$1");
    return rest !== s && ONLY_CODES.test(rest);
  }
  function toLong(s) { return s.replace(CODE, function (m, pre, code) { return pre + LONG[code]; }); }
  function kept(el) { return el && el.closest && el.closest("[data-sf-keep],script,style,textarea"); }

  function collect(root) {
    var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    var n;
    while ((n = w.nextNode())) {
      if (originals.has(n) || kept(n.parentElement)) continue;
      // data-sf-all: every code in this element is converted, also inside a longer text ("VI 16 · VC 4 · 92 rooms")
      if (isCodeText(n.nodeValue) || (n.parentElement.closest("[data-sf-all]") && n.nodeValue.replace(CODE, "$1") !== n.nodeValue)) originals.set(n, n.nodeValue);
    }
    root.querySelectorAll("[data-label],[title],[aria-label]").forEach(function (el) {
      if (kept(el)) return;
      ["data-label", "title", "aria-label"].forEach(function (a) {
        var v = el.getAttribute(a);
        if (v && v.length < 12 && isCodeText(v) && !attrs.some(function (x) { return x[0] === el && x[1] === a; })) attrs.push([el, a, v]);
      });
    });
  }

  function apply() {
    var long = format() === "long";
    originals.forEach(function (orig, n) { n.nodeValue = long ? toLong(orig) : orig; });
    attrs.forEach(function (x) { x[0].setAttribute(x[1], long ? toLong(x[2]) : x[2]); });
    document.documentElement.setAttribute("data-status-format", long ? "long" : "short");
    document.querySelectorAll('input[name="status_format"]').forEach(function (r) { r.checked = r.value === (long ? "long" : "short"); });
  }

  function start() {
    collect(document.body);
    apply();
    document.addEventListener("change", function (e) {
      var t = e.target;
      if (t && t.name === "status_format" && t.checked) {
        try { localStorage.setItem(KEY, t.value); } catch (x) { /* private mode */ }
        apply();
      }
    });
    window.addEventListener("storage", function (e) { if (e.key === KEY) apply(); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
