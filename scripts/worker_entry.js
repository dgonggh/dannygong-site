// Entry for the single-file Worker build (_worker.js). It routes the two Functions and serves everything else as static assets.
// Source of truth stays in functions/. Build with scripts/build_worker.sh.
import * as lead from "../functions/api/lead.js";
import * as admin from "../functions/admin/leads.js";

const ROUTES = { "/api/lead": lead, "/admin/leads": admin };

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    const path = url.pathname.replace(/\/+$/, "") || "/";
    const mod = ROUTES[path];
    if (mod) {
      const fn = (request.method === "POST" && mod.onRequestPost) || (request.method === "GET" && mod.onRequestGet) || mod.onRequest;
      return fn({ request, env, ctx });
    }
    return env.ASSETS.fetch(request);
  },
};
