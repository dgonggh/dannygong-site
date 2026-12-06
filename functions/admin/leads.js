// GET /admin/leads: password-protected list of contact form leads. ?format=csv downloads a CSV.
// Basic Auth. Fails closed if the password secret is missing or too short. Constant-time compare.
// After 10 failed logins from one IP in 10 minutes it answers 429. Never indexed, never cached.
import { json, ipHash, countEvents, safeEqual } from "../_lib/common.js";

const FAIL_LIMIT = 10;
const FAIL_WINDOW = 600;
const SEC = {
  "X-Robots-Tag": "noindex, nofollow, noarchive",
  "Cache-Control": "no-store, private",
  "Referrer-Policy": "no-referrer",
  "X-Content-Type-Options": "nosniff",
  "Content-Security-Policy": "default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'",
};
const text = (body, status, extra = {}) => new Response(body, { status, headers: { "Content-Type": "text/plain; charset=utf-8", ...SEC, ...extra } });
const challenge = () => text("Authentication required", 401, { "WWW-Authenticate": 'Basic realm="Leads", charset="UTF-8"' });
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
// Neutralize spreadsheet formulas in CSV cells.
const csvCell = (v) => {
  let s = String(v ?? "");
  if (/^[=+\-@\t\r]/.test(s)) s = "'" + s;
  return '"' + s.replace(/"/g, '""') + '"';
};

export async function onRequestGet({ request, env }) {
  const user = env.DANNYGONG_ADMIN_USER, pass = env.DANNYGONG_ADMIN_PASS;
  if (!user || !pass || String(pass).length < 12) return text("Admin is not configured", 503); // fail closed

  const ih = await ipHash(request, env);
  const key = "adminfail:" + ih;
  if ((await countEvents(env, key, FAIL_WINDOW, false)) >= FAIL_LIMIT) return text("Too many failed logins. Try again later.", 429, { "Retry-After": String(FAIL_WINDOW) });

  const h = request.headers.get("Authorization") || "";
  if (!h.startsWith("Basic ")) return challenge();
  let u = "", p = "";
  try {
    const dec = atob(h.slice(6).trim());
    const i = dec.indexOf(":");
    if (i < 0) throw new Error("format");
    u = dec.slice(0, i); p = dec.slice(i + 1);
  } catch { await countEvents(env, key, FAIL_WINDOW, true); return challenge(); }
  const okU = await safeEqual(u, user), okP = await safeEqual(p, pass);
  if (!(okU && okP)) { await countEvents(env, key, FAIL_WINDOW, true); return challenge(); }

  const url = new URL(request.url);
  const { results } = await env.DB.prepare(
    "SELECT id, created_at, name, email, phone, website, topic, message, page, notification_status FROM leads ORDER BY id DESC LIMIT 1000"
  ).all();
  const rows = results || [];

  if (url.searchParams.get("format") === "csv") {
    const cols = ["id", "created_at", "name", "email", "phone", "website", "topic", "message", "page", "notification_status"];
    const body = [cols.join(","), ...rows.map((r) => cols.map((c) => csvCell(r[c])).join(","))].join("\r\n") + "\r\n";
    return new Response(body, { status: 200, headers: { "Content-Type": "text/csv; charset=utf-8", "Content-Disposition": 'attachment; filename="dannygong-leads.csv"', ...SEC } });
  }

  const fmt = (iso) => { try { return new Date(iso).toLocaleString("en-US", { timeZone: "America/Chicago", month: "short", day: "numeric", hour: "numeric", minute: "2-digit" }) + " CT"; } catch { return iso; } };
  const tr = rows.map((r) => `<tr><td>${esc(fmt(r.created_at))}</td><td>${esc(r.name)}</td><td><a href="mailto:${esc(r.email)}">${esc(r.email)}</a></td><td>${esc(r.phone)}</td><td>${esc(r.website)}</td><td>${esc(r.topic)}</td><td class="m">${esc(r.message)}</td><td>${esc(r.notification_status)}</td></tr>`).join("");
  const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow,noarchive"><title>Leads</title>
<style>body{font:14px/1.4 system-ui,sans-serif;margin:16px;color:#141414;background:#f5f4f0}h1{font-size:20px;margin:0 0 4px}p{margin:0 0 12px;color:#57534e}a{color:#1f4fd8}.w{overflow-x:auto}table{border-collapse:collapse;background:#fff;width:100%;min-width:760px}th,td{border:1px solid #e2dfd8;padding:6px 8px;text-align:left;vertical-align:top}th{background:#ebe9e2;font-size:12px;text-transform:uppercase;letter-spacing:.06em}td.m{max-width:340px;white-space:pre-wrap;overflow-wrap:anywhere}</style></head><body>
<h1>Leads</h1><p>${rows.length} most recent. <a href="?format=csv">Download CSV</a></p><div class="w"><table><thead><tr><th>When</th><th>Name</th><th>Email</th><th>Phone</th><th>Website</th><th>Topic</th><th>Message</th><th>Email status</th></tr></thead><tbody>${tr || '<tr><td colspan="8">No leads yet.</td></tr>'}</tbody></table></div></body></html>`;
  return new Response(html, { status: 200, headers: { "Content-Type": "text/html; charset=utf-8", ...SEC } });
}

export function onRequest() {
  return text("Method not allowed", 405, { Allow: "GET" });
}
