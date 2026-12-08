// @ts-check
/** SYS-00 – temporary welcome page: proves fonts, colours, dark mode and one mock service call. */
import { initBasicChrome } from "/js/core/shell.js";
import { h, $ } from "/js/core/dom.js";
import { formatDate } from "/js/core/format.js";
import { system } from "/js/services/index.js";

initBasicChrome();

const SWATCHES = [
  ["Forest Green", "#1F3D33", "--c-aviv"],
  ["Deep Ink", "#0E1A2B", "--c-ink"],
  ["Champagne Gold", "#C8A96A", "--c-gold"],
  ["Ivory", "#F7F4EE", "--c-ivory"],
  ["Pearl", "#FFFFFF", "--c-pearl"],
  ["Stone", "#6B7280", "--c-stone"],
  ["Mist", "#E7E3DA", "--c-mist"],
];

$("#swatches").append(
  ...SWATCHES.map(([name, hex, token]) =>
    h("div", { class: "swatch" },
      h("div", { class: "swatch__chip", attrs: { style: `background: var(${token})` } }),
      h("div", { class: "swatch__meta" },
        h("span", { class: "swatch__name" }, name),
        h("span", { class: "swatch__hex" }, hex)))
  )
);

const counterEl = $("#counter");
const statusEl = $("#mock-status");

async function refresh() {
  try {
    const [property, value, businessDate] = await Promise.all([system.getProperty(), system.getCounter(), system.getBusinessDate()]);
    $("#property-line").textContent = `${property.name} · ${property.rooms} rooms`;
    counterEl.textContent = String(value);
    $("#bd-line").textContent = `Business date: ${formatDate(businessDate, "long")}`;
    statusEl.textContent = "Saved in this browser – it survives a reload until you reset.";
  } catch (err) {
    statusEl.textContent = "The demo data could not be loaded.";
    console.error(err);
  }
}

$("#bump").addEventListener("click", async () => {
  counterEl.textContent = String(await system.bumpCounter());
});

$("#reset").addEventListener("click", async () => {
  await system.resetData();
  await refresh();
  statusEl.textContent = "Demo data restored to the original seed.";
});

await refresh();
document.body.dataset.ready = "1";
