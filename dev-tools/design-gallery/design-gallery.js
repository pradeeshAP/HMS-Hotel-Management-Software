// @ts-check
/** SYS-DESIGN – the component gallery: every Aviv Luxe component, usable in light/dark and both densities. */
import { bootPage, openNotifications, openHelp, openShortcuts, setBadge } from "/js/core/shell.js";
import { h } from "/js/core/dom.js";
import { rupees, addDays, formatMoney } from "/js/core/format.js";
import { businessDate } from "/js/core/context.js";
import { openPalette } from "/js/core/palette.js";
import { button } from "/js/components/button.js";
import { icon } from "/js/components/icons.js";
import { field, textInput, textarea, select, checkbox, radioGroup, switchControl, currencyInput, phoneInput, numberStepper } from "/js/components/fields.js";
import { combobox, multiSelect } from "/js/components/combobox.js";
import { datePicker, dateRangePicker, timePicker, calendar } from "/js/components/datepicker.js";
import { card, statusPill, STATUS, avatar, statTile, keyValue, timeline, breadcrumb, pageHeader, formSection, moneyText, dateText, emptyState, errorState, skeleton } from "/js/components/display.js";
import { tabs, stepper, accordion } from "/js/components/nav.js";
import { openDialog, openDrawer } from "/js/components/dialog.js";
import { openPopover, tooltip } from "/js/components/overlay.js";
import { toast } from "/js/components/toast.js";
import { dataTable } from "/js/components/table.js";
import { calendarGrid, priceLevel } from "/js/components/calendar-grid.js";
import { barChart, lineChart, donutChart, sparkline } from "/js/components/charts.js";

const { main } = await bootPage();

const sections = /** @type {Array<[string, string, Node]>} */ ([]);
/** @param {string} id @param {string} title @param {...any} children */
const section = (id, title, ...children) => sections.push([id, title, h("section", { id }, h("h2", {}, title), ...children)]);
const demo = (/** @type {any[]} */ ...c) => h("div", { class: "gallery__demo" }, ...c);

/* Buttons */
const loadingBtn = button({ label: "Save changes", variant: "primary", onclick: () => new Promise((r) => setTimeout(r, 1500)) });
section("buttons", "Buttons", card({}, demo(
  button({ label: "Primary", variant: "primary" }), button({ label: "Secondary" }), button({ label: "Ghost", variant: "ghost" }),
  button({ label: "Gold accent", variant: "gold" }), button({ label: "Destructive", variant: "danger", icon: "trash" }),
  button({ label: "With icon", icon: "plus", variant: "primary" }), button({ icon: "search", ariaLabel: "Search", tip: "Icon-only button", keys: "/" }),
  button({ label: "Disabled", disabled: true }), button({ label: "Loading", variant: "primary", loading: true }), loadingBtn),
  h("p", { class: "gallery__note" }, "“Save changes” shows a spinner while its async handler runs. Hover or focus icon buttons for a tooltip with the shortcut.")));

/* Form controls */
const nameF = field({ label: "Guest name", control: textInput({ placeholder: "e.g. Priya Nathan" }), required: true, hint: "As on the ID proof" });
const emailF = field({ label: "Email", control: textInput({ type: "email", icon: "mail", placeholder: "name@example.com" }), optional: true });
const noteF = field({ label: "Special request", control: textarea({ placeholder: "Late check-in, extra pillows…" }), optional: true });
const roomTypes = [{ value: "GDLX", label: "Garden Deluxe Room", hint: "garden view" }, { value: "PDLX", label: "Pool Deluxe Room", hint: "pool view" }, { value: "DLXS", label: "Deluxe Suite" }, { value: "PRMS", label: "Premium Suite" }];
const money = currencyInput({ value: rupees(7999) });
const moneyOut = h("div", { class: "gallery__out" }, "Value: 7999 rupees = 799900 paise");
money.onChange((v) => { moneyOut.textContent = v === null ? "Value: invalid or empty" : `Value: ${formatMoney(v)} = ${v} paise`; });
const phone = phoneInput({ value: "+91 98765 43210" });
nameF.setError("");
const errF = field({ label: "Email (with an error)", control: textInput({ value: "priya@", type: "text" }), required: true });
errF.setError("Enter a full email address, for example priya@example.com");
section("fields", "Form controls", card({}, h("div", { class: "gallery__grid" },
  nameF.el, emailF.el, noteF.el, errF.el,
  field({ label: "Meal plan", control: select({ options: [{ value: "EP", label: "EP – room only" }, { value: "CP", label: "CP – with breakfast" }, { value: "MAP", label: "MAP – breakfast + dinner" }, { value: "AP", label: "AP – all meals" }], value: "CP" }) }).el,
  field({ label: "Room type (searchable)", control: combobox({ options: roomTypes, placeholder: "Search room types" }) }).el,
  field({ label: "Facilities (multi-select)", control: multiSelect({ options: [{ value: "pool", label: "Pool view" }, { value: "garden", label: "Garden view" }, { value: "bath", label: "Bathtub" }, { value: "king", label: "King bed" }, { value: "twin", label: "Twin beds" }], values: ["pool", "king"], placeholder: "Add facility" }) }).el,
  h("div", {}, field({ label: "Room rate (₹ per night)", control: money, hint: "Type 7,999 or 7999.50" }).el, moneyOut),
  field({ label: "Phone", control: phone }).el,
  field({ label: "Adults", control: numberStepper({ label: "Adults", value: 2, min: 1, max: 6 }) }).el,
  h("div", { class: "stack" }, checkbox({ label: "Send confirmation on WhatsApp", checked: true }).el, checkbox({ label: "Add airport transfer (₹1,940)" }).el,
    radioGroup({ name: "guarantee", legend: "Guarantee", value: "card", options: [{ value: "card", label: "Card guarantee" }, { value: "advance", label: "Advance payment" }, { value: "none", label: "None (tentative)", hint: "option date applies" }] }).el,
    switchControl({ label: "Auto-assign room before arrival", checked: true }).el))));

/* Pickers */
const special = new Map([[addDays(businessDate(), 9), "Onam"], [addDays(businessDate(), 20), "Peak weekend"]]);
const dp = datePicker({ value: businessDate() });
const dpOut = h("div", { class: "gallery__out" });
const range = dateRangePicker({ from: businessDate(), to: addDays(businessDate(), 3), specialDates: special });
range.onChange((v) => { dpOut.textContent = `Stay: ${v.from} → ${v.to} · ${v.nights} night(s)`; });
dpOut.textContent = "Pick a stay range, or type dates like 24 Dec or 25/12/2026.";
section("pickers", "Date, range and time pickers", card({}, h("div", { class: "gallery__grid" },
  field({ label: "Date", control: dp, hint: "Today is the business date" }).el,
  h("div", {}, field({ label: "Stay dates", control: range }).el, dpOut),
  field({ label: "Arrival time", control: timePicker({ value: "15:00" }), hint: "Check-in time is 15:00" }).el,
  h("div", {}, h("div", { class: "field__label" }, "Calendar (weekends in red, special dates dotted)"), h("div", { class: "popover", style: "position: static; display: inline-block" }, calendar({ value: businessDate(), specialDates: special, onPick: () => {} }))))));

/* Status & display */
section("display", "Status, avatars and KPI tiles", card({},
  demo(...Object.keys(STATUS).map((k) => statusPill(/** @type {keyof typeof STATUS} */ (k)))),
  h("div", { class: "gallery__demo", style: "margin-top: var(--sp-4)" }, avatar("Anita Mohan", { size: 40 }), avatar("Rahul Vijay", { size: 40 }), avatar("Priya Nathan", { size: 40 }), avatar("Mohammed Faizal", { size: 40 })),
  h("div", { class: "grid grid--stats", style: "margin-top: var(--sp-4)" },
    statTile({ label: "Arrivals today", value: 18, icon: "log-in", delta: 12, deltaLabel: "vs last week", trend: [8, 11, 9, 14, 12, 16, 18] }),
    statTile({ label: "Occupancy", value: 78, format: (n) => `${n}%`, icon: "bed", delta: -3, deltaLabel: "vs yesterday", trend: [70, 74, 81, 79, 82, 80, 78] }),
    statTile({ label: "Rooms left tonight", value: 20, icon: "key", trend: [32, 30, 27, 26, 24, 22, 20] }),
    statTile({ label: "Revenue today", value: 482500, format: (n) => formatMoney(n * 100), icon: "wallet", href: "#display" }))));
section("kv", "Key-value, timeline, money and dates", h("div", { class: "grid grid--3" },
  card({ title: "Key-value" }, keyValue([["Guest", "Priya Nathan"], ["Stay", h("span", {}, dateText(businessDate()), " → ", dateText(addDays(businessDate(), 3)))], ["Room rate", moneyText(rupees(7999), { strong: true })], ["GST (5%)", moneyText(39995)], ["Status", statusPill("guaranteed")]])),
  card({ title: "Timeline" }, timeline([{ title: "Booking created", meta: "Anita Mohan · 10:42", icon: "plus", body: "Pool Deluxe Room · CP · 3 nights" }, { title: "Advance received", meta: "UPI · 10:51", icon: "wallet", body: "₹10,000 paid" }, { title: "Confirmation sent", meta: "WhatsApp · 10:52", icon: "send" }])),
  card({ title: "Breadcrumb" }, breadcrumb([{ label: "Reservations", href: "#kv" }, { label: "FK10234", href: "#kv" }, { label: "Modify" }]))));

/* Navigation */
const tabsC = tabs({ label: "Booking sections", tabs: [
  { id: "summary", label: "Summary", panel: h("p", {}, "Summary panel – built only when first opened.") },
  { id: "guests", label: "Guests", count: 2, panel: h("p", {}, "Primary guest and one sharer.") },
  { id: "pay", label: "Payments", panel: h("p", {}, "Deposits and receipts.") }] });
section("nav", "Tabs, stepper and accordion", card({}, tabsC.el),
  h("div", { class: "gallery__demo", style: "margin-top: var(--sp-4); display:block" }, stepper({ steps: ["Upload file", "Check rows", "Review", "Import"], current: 1 })),
  h("div", { style: "margin-top: var(--sp-4)" }, accordion({ items: [
    { id: "a", title: "Cancellation policy", content: h("p", {}, "Free cancellation until 72 hours before arrival, then one night's charge."), open: true },
    { id: "b", title: "Children and extra beds", content: h("p", {}, "Children up to 11 stay free with existing beds (max 2). Extra bed ₹1,500 per night.") },
    { id: "c", title: "Check-in and check-out", content: h("p", {}, "Check-in 15:00, check-out 12:00. Minimum age 18.") }] })));

/* Overlays */
section("overlays", "Dialog, drawer, popover, toast and tooltip", card({}, demo(
  button({ label: "Open dialog", onclick: async () => {
    const r = await openDialog({ code: "DEMO-DLG", title: "Cancel reservation FK10234?", description: "This releases the room and applies the cancellation policy.",
      body: h("p", {}, "The guest will be charged one night (₹7,999 + GST) because the booking is inside 72 hours."),
      actions: [{ label: "Keep booking", variant: "secondary", value: "keep" }, { label: "Cancel booking", variant: "danger", value: "cancel" }] }).result;
    if (r === "cancel") toast({ message: "Reservation FK10234 cancelled", action: { label: "Undo", onClick: () => toast({ message: "Cancellation undone", type: "info" }) } });
  } }),
  button({ label: "Open drawer", onclick: () => void openDrawer({ code: "DEMO-DRW", title: "Guest preferences", body: h("p", {}, "A side panel keeps the page behind visible."), actions: [{ label: "Close", variant: "primary" }] }) }),
  button({ label: "Popover", onclick: (ev) => { const a = /** @type {HTMLElement} */ (ev.currentTarget); openPopover({ anchor: a, label: "Example popover", content: h("div", { class: "menu" }, h("div", { class: "menu__title" }, "Popover"), h("p", { style: "padding: 4px 12px 12px; max-width: 220px" }, "Closes with Esc or an outside click.")) }); } }),
  button({ label: "Success toast", onclick: () => toast({ message: "Booking FK10234 confirmed" }) }),
  button({ label: "Toast with Undo", onclick: () => toast({ message: "Rate updated for 12 dates", action: { label: "Undo", onClick: () => toast({ message: "Rate change undone", type: "info" }) } }) }),
  button({ label: "Error toast", onclick: () => toast({ message: "Could not reach the payment gateway", type: "error" }) }),
  button({ label: "Warning toast", onclick: () => toast({ message: "Only 2 rooms left on 24 Dec", type: "warning" }) }),
  button({ label: "Command palette", icon: "command", onclick: openPalette }),
  button({ label: "Notifications", icon: "bell", onclick: () => void openNotifications() }),
  button({ label: "Help drawer", icon: "help", onclick: () => void openHelp() }),
  button({ label: "Shortcuts", icon: "keyboard", onclick: () => void openShortcuts() }),
  tooltip(button({ label: "Hover for tooltip" }), "Tooltips also appear on keyboard focus", "Ctrl+K")),
  h("div", { class: "gallery__demo", style: "margin-top: var(--sp-4)" }, (() => {
    const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    svg.setAttribute("class", "gold-check"); svg.setAttribute("viewBox", "0 0 64 64"); svg.setAttribute("aria-hidden", "true");
    svg.innerHTML = '<circle cx="32" cy="32" r="25"/><path d="M20 33l8 8 16-17"/>';
    return h("span", {}, svg);
  })(), h("span", { class: "gallery__note" }, "Soft gold check shown after a confirmed booking.")),
  h("div", { class: "gallery__demo", style: "margin-top: var(--sp-3)" }, button({ label: "Set sidebar badge 5", onclick: () => setBadge("RS-16", 5) }))));

/* States */
section("states", "Empty, loading and error states", h("div", { class: "grid grid--3" },
  card({ title: "Empty" }, emptyState({ title: "No enquiries yet", message: "New enquiries from calls, email and WhatsApp will appear here.", action: { label: "New enquiry", href: "#states" } })),
  card({ title: "Loading" }, skeleton({ lines: 4 }), h("div", { style: "margin-top: var(--sp-3)" }, skeleton({ block: true, height: 60 }))),
  card({ title: "Error with retry" }, errorState({ onRetry: () => toast({ message: "Retrying…", type: "info" }) }))));

/* DataTable */
const TYPES = [["GDLX", "Garden Deluxe Room", 799900], ["PDLX", "Pool Deluxe Room", 849900], ["DLXS", "Deluxe Suite", 1450000], ["PRMS", "Premium Suite", 2400000]];
const STATUSES = /** @type {Array<keyof typeof STATUS>} */ (["ready", "dirty", "occupied", "out-of-order"]);
const rows = Array.from({ length: 92 }, (_, i) => {
  const t = TYPES[i < 48 ? 0 : i < 88 ? 1 : i < 91 ? 2 : 3];
  return { id: String(100 + i + Math.floor(i / 23) * 77), floor: Math.floor(i / 23) + 1, code: t[0], type: t[1], rate: t[2], status: STATUSES[(i * 7) % 4] };
});
const table = dataTable({
  id: "design-rooms", label: "Rooms", rows, pageSize: 10, selectable: true, exportName: "rooms", searchPlaceholder: "Search rooms…",
  sort: { key: "id", dir: "asc" },
  filters: [{ key: "code", label: "Room types", options: TYPES.map((t) => ({ value: t[0], label: t[1] })) }, { key: "status", label: "Statuses", options: STATUSES.map((s) => ({ value: s, label: STATUS[s].label })) }],
  columns: [
    { key: "id", label: "Room", sortable: true, required: true, render: (r) => h("strong", {}, r.id) },
    { key: "floor", label: "Floor", sortable: true, align: "right" },
    { key: "type", label: "Room type", sortable: true },
    { key: "status", label: "Status", sortable: true, text: (r) => STATUS[r.status].label, render: (r) => statusPill(r.status) },
    { key: "rate", label: "Base rate", sortable: true, align: "right", text: (r) => formatMoney(r.rate), render: (r) => moneyText(r.rate) },
    { key: "code", label: "Code", hidden: true },
  ],
  bulkActions: [{ label: "Mark clean", icon: "check", onClick: (sel) => toast({ message: `${sel.length} room(s) marked clean (demo)` }) }],
  onRowClick: (r) => toast({ message: `Row clicked: room ${r.id}`, type: "info" }),
});
section("table", "DataTable", h("p", { class: "gallery__note", style: "margin-bottom: var(--sp-3)" }, "Sort (click headers), search, filters, column chooser, saved views, row selection, pagination and CSV export."), table.el);

/* Calendar grid */
const dates0 = businessDate();
const gridRows = [];
for (const [code, name, base] of TYPES) for (const plan of ["BAR · CP", "Aviv Club −10%"]) gridRows.push({ id: `${code}-${plan}`, label: name, sub: plan, group: name, base, derived: plan.startsWith("Aviv Club") });
const price = (/** @type {typeof gridRows[number]} */ r, /** @type {string} */ d) => Math.round((r.base / 100) * (1 + (new Date(d + "T00:00:00Z").getUTCDay() % 6 === 0 ? 0.1 : 0)) * (r.derived ? 0.9 : 1));
const level = priceLevel(gridRows.flatMap((r) => [price(r, dates0), price(r, addDays(dates0, 1))]));
const gridOut = h("div", { class: "gallery__out" }, "Drag across cells (or Shift+arrows, then Enter) to select a block.");
const grid = calendarGrid({
  label: "Sample rate calendar", rows: gridRows.map(({ id, label, sub, group }) => ({ id, label, sub, group })), start: dates0, days: 21,
  specialDates: special,
  renderCell: (row, d) => { const r = /** @type {any} */ (gridRows.find((x) => x.id === row.id)); return h("span", { class: "num" }, String(price(r, d))); },
  cellClass: (row, d) => `lvl-${level(price(/** @type {any} */ (gridRows.find((x) => x.id === row.id)), d))}`,
  isReadOnly: (row) => row.sub?.startsWith("Aviv Club") ?? false,
  onSelect: (s) => { gridOut.textContent = `Selected ${s.rowIds.length} row(s), ${s.from} → ${s.to}`; },
});
section("grid", "Calendar grid", h("p", { class: "gallery__note", style: "margin-bottom: var(--sp-3)" }, "Used for the Rate Calendar and Room Calendar. Hatched cells are derived (read-only); weekends shaded; special dates marked in the header."), grid.el, gridOut);

/* Charts */
section("charts", "Charts (hand-written SVG)", h("div", { class: "grid grid--2" },
  card({ title: "Occupancy – next 7 days" }, barChart({ label: "Occupancy percent", data: ["Thu", "Fri", "Sat", "Sun", "Mon", "Tue", "Wed"].map((l, i) => ({ label: l, value: [78, 86, 94, 71, 62, 58, 66][i] })), format: (n) => `${n}%` })),
  card({ title: "Pickup – last 14 days" }, lineChart({ label: "Bookings per day", labels: Array.from({ length: 14 }, (_, i) => String(i + 1)), series: [{ name: "This year", values: [4, 6, 5, 9, 12, 8, 11, 14, 10, 13, 17, 15, 18, 21] }, { name: "Last year", values: [3, 5, 6, 6, 8, 9, 8, 10, 11, 9, 12, 13, 12, 14] }] })),
  card({ title: "Bookings by source" }, donutChart({ label: "Bookings by source", centerValue: "250", centerLabel: "bookings", slices: [{ label: "Aviv mobile app / Aviv Club", value: 80 }, { label: "OTAs", value: 70 }, { label: "Direct / phone", value: 50 }, { label: "Companies & agents", value: 35 }, { label: "Walk-in", value: 15 }] })),
  card({ title: "Sparkline" }, demo(sparkline([3, 5, 4, 8, 7, 11, 10, 14], { width: 160, height: 40, label: "Pickup" }), h("span", { class: "gallery__note" }, "Inline trend used inside KPI tiles")))));

/* Form section sample + palette note */
section("form", "Page header and form section", card({}, pageHeader({ title: "New Reservation", description: "Create a booking for a guest, company or travel agent.", code: "RS-05", headingLevel: 3, breadcrumb: [{ label: "Reservations", href: "#form" }, { label: "New" }], actions: [button({ label: "Save draft" }), button({ label: "Confirm booking", variant: "primary" })] }),
  formSection({ title: "Stay details", description: "Dates follow the hotel business date." }, field({ label: "Arrival", control: datePicker({ value: businessDate() }), required: true }).el, field({ label: "Nights", control: numberStepper({ label: "Nights", value: 2, min: 1, max: 30 }) }).el)));

main.append(
  pageHeader({ title: "Component gallery", description: "Every Aviv Luxe component. Use the top bar to switch light / dark and Comfortable / Compact.", code: "dev-tools/design-gallery", actions: [button({ label: "Command palette", icon: "command", onclick: openPalette, keys: "Ctrl+K" })] }),
  h("nav", { class: "gallery__toc", attrs: { "aria-label": "Gallery sections" } }, sections.map(([id, title]) => h("a", { href: `#${id}` }, title))),
  h("div", { class: "gallery" }, sections.map(([, , el]) => el)));

// ?open=palette|notifications|help|shortcuts|dialog|drawer|toasts opens that overlay on load (for reviews and screenshots)
const preset = new URLSearchParams(location.search).get("open");
if (preset === "palette") openPalette();
else if (preset === "notifications") void openNotifications();
else if (preset === "help") void openHelp();
else if (preset === "shortcuts") void openShortcuts();
else if (preset === "dialog") main.querySelector("#overlays button")?.click();
else if (preset === "drawer") /** @type {HTMLElement | undefined} */ ([...main.querySelectorAll("#overlays button")][1])?.click();
else if (preset === "toasts") {
  toast({ message: "Booking FK10234 confirmed" });
  toast({ message: "Rate updated for 12 dates", action: { label: "Undo", onClick: () => {} } });
  toast({ message: "Could not reach the payment gateway", type: "error" });
  toast({ message: "Only 2 rooms left on 24 Dec", type: "warning" });
}

document.body.dataset.ready = "1";
void icon;
