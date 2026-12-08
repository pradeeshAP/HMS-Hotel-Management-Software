// @ts-check
/**
 * CM-01 – Demo entry. No email, password or code: the visitor picks a sample role and opens the demo.
 * The session is created by the auth service (mock) and the visitor lands on the home launcher (CM-06),
 * or on the page they asked for (?next=).
 */
import { $ } from "/js/core/dom.js";
import { applyPrefs } from "/js/core/prefs.js";
import { screenUrl } from "/js/core/screens.js";
import { auth } from "/js/services/index.js";

applyPrefs();

const form = /** @type {HTMLFormElement} */ ($("#demo-form"));
const roleEl = /** @type {HTMLSelectElement} */ ($("#demo-role"));
const btn = /** @type {HTMLButtonElement} */ ($("#open-demo"));
const errorBox = $("#demo-error");

/** Only same-site paths are allowed as the "next" page (no open redirects). @param {string | null} next */
function safeNext(next) {
  return next && next.startsWith("/") && !next.startsWith("//") && !next.startsWith("/common/cm-01-login/") ? next : null;
}
const next = safeNext(new URLSearchParams(location.search).get("next"));

form.addEventListener("submit", (ev) => {
  ev.preventDefault();
  errorBox.hidden = true;
  btn.disabled = true;
  btn.setAttribute("aria-busy", "true");
  try {
    auth.startSession(roleEl.value);
    location.replace(next ?? screenUrl("CM-06"));
  } catch (err) {
    errorBox.textContent = /** @type {any} */ (err).message ?? "The demo could not be opened. Please try again.";
    errorBox.hidden = false;
    btn.disabled = false;
    btn.removeAttribute("aria-busy");
  }
});

document.body.dataset.ready = "1";
