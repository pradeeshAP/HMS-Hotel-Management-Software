// @ts-check
/**
 * Scenario for CM-01 Demo entry: pick a sample role, press "Open demo" – no email, password or code –
 * and the session holds that person's name, role and permissions, and is written to the audit log.
 */
import { currentUser } from "../../core/auth.js";

/** @param {import("../harness.js").Ctx} ctx */
export default async function scenario(ctx) {
  const $ = (/** @type {string} */ s) => /** @type {HTMLElement | null} */ (ctx.doc.querySelector(s));

  ctx.check("nobody is signed in when the page opens", currentUser() === null);
  ctx.check("the page asks for no email or password", !$("#email") && !$("#password"));
  ctx.check("the role picker is labelled and starts on Front Office Manager", !!$("label[for=demo-role]") && /** @type {HTMLSelectElement} */ ($("#demo-role")).selectedOptions[0]?.textContent === "Front Office Manager");

  ctx.fill("#demo-role", "u-anita");
  ctx.click("#open-demo");
  const signedIn = await ctx.waitFor(() => currentUser() !== null, 4000);
  ctx.check("Open demo signs in as the chosen role: session holds name, role and permissions", signedIn && currentUser()?.name === "Anita Mohan" && currentUser()?.role === "Reservation Manager" && (currentUser()?.permissions?.length ?? 0) > 0, JSON.stringify(currentUser()));

  await ctx.wait(300);
  const audit = await ctx.services.audit.listAudit({ entity: "users", entityId: "u-anita", action: "login", limit: 1 });
  ctx.check("sign-in is written to the audit log", audit.items[0]?.note === "Signed in" && audit.items[0]?.userId === "u-anita", JSON.stringify(audit.items[0]));
}
