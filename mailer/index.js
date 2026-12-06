// dannygong-lead-mailer: reachable only through the Pages service binding (no public route).
// Env: EMAIL (send_email binding), FROM_EMAIL, FROM_NAME (plain text), DANNYGONG_LEAD_TO (secret, never in the repo).
import { buildEmail } from "./template.js";

export default {
  async fetch(request, env) {
    const path = new URL(request.url).pathname;
    if (request.method !== "POST" || path !== "/notify") return new Response("Not found", { status: 404 });
    let body;
    try { body = await request.json(); } catch { return new Response("Bad request", { status: 400 }); }
    if (!body || !body.lead) return new Response("Bad request", { status: 400 });
    if (!env.EMAIL || !env.FROM_EMAIL || !env.DANNYGONG_LEAD_TO) return new Response("Not configured", { status: 503 });
    try {
      await env.EMAIL.send(buildEmail(body.lead, env));
      return new Response("Sent");
    } catch (e) {
      console.error(JSON.stringify({ event: "email_failed", id: body.lead.id ?? null, code: e && e.code, err: String(e && e.message || e).slice(0, 200).replace(/[^@\s]+@[^@\s]+/g, "<address>") }));
      return new Response("Notification failed", { status: 503 });
    }
  },
};
