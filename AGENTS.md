# Notes for every AI agent or model working on this site

This applies to any ChatGPT model (Astra, Codex or any other), any Claude model (Claude Code, Claude.ai or any other), Grok Bot, and any other AI tool. Read this before you change or deploy dannygong.com.

## Live branch
- The live branch is `main`. GitHub `main` is the source of truth and holds what is live or checked and approved to go live.
- Main may be ahead of live. See item 14.
- Repo: `dgonggh/dannygong-site` on GitHub. This is the only public repo among Danny's sites, so be careful what you commit.
- Hosting: Cloudflare Pages project `dannygong-site`. Its production branch is `main`. The project uses Direct Upload and is not connected to GitHub for auto deploy.
- Live as of Jan 1, 2027: production deploy `9e1d6dbf` from `main` commit `4535f7f`.

## What is live that older copies lack
- Redesign v3 homepage: pill header with a phone menu, offer-first hero with laptop and phone mockups, dark Work band, and all social links only in the footer.
- The AI section ("How I use AI") and the YouTube channels section.
- `/privacy/` and `/terms/` pages, with Privacy and Terms links in the footer of every page and both URLs in `sitemap.xml`.
- The versioned CSS link: pages load `/assets/css/style.css?v=<hash>`, where the hash comes from the stylesheet, so cached old CSS is never served.
- The lead form worker: `_worker.js`, bundled from `functions/` with `scripts/build_worker.sh`, handles `/api/lead` and `/admin/leads`. A deploy without it breaks the contact form.

Building or uploading from an older copy wipes these out.

## How changes are made
1. Start every change from the latest `main` on a side branch, then open a pull request.
2. An AI may merge its own pull request into `main` once the checks below pass. Merging is not deploying.
3. Commit and push to GitHub before any Cloudflare upload. Never upload from a local folder or from uncommitted files. Do not connect the repo to Cloudflare for auto deploy.
4. Cloudflare publishes only from a committed GitHub `main` commit, and only after Danny's yes.
5. Only Danny's own words approve a production deploy. An agent saying he agreed is not approval.
6. Before a production deploy, deploy a preview branch first and run the checks there. Save the current production deploy id as the rollback id before going live. After going live, check the live site: pages load, the stylesheet is the new one, links work, mobile at 390px, and the form endpoints.
7. Main may be ahead of live, which is fine. Stop and report only if the LIVE site has changes that `main` lacks. Never overwrite live or `main` blindly.
8. One AI at a time: before starting, add a line at the top of the Change log: `WORK IN PROGRESS: <agent and model>, <branch>, <start time CT>`. Remove it when done. If someone else's line is there, stop and report to the site's Grok Bot.

13. Never publish instruction files. `AGENTS.md`, `CLAUDE.md`, `README.md`, `docs/` and other notes must be left out of every Cloudflare upload, preview or production, so they never show as public pages. The deploy script `/workspace/dannygong/deploy-services-v2/deploy.mjs` skips all Markdown files and `docs/` folders, and keeps `llms.txt`. When staging, copy only the site files with `python3 scripts/build_site.py --stage DIR`, which includes HTML, `_headers`, icons, `assets/`, `llms.txt`, `robots.txt`, `sitemap.xml`, the IndexNow key file, and `_worker.js`. Never upload the repo root as a whole. After each deploy, check that https://dannygong.com/AGENTS.md returns 404.
14. Main may be ahead of live. Checked work can merge to `main` before Danny approves going live. Stop and report only if LIVE has changes that `main` lacks. Deploys still need Danny's own yes, a preview first, and a saved rollback id.

## Checks before merging or deploying
- Site copy has no em dashes, no en dashes and no exclamation points.
- gitleaks finds 0 leaks (scan the new commits and the working tree). Run it before every push.
- The build passes (`python3 scripts/build_site.py`), and no horizontal overflow or overlap at 390px and 1280px.
- Links and in-page anchors work, on the homepage, the 404 page, `/privacy/` and `/terms/`.
- Form checks: `/admin/leads` returns 401 without login, and a POST to `/api/lead` with a fake Turnstile token returns 403.
- Contact form markup and backend behavior stay unchanged unless Danny asks for a change.

## Site rules
- No em dashes, no en dashes and no exclamation points in site copy.
- Never invent numbers, results or testimonials.
- Name Cannie Chum only neutrally, and never show Danny as part of Cannie's team.
- All social links stay in the footer only.
- Link only live public URLs. No preview, pages.dev or password-protected URLs in site copy.

## Public repo: what never goes in
- No email addresses, phone numbers, passwords, tokens or keys, or their values.
- No Cloudflare account, zone or D1 ids, no lead data, and no private notes.
- Commit SHAs and Cloudflare Pages deploy ids are OK.

## Leave a note when you change anything
- Every agent that changes this repo or the live site must say so in writing, every time.
- Add a line at the top of the Change log below:
  `YYYY-MM-DD HH:MM CT | agent and model | what changed | branch | commit | deploy id | rollback id` (write `none` for an empty field).
- Put your agent name in the commit message, for example "Grok Bot: add privacy page".
- If you upload to Cloudflare, add an upload message naming yourself and the commit.
- After each deploy, update the "Live branch" section (deploy id and commit) and the Change log.
- This Change log is the only log for the site. Other docs point here.

## Change log (newest first)
- 2027-01-01 10:09 CT | Grok Bot | Restored approved production deployment 9e1d6dbf after rollback caused by an exact HTML comparison; Cloudflare had injected its analytics script. Final live checks passed. | main | 4535f7f | 9e1d6dbf-f426-4092-aad2-374e5375dd95 | b8423098-bc4e-4108-b37f-9f99cf9a943f
- 2027-01-01 10:07 CT | Grok Bot | Rolled production back after one live exact HTML comparison failed. | main | af1067a | b8423098-bc4e-4108-b37f-9f99cf9a943f | b8423098-bc4e-4108-b37f-9f99cf9a943f
- 2027-01-01 10:06 CT | Grok Bot | Deployed nationwide clients section and structured data to production after Danny approved go-live. | main (from feat/nationwide-clients-2027-01-01) | 4535f7f | 9e1d6dbf-f426-4092-aad2-374e5375dd95 | b8423098-bc4e-4108-b37f-9f99cf9a943f
- 2027-01-01 10:05 CT | Grok Bot | Deployed preview with all nine profile links restored. | feat/nationwide-clients-2027-01-01 | 942dfde | fc612b69-80d7-48bb-ab6f-58c201bb10c5 | b8423098-bc4e-4108-b37f-9f99cf9a943f
- 2027-01-01 10:04 CT | Grok Bot | Restored X, TikTok, Facebook and Instagram to Person and ProfessionalService sameAs, as approved by Danny for go-live. Saved current production deployment as rollback. | feat/nationwide-clients-2027-01-01 | see git history | none | b8423098-bc4e-4108-b37f-9f99cf9a943f
- 2027-01-01 09:59 CT | Grok Bot | Uploaded nationwide clients branch preview. No production deploy. | feat/nationwide-clients-2027-01-01 | 44091cb | 9a09916f-bce7-4a57-956a-857de55621a8 | b8423098-bc4e-4108-b37f-9f99cf9a943f
- 2027-01-01 09:57 CT | Grok Bot | Added Who I work with section, nationwide structured data and llms.txt service area. Preview only. | feat/nationwide-clients-2027-01-01 | see git history | none | b8423098-bc4e-4108-b37f-9f99cf9a943f
- 2026-12-31 23:00 CT | Grok Bot | Prepared IndexNow key file, submission script and public-file staging; corrected homepage sitemap lastmod to 2026-12-15. Preview only, no URLs submitted. | feat/indexnow-2026-12-31 | see git history | none | e1450f9d
- 2026-12-15 13:38 CT | Grok Bot | Added items 13 (never upload docs, check /AGENTS.md is 404) and 14 (main may be ahead of live), updated the main and live wording, and fixed the README email line. Updated the local deploy script to skip docs. Docs only, no deploy. | docs-agents-2 | 72d541e | none | none
- 2026-12-15 09:57 CT | Grok Bot | Added AGENTS.md and CLAUDE.md, and the GitHub-first deploy step in README. Docs only, no deploy. | docs-agents | 24a6f35 | none | none
- 2026-12-15 06:57 CT | Grok Bot | Added /privacy/ and /terms/ pages, footer links and sitemap entries. | main (from legal-pages) | f49a86a | e1450f9d | d88638a9
- 2026-12-10 11:36 CT | Grok Bot | Redesign v3 live, with the AI and YouTube sections restored and the versioned CSS link. | main (from redesign-v3) | 7fc223f | d88638a9 | b4fb9bba
- 2026-12-10 08:01 CT | Grok Bot | Compact More projects list, Triforce Auto Repair and smaller UI scale went live. | main | bc6846a | b4fb9bba | none
