// Compact lead email: fits one phone screen. Header band uses the site's three main colors.
const INK = "#141414", BLUE = "#1f4fd8", SAND = "#cfcbc2", BG = "#f5f4f0", MUTED = "#57534e";
const clean = (v, n = 500) => String(v ?? "").replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g, "").trim().slice(0, n);
const one = (s) => s.replace(/\s*[\r\n]+\s*/g, " ");
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const EMAIL_RE = /^[^\s@,;<>"]+@[^\s@,;<>"]+\.[^\s@,;<>"]+$/;
const MSG_MAX = 220;

function ctTime(iso) {
  const d = iso ? new Date(iso) : new Date();
  const t = isNaN(d) ? new Date() : d;
  return new Intl.DateTimeFormat("en-US", { timeZone: "America/Chicago", weekday: "short", month: "short", day: "numeric", hour: "numeric", minute: "2-digit" }).format(t) + " CT";
}
function clip(s) {
  s = one(clean(s, 2000));
  if (s.length <= MSG_MAX) return s;
  let cut = s.slice(0, MSG_MAX - 3);
  const sp = cut.lastIndexOf(" ");
  if (sp > MSG_MAX * 0.6) cut = cut.slice(0, sp);
  return cut.trimEnd() + "...";
}
const telHref = (p) => { const d = p.replace(/\D/g, ""); return "tel:+" + (p.trim().startsWith("+") ? d : d.length === 10 ? "1" + d : d); };

export function buildEmail(lead, env = {}) {
  const name = one(clean(lead.name, 100)) || "(no name)";
  const email = clean(lead.email, 254);
  const phone = one(clean(lead.phone, 40));
  const site = one(clean(lead.website, 200));
  const topic = one(clean(lead.topic, 120)) || "General inquiry";
  const msg = clip(lead.message);
  const link = `color:${BLUE};text-decoration:underline`;
  const rows = [];
  const add = (l, h, t) => rows.push([l, h, t]);
  add("Name", esc(name), name);
  add("Email", EMAIL_RE.test(email) ? `<a href="mailto:${esc(email)}" style="${link};word-break:break-all">${esc(email)}</a>` : esc(email || "Not given"), email || "Not given");
  if (phone) add("Phone", `<a href="${esc(telHref(phone))}" style="${link}">${esc(phone)}</a>`, phone);
  if (site) add("Website", /^https?:\/\//i.test(site) ? `<a href="${esc(site)}" style="${link};word-break:break-all">${esc(site.replace(/^https?:\/\//i, "").replace(/\/$/, ""))}</a>` : esc(site), site);
  if (msg) add("Message", esc(msg), msg);
  add("Sent", esc(ctTime(lead.created_at)), ctTime(lead.created_at));
  const subject = one(`New lead: ${name}, ${topic}`).slice(0, 200);
  const foot = "Replying goes to the sender.";
  const rowHtml = rows.map(([l, h]) => `<tr><td style="padding:5px 16px;border-bottom:1px solid #e8e6df;font-size:15px;line-height:1.35;color:${INK}"><b style="color:${MUTED};font-weight:700">${esc(l)}:</b> ${h}</td></tr>`).join("\n");
  const html = `<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light only"><meta name="supported-color-schemes" content="light"><title>${esc(subject)}</title></head>
<body bgcolor="#ffffff" style="margin:0;padding:0;background:#ffffff;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;color:${INK}">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="#ffffff" style="max-width:600px;margin:0 auto;background:#ffffff">
<tr><td bgcolor="${BG}" style="background:${BG};padding:18px 16px 14px">
<div style="font-size:16px;line-height:1.25;font-weight:700;color:${INK}">Danny Gong website</div>
<div style="font-size:13px;line-height:1.3;margin-top:3px;color:${MUTED}">New lead: ${esc(topic)}</div>
</td></tr>
<tr><td style="padding:0;font-size:0;line-height:0"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
<td width="34%" bgcolor="${INK}" style="height:5px;background:${INK};font-size:0;line-height:0">&nbsp;</td>
<td width="33%" bgcolor="${BLUE}" style="height:5px;background:${BLUE};font-size:0;line-height:0">&nbsp;</td>
<td width="33%" bgcolor="${SAND}" style="height:5px;background:${SAND};font-size:0;line-height:0">&nbsp;</td>
</tr></table></td></tr>
${rowHtml}
<tr><td style="padding:8px 16px 12px;font-size:12px;line-height:1.4;color:${MUTED}">${esc(foot)}</td></tr>
</table></body></html>`;
  const text = ["Danny Gong website", `New lead: ${topic}`, "", ...rows.map(([l, , t]) => `${l}: ${t}`), "", foot].join("\n");
  const m = {
    from: { email: env.FROM_EMAIL, name: env.FROM_NAME || "Danny Gong website" },
    to: env.DANNYGONG_LEAD_TO,
    subject,
    text,
    html,
  };
  if (EMAIL_RE.test(email)) m.replyTo = email;
  return m;
}
