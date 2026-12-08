// @ts-check
/** SYS-DEV – developer panel: business date, reset, simulated processes, event log. */
import { $, h } from "/js/core/dom.js";
import { initBasicChrome } from "/js/core/shell.js";
import { on, emit, recentEvents } from "/js/core/events.js";
import { listProcesses, runProcess } from "/js/core/processes.js";
import { formatDate, realToday } from "/js/core/format.js";
import { system, auth, backup, approvals } from "/js/services/index.js";
import { currentUser } from "/js/core/auth.js";
import { goToLogin } from "/js/core/shell.js";

initBasicChrome();

// Admin only: signed-out visitors go to the sign-in page, other roles see a message
const me = currentUser();
if (!me) { goToLogin(); await new Promise(() => {}); }
if (!["role-admin", "role-gm"].includes(/** @type {any} */ (me).realRoleId ?? /** @type {any} */ (me).roleId ?? "")) {
  $("main").textContent = "";
  $("main").append(h("div", { class: "card" }, h("h1", {}, "Admin only"), h("p", { class: "dev__meta" }, `The developer panel is for the Admin and the General Manager. You are signed in as ${/** @type {any} */ (me).name} (${/** @type {any} */ (me).role}).`), h("a", { class: "btn", href: "/" }, "Go to my home page")));
  await new Promise(() => {});
}

const bdInput = /** @type {HTMLInputElement} */ ($("#bd-input"));
const bdError = $("#bd-error");

async function showBusinessDate() {
  const bd = await system.getBusinessDate();
  bdInput.value = bd;
  $("#bd-current").textContent = `Current business date: ${formatDate(bd, "long")}`;
}

async function showSize() {
  const { counts, bytes } = await system.getDataSummary();
  const total = Object.values(counts).reduce((a, b) => a + b, 0);
  $("#data-size").textContent = `${total.toLocaleString("en-IN")} records · ${(bytes / 1024).toFixed(0)} KB saved in this browser (limit ≈ 5 MB).`;
  const body = $("#data-counts tbody");
  body.textContent = "";
  for (const [name, n] of Object.entries(counts).sort()) body.append(h("tr", {}, h("td", {}, name), h("td", {}, String(n))));
}

$("#bd-form").addEventListener("submit", async (ev) => {
  ev.preventDefault();
  bdError.textContent = "";
  try {
    await system.setBusinessDate(bdInput.value);
    await showBusinessDate();
  } catch (err) {
    bdError.textContent = /** @type {Error} */ (err).message;
  }
});

$("#bd-today").addEventListener("click", async () => {
  bdInput.value = realToday();
  $("#bd-form").dispatchEvent(new Event("submit", { cancelable: true }));
});

$("#reset").addEventListener("click", async () => {
  await system.resetData();
  $("#data-msg").textContent = "Demo data restored to the original seed.";
  $("#data-issues").textContent = "";
  await Promise.all([showBusinessDate(), showSize()]);
});

$("#rebuild").addEventListener("click", async () => {
  // new demo bookings (arrivals, in-house guests, rates) around the date shown in the field above
  await system.resetData({ aroundDate: bdInput.value });
  $("#data-msg").textContent = `Demo data rebuilt around ${formatDate(bdInput.value, "long")}.`;
  $("#data-issues").textContent = "";
  await Promise.all([showBusinessDate(), showSize()]);
});

$("#check").addEventListener("click", async () => {
  $("#data-msg").textContent = "Checking every record…";
  const r = await system.checkDataIntegrity();
  const list = $("#data-issues");
  list.textContent = "";
  $("#data-msg").textContent = r.ok ? `All ${r.records.toLocaleString("en-IN")} records are consistent.` : `${r.issues.length} problem${r.issues.length === 1 ? "" : "s"} found in ${r.records.toLocaleString("en-IN")} records.`;
  if (r.ok) list.append(h("li", { class: "is-ok" }, "Schemas, references, totals, rooms and inventory all agree."));
  for (const i of r.issues) list.append(h("li", {}, `${i.collection} ${i.id}: ${i.message}`));
});

// Role and session
async function showRole() {
  const s = currentUser();
  const roles = await auth.listRoles();
  const sel = /** @type {HTMLSelectElement} */ ($("#role-select"));
  sel.textContent = "";
  for (const r of roles) sel.append(h("option", { value: r.id }, r.name));
  sel.value = s?.roleId ?? "";
  const real = roles.find((r) => r.id === (s?.realRoleId ?? s?.roleId));
  $("#role-now").textContent = s ? `Signed in as ${s.name} (${real?.name ?? s.role})${s.roleId !== s.realRoleId && s.realRoleId ? ` – currently acting as ${s.role}` : ""}.` : "Nobody is signed in.";
}
$("#role-apply").addEventListener("click", async () => {
  const sel = /** @type {HTMLSelectElement} */ ($("#role-select"));
  try {
    await auth.switchRole(sel.value);
    $("#role-msg").textContent = "Done. Open any screen to see what this role can and cannot do.";
    await showRole();
  } catch (err) {
    $("#role-msg").textContent = /** @type {Error} */ (err).message;
  }
});
$("#idle-short").addEventListener("click", () => {
  sessionStorage.setItem("avivpms.idleTest", JSON.stringify({ timeoutMs: 20000, warnBeforeMs: 10000 }));
  $("#role-msg").textContent = "Short timeout set for this tab: open a screen (for example the Setup Home) and wait 10 seconds.";
});
$("#idle-normal").addEventListener("click", () => {
  sessionStorage.removeItem("avivpms.idleTest");
  $("#role-msg").textContent = "Normal timeout restored.";
});
await showRole();

// Backup and approvals
async function showBackup() {
  const b = await backup.getBackupInfo();
  $("#bk-info").textContent = b ? `Last backup: ${new Date(b.at).toLocaleString("en-IN")} · ${b.records.toLocaleString("en-IN")} records · ${Math.round(b.bytes / 1024)} KB (business date ${b.businessDate}).` : "No backup yet – one runs automatically once per business date.";
}
$("#bk-run").addEventListener("click", async () => {
  try { await backup.runBackup(); $("#bk-msg").textContent = "Backup saved."; } catch (err) { $("#bk-msg").textContent = /** @type {Error} */ (err).message; }
  await showBackup();
});
$("#bk-restore").addEventListener("click", async () => {
  try { const r = await backup.restoreBackup(); $("#bk-msg").textContent = `Restored the backup made ${new Date(r.restoredFrom).toLocaleString("en-IN")}.`; } catch (err) { $("#bk-msg").textContent = /** @type {Error} */ (err).message; }
  await Promise.all([showBackup(), showSize(), showBusinessDate()]);
});
$("#ap-escalate").addEventListener("click", async () => {
  // pretend three hours have passed so every waiting request is overdue
  const moved = await approvals.escalateOverdue(new Date(Date.now() + 3 * 3600000).toISOString());
  $("#bk-msg").textContent = moved.length ? `${moved.length} request${moved.length === 1 ? "" : "s"} moved to the next approver.` : "Nothing to escalate.";
});
await showBackup();

// Processes
function renderProcesses() {
  const list = $("#proc-list");
  const procs = listProcesses();
  list.textContent = "";
  if (!procs.length) {
    list.append(h("li", {}, h("span", { class: "dev__meta" }, "No processes registered yet – they appear here as each stage is built.")));
    return;
  }
  for (const p of procs) {
    list.append(
      h("li", { dataset: { process: p.code } },
        h("span", {}, h("span", { class: "dev__code" }, p.code), p.name, h("br"), h("span", { class: "dev__meta" }, p.runsWhen)),
        h("button", { class: "btn", type: "button", onclick: () => void runProcess(p.code) }, "Run now"))
    );
  }
}
renderProcesses();

// Event log
const log = $("#ev-log");
const line = (/** @type {import("/js/core/events.js").BusEvent} */ e) =>
  h("li", {}, h("time", {}, e.at.slice(11, 19)), `${e.name} ${JSON.stringify(e.payload)}`);
for (const e of recentEvents()) log.append(line(e));
on("*", (_p, e) => log.prepend(line(e)));
$("#ev-test").addEventListener("click", () => emit("dev.test", { note: "hello from dev-tools/dev-panel" }));

await Promise.all([showBusinessDate(), showSize()]);
document.body.dataset.ready = "1";
