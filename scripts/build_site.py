#!/usr/bin/env python3
"""Generate the static site (HTML, CSS, and SEO files) at the repository root."""
import argparse, html, json, re, shutil, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from content import *
import hashlib
ASSET_V = hashlib.sha1((Path(__file__).parent / "src" / "style.src.css").read_bytes()).hexdigest()[:8]

ROOT = Path(__file__).resolve().parents[1]
SRC = Path(__file__).resolve().parent / "src"
OUT = ROOT
esc = html.escape

ICONS = {
 "x": '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M13.76 10.8 21.4 2h-2.16l-6.62 7.63L7.3 2H2.5l8.03 11.62L2.5 22h2.16l7.03-8.1L16.7 22h4.8L13.76 10.8Zm-2.49 2.87-.81-1.15L5.2 3.5h2.8l5.21 7.43.81 1.15 6.84 9.76h-2.8l-5.79-8.17Z"/></svg>',
 "tiktok": '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M14.2 3h2.12c.18 1.53 1.1 2.86 2.4 3.62 1.02.6 2.16.8 3.28.8v2.2c-1.5-.02-2.96-.4-4.28-1.12v6.7a6.7 6.7 0 1 1-6.7-6.7c.28 0 .55.02.82.07v2.3a4.4 4.4 0 1 0 3.36 4.27V3Z"/></svg>',
 "linkedin": '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M6.5 9.3H3.9V20h2.6V9.3ZM5.2 4A1.55 1.55 0 1 0 5.2 7.1 1.55 1.55 0 0 0 5.2 4ZM20.1 20h-2.6v-5.7c0-1.55-.53-2.6-1.87-2.6-1.02 0-1.63.69-1.9 1.36-.1.24-.12.58-.12.92V20h-2.6s.03-8.72 0-10.7h2.6v1.52c.35-.53 1.53-1.72 3.73-1.72 2.72 0 4.76 1.78 4.76 5.6V20Z"/></svg>',
 "facebook": '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M14.5 8.5V6.8c0-.7.15-1.1 1.15-1.1h1.35V3h-2.2C11.9 3 11 4.7 11 6.6v1.9H9v2.7h2V21h3.5v-9.8h2.35l.35-2.7H14.5Z"/></svg>',
 "youtube": '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M23 12.2s0-3.2-.4-4.6c-.22-.86-.9-1.54-1.76-1.76C19.5 5.4 12 5.4 12 5.4s-7.5 0-8.84.44C2.3 6.06 1.62 6.74 1.4 7.6 1 9 1 12.2 1 12.2s0 3.2.4 4.6c.22.86.9 1.54 1.76 1.76C4.5 19 12 19 12 19s7.5 0 8.84-.44c.86-.22 1.54-.9 1.76-1.76.4-1.4.4-4.6.4-4.6ZM9.75 15.5v-6.6l6.2 3.3-6.2 3.3Z"/></svg>',
 "instagram": '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 7.4A4.6 4.6 0 1 0 16.6 12 4.6 4.6 0 0 0 12 7.4Zm0 7.6A3 3 0 1 1 15 12a3 3 0 0 1-3 3Zm5.85-8.7a1.08 1.08 0 1 1-1.08-1.08 1.08 1.08 0 0 1 1.08 1.08ZM20.5 7.15a5.86 5.86 0 0 0-1.6-4.16 5.86 5.86 0 0 0-4.16-1.6c-1.64-.1-6.55-.1-8.19 0A5.9 5.9 0 0 0 2.4 7.14c-.1 1.64-.1 6.55 0 8.19a5.86 5.86 0 0 0 1.6 4.16 5.9 5.9 0 0 0 4.16 1.6c1.64.1 6.55.1 8.19 0a5.86 5.86 0 0 0 4.16-1.6 5.86 5.86 0 0 0 1.6-4.16c.1-1.64.1-6.54 0-8.18ZM18.2 17.7a3.34 3.34 0 0 1-1.88 1.88c-1.3.52-4.39.4-5.32.4s-4.03.11-5.32-.4A3.34 3.34 0 0 1 3.8 17.7c-.52-1.3-.4-4.39-.4-5.32s-.11-4.03.4-5.32A3.34 3.34 0 0 1 5.68 5.18c1.3-.52 4.39-.4 5.32-.4s4.03-.11 5.32.4A3.34 3.34 0 0 1 18.2 6.06c.52 1.3.4 4.39.4 5.32s.12 4.03-.4 5.32Z"/></svg>',
}
def line_icon(paths):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{paths}</svg>'
FEAT_ICONS = {
 "layout": line_icon('<rect x="3" y="3" width="18" height="18" rx="2.5"/><path d="M3 9h18"/><path d="M9 21V9"/>'),
 "zap": line_icon('<path d="M13 2 3 14h9l-1 8 10-12h-9l1-8z"/>'),
 "search": line_icon('<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/>'),
 "mail": line_icon('<rect x="2.5" y="4.5" width="19" height="15" rx="2.5"/><path d="m3 7 9 6 9-6"/>'),
 "globe": line_icon('<circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19"/><path d="M12 2.5c2.6 2.7 4 6 4 9.5s-1.4 6.8-4 9.5c-2.6-2.7-4-6-4-9.5s1.4-6.8 4-9.5z"/>'),
 "sparkle": line_icon('<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"/><path d="M19 15l.7 1.8 1.8.7-1.8.7L19 20l-.7-1.8-1.8-.7 1.8-.7z"/>'),
}
ARROW_UR = '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg>'
ARROW_R = '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg>'
NEWTAB = '<span class="sr-only"> (opens in a new tab)</span>'
EXT = 'target="_blank" rel="noopener noreferrer"'

def socials(extra_class=""):
    items = []
    for key, label, aria, url in SOCIALS:
        plat = aria.split(" (")[0]
        pre = "" if plat == label else f'<span class="sr-only">{esc(plat)}: </span>'
        items.append(f'<li><a href="{url}" {EXT}>{ICONS[key]}<span>{pre}{esc(label)}{NEWTAB}</span></a></li>')
    return f'<ul class="socials {extra_class}" aria-label="Social profiles">' + "".join(items) + "</ul>"

def img(slug, alt, eager=False):
    return (f'<img src="/assets/img/{slug}-1100.webp" srcset="/assets/img/{slug}-640.webp 640w, /assets/img/{slug}-1100.webp 1100w" '
            f'sizes="(min-width: 861px) 560px, calc(100vw - 32px)" width="1100" height="688" alt="{esc(alt)}" loading="lazy" decoding="async">')

MENU_ICON = '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true" focusable="false"><path d="M4 7h16"/><path d="M4 12h16"/><path d="M4 17h16"/></svg>'
NAV_LINKS = [("work", "Work"), ("services", "Services"), ("about", "About"), ("contact", "Contact")]

def header(home=False):
    p = "" if home else "/"
    links = "".join(f'<li><a href="{p}#{a}">{t}</a></li>' for a, t in NAV_LINKS)
    return f'''<header class="site-header" id="top">
  <div class="container">
    <div class="header-bar">
      <a class="brand" href="/" aria-label="Danny Gong, home"><img src="/favicon.svg" width="26" height="26" alt="" decoding="async"><span>Danny Gong</span></a>
      <nav class="nav" aria-label="Primary"><ul class="nav-list">{links}</ul></nav>
      <a class="btn btn-primary btn-sm header-cta" href="{p}#contact" data-topic="Website for my business">Start a project</a>
      <details class="menu">
        <summary class="menu-btn" aria-label="Open menu">{MENU_ICON}</summary>
        <nav class="menu-panel" aria-label="Menu"><ul>{links}</ul></nav>
      </details>
    </div>
  </div>
</header>'''

def footer_socials():
    items = []
    for key, label, aria, url in SOCIALS:
        plat = aria.split(" (")[0]
        pre = "" if plat == label else f'<span class="sr-only">{esc(plat)}: </span>'
        handle = "" if plat == label else f' {esc(label)}'
        items.append(f'<li><a href="{url}" {EXT}>{ICONS[key]}<span><span class="soc-plat">{esc(plat)}</span>{handle}{NEWTAB}</span></a></li>')
    return '<ul class="foot-socials" aria-label="Social profiles">' + "".join(items) + "</ul>"

def footer(home=True):
    p = "" if home else "/"
    links = "".join(f'<li><a href="{p}#{a}">{t}</a></li>' for a, t in NAV_LINKS)
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="foot-grid">
      <div class="foot-brand">
        <a class="brand brand-light" href="/"><img src="/favicon.svg" width="26" height="26" alt="" decoding="async"><span>Danny Gong</span></a>
        <p>{esc(FOOTER_LINE)}</p>
        <a class="btn btn-light btn-sm" href="{p}#contact" data-topic="Website for my business">Start a project</a>
      </div>
      <div class="foot-col">
        <p class="foot-title">Explore</p>
        <ul class="foot-links">{links}</ul>
      </div>
      <div class="foot-col foot-follow">
        <p class="foot-title">Follow</p>
        {footer_socials()}
      </div>
    </div>
    <div class="foot-bottom">
      <p>© 2026 Danny Gong · Austin, Texas</p>
      <nav class="foot-legal" aria-label="Legal"><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a></nav>
      <a href="#top">Back to top</a>
    </div>
  </div>
</footer>'''

def contact_form():
    rows = {}
    for name, label, typ, req, mx, ac in FORM_FIELDS:
        rq = ' required aria-required="true"' if req else ""
        acx = f' autocomplete="{ac}"' if ac else ""
        if typ == "textarea":
            ctl = f'<textarea id="f-{name}" name="{name}" rows="3" maxlength="{mx}"{rq}></textarea>'
        else:
            extra = ' inputmode="tel"' if typ == "tel" else (' placeholder="https://"' if typ == "url" else "")
            ctl = f'<input id="f-{name}" name="{name}" type="{typ}" maxlength="{mx}"{rq}{acx}{extra}>'
        rows[name] = f'<div class="field f-{name}"><label for="f-{name}">{esc(label)}</label>{ctl}</div>'
    return f'''<form id="contact-form" class="contact-form" method="post" action="/api/lead" novalidate>
          <div class="form-grid">
            {rows["name"]}
            {rows["email"]}
            {rows["phone"]}
            {rows["website"]}
            {rows["message"]}
          </div>
          <input type="hidden" id="f-topic" name="topic" value="{esc(DEFAULT_TOPIC)}">
          <p class="topic-line" id="topic-line" hidden>Topic: <span id="topic-text"></span></p>
          <div class="hp" aria-hidden="true"><label for="f-company">Company (leave empty)</label><input id="f-company" name="company" type="text" tabindex="-1" autocomplete="off"></div>
          <div class="cf-turnstile" data-sitekey="{TURNSTILE_SITEKEY}" data-action="lead" data-theme="light" data-size="flexible" data-appearance="interaction-only"></div>
          <div class="form-actions">
            <button class="btn btn-primary" type="submit" id="contact-submit">Send message</button>
            <p class="privacy">{esc(PRIVACY_LINE)}</p>
          </div>
          <p class="form-status" id="contact-status" role="status" aria-live="polite" tabindex="-1"></p>
          <noscript><p class="form-status is-error">Please turn on JavaScript to send a message.</p></noscript>
        </form>
        <script src="/assets/js/contact.js" defer></script>
        <script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>'''

def project(p, idx):
    pid = f"project-{p['slug']}"
    feats = "".join(f"<li>{esc(f)}</li>" for f in p["features"])
    tags = "".join(f"<li>{esc(t)}</li>" for t in p["tags"])
    return f'''
      <article class="project" id="{pid}" aria-labelledby="{pid}-title">
        <figure class="project-media">{img(p["slug"], p["alt"])}</figure>
        <div class="project-body">
          <p class="project-kicker">Built for {esc(p["built_for"])} · {esc(p["kind"])}</p>
          <h3 id="{pid}-title">{esc(p["title"])}</h3>
          <p class="project-desc">{esc(p["desc"])}</p>
          <p class="mini-label">Key features</p>
          <ul class="features">{feats}</ul>
          <ul class="tags" aria-label="Project tags">{tags}</ul>
          <div class="project-links">
            <a class="project-link" href="{p["url"]}" {EXT}>Visit {esc(p["domain"])} {ARROW_UR}{NEWTAB}</a>
            <a class="project-ask" href="#contact" data-topic="{esc("Project: " + p["title"], quote=True)}">Ask about a site like this</a>
          </div>
        </div>
      </article>'''

def tq(t):
    """Escape text and use typographic apostrophes, matching the rest of the site."""
    return esc(t.replace("'", "\u2019"))


def proof_text(t):
    """Proof line; a trailing parenthetical (the test date) is set smaller and lighter."""
    if " (" in t and t.rstrip(".").endswith(")"):
        head, note = t.split(" (", 1)
        return f'<span>{tq(head)}</span><span class="proof-note">({tq(note)}</span>'
    return f"<span>{tq(t)}</span>"


def proof_card(p):
    return f'''
        <article class="proof">
          <figure class="proof-media"><picture>{"<source media=\"(max-width: 759px)\" srcset=\"/assets/img/" + p["slug"] + "-phone.webp\" type=\"image/webp\">" if p.get("phone_crop") else ""}<img src="/assets/img/{p["slug"]}-1100.webp" srcset="/assets/img/{p["slug"]}-640.webp 640w, /assets/img/{p["slug"]}-1100.webp 1100w" sizes="(min-width: 760px) 44vw, calc(100vw - 32px)" width="1100" height="688" alt="{esc(p["alt"])}" loading="lazy" decoding="async"></picture></figure>
          <div class="proof-body">
            <div class="proof-head"><h3>{esc(p["title"])}</h3><p class="proof-kicker">{esc(p["client"])}</p></div>
            <p class="proof-outcome">{tq(p["outcome"])}</p>
            <p class="proof-built">{tq(p["built"])}</p>
            <p class="proof-result"><span class="proof-label">Proof</span>{proof_text(p["proof"])}</p>
            <div class="proof-actions">
              <a class="btn btn-primary btn-sm" href="{p["url"]}" {EXT}>Live site {ARROW_UR}{NEWTAB}</a>
              <a class="btn btn-secondary btn-sm" href="#contact" data-topic="{esc(p["topic"], quote=True)}">Ask about this</a>
            </div>
          </div>
        </article>'''


def more_project(p):
    line = f'<p>{tq(p["line"])}</p>' if p.get("line") else ""
    if p.get("url"):
        name = f'<a href="{p["url"]}" {EXT}>{tq(p["title"])} {ARROW_UR}{NEWTAB}</a>'
        status = ""
    else:
        name = f'<span class="more-name">{tq(p["title"])}</span>'
        status = '<span class="more-status">Coming soon</span>'
    return f"""
        <li>{name}{status}{line}</li>"""


def upcoming(u):
    bf = f'<p class="project-kicker">Built for {esc(u["built_for"])}</p>' if u["built_for"] else '<p class="project-kicker">Portfolio project</p>'
    return f'''
        <article>
          <span class="status">{esc(u["status"])}</span>
          {bf}
          <h4>{esc(u["title"])}</h4>
          <p>{esc(u["desc"])}</p>
        </article>'''

def person_ld():
    us = {"@type": "Country", "name": "United States"}
    skills = ["Web development", "SEO", "AI search optimization", "AI assistants",
              "AI-assisted workflows", "Cloudflare", "American Sign Language interpreting", "Real estate"]
    return {
      "@context": "https://schema.org",
      "@graph": [
        {
          "@type": "Person", "@id": SITE + "#person", "name": "Danny Gong", "url": SITE,
          "jobTitle": "Web Developer and AI Specialist",
          "description": "Web developer and AI specialist, since 2025, who builds custom websites for businesses. Also an ASL interpreter, Texas realtor, and YouTube creator in Austin, Texas.",
          "image": SITE + "assets/img/og-image.png",
          "homeLocation": {"@type": "Place", "address": {"@type": "PostalAddress", "addressLocality": "Austin", "addressRegion": "TX", "addressCountry": "US"}},
          "worksFor": {"@type": "Organization", "name": "New Media Interpreting LLC", "url": NMI_URL},
          "knowsLanguage": ["English", "American Sign Language", "Japanese Sign Language", "International Sign"],
          "knowsAbout": skills,
          "areaServed": us,
          "sameAs": SAME_AS,
          "mainEntityOfPage": SITE,
        },
        {
          "@type": "ProfessionalService", "@id": SITE + "#service", "name": "Danny Gong",
          "url": SITE,
          "description": "Danny Gong builds websites and AI tools for clients across the US, including Texas, Hawaii, and New York.",
          "founder": {"@id": SITE + "#person"},
          "provider": {"@id": SITE + "#person"},
          "areaServed": {"@type": "Country", "name": "United States"},
          "knowsAbout": ["Web development", "SEO", "AI search optimization", "AI assistants"],
          "sameAs": list(SAME_AS),
        },
        {"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": "Danny Gong", "inLanguage": "en-US", "publisher": {"@id": SITE + "#person"}},
      ],
    }

def head(title, desc, canonical, robots="index,follow,max-image-preview:large", extra=""):
    og_img = SITE + "assets/img/og-image.png"
    return f'''<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <meta name="robots" content="{robots}">
  <meta name="author" content="Danny Gong">
  <meta name="theme-color" content="#f5f4f0">
  <meta name="color-scheme" content="light">
  <link rel="canonical" href="{canonical}">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/favicon.ico" sizes="32x32">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Danny Gong">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:locale" content="en_US">
  <meta property="og:image" content="{og_img}">
  <meta property="og:image:type" content="image/png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{esc(OG_ALT)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:site" content="@dannygong">
  <meta name="twitter:creator" content="@dannygong">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(desc)}">
  <meta name="twitter:image" content="{og_img}">
  <meta name="twitter:image:alt" content="{esc(OG_ALT)}">
  <link rel="preload" href="/assets/fonts/inter-tight-var.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/css/style.css?v={ASSET_V}">
{extra}</head>'''

def build_index():
    proofs = "".join(proof_card(p) for p in PROOF_CARDS)
    more = "".join(more_project(p) for p in MORE_PROJECTS)
    faqs = "".join(f'''
          <div><dt>{tq(q)}</dt><dd>{tq(a)}</dd></div>''' for q, a in COMMON_QUESTIONS)
    steps = "".join(f'''
          <li><span class="step-num">{i:02d}</span><h3>{esc(title)}</h3><p>{esc(line)}</p></li>''' for i, (title, line) in enumerate(PROCESS_STEPS, 1))
    services = "".join(f'''
        <li class="svc"><h3>{esc(t)}</h3><p>{tq(d)}</p></li>''' for i, (t, d) in enumerate(SERVICE_CARDS, 1))
    clients = "".join(f"<li>{esc(n)}</li>" for n in CLIENT_NAMES)
    quotes = "".join(f'''
        <figure class="quote"><blockquote>{tq(q)}</blockquote><figcaption>{esc(n)}, {esc(b)}</figcaption></figure>''' for q, n, b in TESTIMONIALS)
    quotes_html = f'<div class="quotes">{quotes}\n      </div>' if TESTIMONIALS else ""
    tiles = "".join(f'''
        <li class="tile"><h3>{esc(t)}</h3><p>{tq(d)}</p></li>''' for t, d in AI_TILES)
    yts = ""
    for y in YOUTUBE:
        stat = f'<p class="yt-stat">{esc(y["stat"])}</p><p class="yt-stat-label">{esc(y["stat_label"])}</p>' if y.get("stat") else ""
        yts += f'''
        <article class="yt-card">
          <p class="yt-handle">{ICONS["youtube"]}<span>{esc(y["handle"])}</span></p>
          {stat}
          <p class="yt-desc">{tq(y["desc"])}</p>
        </article>'''
    roles = "".join(f'''
          <li><h3>{esc(t)}</h3><p>{tq(d)}</p></li>''' for t, d in ABOUT_ROLES)
    service_examples = "".join(f"""
          <li><h3>{esc(region)}</h3><p>{tq(example)}</p></li>""" for region, example in SERVICE_AREA_EXAMPLES)
    ld = json.dumps(person_ld(), ensure_ascii=False, indent=2)
    extra = f'  <script type="application/ld+json">\n{ld}\n  </script>\n'
    return f'''<!DOCTYPE html>
<html lang="en">
{head(TITLE, DESCRIPTION, SITE, extra=extra)}
<body>
<a class="skip-link" href="#main">Skip to main content</a>
{header(home=True)}
<main id="main">

  <section class="hero" aria-labelledby="hero-title">
    <div class="container">
      <div class="hero-copy">
        <p class="eyebrow">{esc(HERO_EYEBROW)}</p>
        <h1 id="hero-title">{esc(HERO_TITLE)}</h1>
        <p class="lede">{tq(HERO_LINE)}</p>
        <div class="cta-row">
          <a class="btn btn-primary" href="#contact" data-topic="Website for my business">Start a project</a>
          <a class="btn btn-secondary" href="#work">See work</a>
        </div>
      </div>
      <div class="mockups" aria-hidden="true">
        <div class="laptop"><div class="laptop-screen"><img src="/assets/img/gracefulpark-1100.webp" srcset="/assets/img/gracefulpark-640.webp 640w, /assets/img/gracefulpark-1100.webp 1100w" sizes="(min-width: 760px) 560px, 80vw" width="1100" height="688" alt="" decoding="async" fetchpriority="high"></div><div class="laptop-base"></div></div>
        <div class="phone phone-a"><img src="/assets/img/kakaako-mobile.webp" width="300" height="615" alt="" decoding="async"></div>
        <div class="phone phone-b"><img src="/assets/img/koaridge-mobile.webp" width="300" height="615" alt="" decoding="async"></div>
      </div>
      <p class="mockup-note">Three recent sites, all live now.</p>
    </div>
  </section>

  <section id="work" class="work" aria-labelledby="work-title">
    <div class="container">
      <div class="section-head">
        <p class="kicker">Work</p>
        <h2 id="work-title">{esc(SERVICES_HEADLINE)}</h2>
        <p class="lead">{tq(SERVICES_INTRO)}</p>
      </div>
      <div class="proof-grid">{proofs}
      </div>
      <div class="clients">
        <p class="clients-title">Sites built for</p>
        <ul class="client-list">{clients}</ul>
      </div>
      {quotes_html}
      <div id="more-projects" class="more">
        <h3 class="more-title">More projects</h3>
        <ul class="more-list">{more}
        </ul>
      </div>
    </div>
  </section>

  <section id="services" class="services" aria-labelledby="services-title">
    <div class="container">
      <div class="section-head">
        <p class="kicker">Services</p>
        <h2 id="services-title">What you get</h2>
        <p class="lead">One person handles the whole site, from the first draft to the day it goes live and after.</p>
      </div>
      <ul class="svc-grid">{services}
      </ul>
      <ol class="process" aria-label="How a project runs">
        {steps}
      </ol>
      <div class="cta-band">
        <p>{tq(SERVICES_CTA_TEXT)}</p>
        <a class="btn btn-light" href="#contact" data-topic="Website for my business">{esc(SERVICES_CTA_BUTTON)}</a>
      </div>
    </div>
  </section>

  <section id="service-area" class="service-area" aria-labelledby="service-area-title">
    <div class="container about-grid">
      <div>
        <p class="kicker">Service area</p>
        <h2 id="service-area-title">Who I work with</h2>
        <p class="lead">{tq(SERVICE_AREA_INTRO)}</p>
      </div>
      <ul class="role-list">{service_examples}
      </ul>
    </div>
  </section>

  <section id="ai" class="ai" aria-labelledby="ai-title">
    <div class="container">
      <div class="section-head">
        <p class="kicker">AI</p>
        <h2 id="ai-title">How I use AI</h2>
        <p class="lead">AI is part of how I build and maintain sites. Assistants handle routine work and report back, and I approve anything that goes live, costs money, or reaches a real person.</p>
      </div>
      <ul class="tile-grid">{tiles}
      </ul>
    </div>
  </section>

  <section id="faq" class="faq-section" aria-labelledby="faq-title">
    <div class="container">
      <div class="section-head">
        <p class="kicker">Questions</p>
        <h2 id="faq-title">Common questions</h2>
      </div>
      <dl class="faq-list">{faqs}
      </dl>
    </div>
  </section>

  <section id="about" class="about" aria-labelledby="about-title">
    <div class="container about-grid">
      <div>
        <p class="kicker">About</p>
        <h2 id="about-title">{tq(ABOUT_TITLE)}</h2>
        <p class="lead">{tq(ABOUT_LEAD)}</p>
      </div>
      <ul class="role-list">{roles}
      </ul>
    </div>
  </section>

  <section id="youtube" class="youtube" aria-labelledby="youtube-title">
    <div class="container">
      <div class="section-head">
        <p class="kicker">Channels</p>
        <h2 id="youtube-title">YouTube</h2>
        <p class="lead">Three channels, each with a different job.</p>
      </div>
      <div class="yt-grid">{yts}
      </div>
    </div>
  </section>

  <section id="contact" class="contact" aria-labelledby="contact-title">
    <div class="container contact-grid">
      <div class="contact-intro">
        <p class="kicker">Contact</p>
        <h2 id="contact-title">Start a project</h2>
        <p class="lead">Tell me about your business and who you want to reach. I’ll reply by email.</p>
        <ul class="contact-points">
          <li>Based in Austin, Texas</li>
          <li>Clients in Texas, New York and Hawaiʻi</li>
        </ul>
      </div>
      {contact_form()}
    </div>
  </section>

</main>
{footer(home=True)}
<script src="/assets/js/nav.js?v={ASSET_V}" defer></script>
</body>
</html>
'''

def build_404():
    return f'''<!DOCTYPE html>
<html lang="en">
{head("Page not found | Danny Gong", "This page could not be found.", SITE + "404.html", robots="noindex,follow")}
<body>
<a class="skip-link" href="#main">Skip to main content</a>
{header(home=False)}
<main id="main">
  <section class="notfound" aria-labelledby="nf-title">
    <div class="container">
      <p class="eyebrow">Error 404</p>
      <h1 id="nf-title">Page not found</h1>
      <p class="lede">That page doesn’t exist or may have moved. You can head back to the homepage, or send me a note if you were looking for something specific.</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="/">Back to the homepage</a>
        <a class="btn btn-secondary" href="/#contact">Contact Danny</a>
      </div>
    </div>
  </section>
</main>
{footer(home=False)}
<script src="/assets/js/nav.js?v={ASSET_V}" defer></script>
</body>
</html>
'''

def minify_css(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};,>])\s*", r"\1", css)
    css = re.sub(r":\s+", ":", css)
    css = css.replace(";}", "}")
    return css.strip() + "\n"

PRIVACY_EMAIL = "dannygong@dannygong.com"

def legal_page(slug, title, desc, body):
    return f'''<!DOCTYPE html>
<html lang="en">
{head(title, desc, SITE + slug + "/")}
<body>
<a class="skip-link" href="#main">Skip to main content</a>
{header(home=False)}
<main id="main">
  <section class="legal" aria-labelledby="legal-title">
    <div class="container legal-body">
      <p class="eyebrow">Last updated December 15, 2026</p>
{body}
    </div>
  </section>
</main>
{footer(home=False)}
<script src="/assets/js/nav.js?v={ASSET_V}" defer></script>
</body>
</html>
'''

def build_privacy():
    m = f'<a href="mailto:{PRIVACY_EMAIL}">{PRIVACY_EMAIL}</a>'
    body = f'''      <h1 id="legal-title">Privacy</h1>
      <p class="lede">This page explains what dannygong.com collects and how it is used.</p>

      <h2>Contact form</h2>
      <p>If you use the contact form, it asks for your name and email address. Your phone number, business website and message are optional. The form also sends the topic of your inquiry, if you picked one, and the page you sent it from.</p>
      <p>When you send the form, your message is stored in a database on Cloudflare and emailed to me so I can reply. The database record also includes the date and time, your browser’s user agent string, and a scrambled (hashed) form of your IP address. The hashed IP address is used to limit how often the form can be sent, to reduce spam.</p>

      <h2>Spam protection</h2>
      <p>The contact form uses Cloudflare Turnstile to tell people apart from automated spam. Turnstile is loaded from Cloudflare when you use the form.</p>

      <h2>Analytics and logs</h2>
      <p>This site does not run its own analytics scripts and does not set its own cookies. The site is hosted on Cloudflare, which keeps standard server logs of requests, such as the page requested, the time, and technical details of the connection.</p>

      <h2>No selling of data</h2>
      <p>I do not sell your information.</p>

      <h2>Deletion requests</h2>
      <p>To ask for your contact form information to be deleted, or to ask what is stored about you, email {m}.</p>'''
    return legal_page("privacy", "Privacy | Danny Gong", "How dannygong.com handles information sent through the contact form.", body)

def build_terms():
    m = f'<a href="mailto:{PRIVACY_EMAIL}">{PRIVACY_EMAIL}</a>'
    body = f'''      <h1 id="legal-title">Terms</h1>
      <p class="lede">These terms apply to your use of dannygong.com.</p>

      <h2>Informational content</h2>
      <p>This website is a portfolio. Its content describes my work and services and is provided for general information only.</p>

      <h2>No guarantee or warranty</h2>
      <p>The site is provided as is, without warranties of any kind. I do not guarantee that the site will always be available or free of errors, or that any result described here will apply to your project.</p>

      <h2>Linked client sites</h2>
      <p>This site links to websites I built for clients and to other websites. Those sites belong to their owners, and I am not responsible for their content.</p>

      <h2>Contact</h2>
      <p>Questions about these terms can be sent to {m} or through the <a href="/#contact">contact form</a>.</p>'''
    return legal_page("terms", "Terms | Danny Gong", "Terms for using dannygong.com.", body)

def build_misc():
    (OUT / "assets/css").mkdir(parents=True, exist_ok=True)
    (OUT / "assets/css/style.css").write_text(minify_css((SRC / "style.src.css").read_text()), encoding="utf-8")
    key_file = indexnow_key_file()
    shutil.copyfile(key_file, OUT / key_file.name)
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
    (OUT / "sitemap.xml").write_text(f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>{SITE}</loc>
    <lastmod>2027-01-01</lastmod>
    <changefreq>monthly</changefreq>
    <priority>1.0</priority>
  </url>
  <url>
    <loc>{SITE}privacy/</loc>
    <lastmod>2026-12-15</lastmod>
  </url>
  <url>
    <loc>{SITE}terms/</loc>
    <lastmod>2026-12-15</lastmod>
  </url>
</urlset>
''')
    lines = ["# Danny Gong", "",
             "> Web developer and AI specialist in Austin, Texas, since 2025. Builds custom, fast, SEO-ready websites for businesses. Also an ASL interpreter (owner of New Media Interpreting LLC), Texas realtor, and YouTube creator.", "",
             "## Contact", "- Contact form: " + SITE + "#contact", f"- LinkedIn: {LINKEDIN}", "",
             "## Service", "- Websites for businesses: custom design and build on Cloudflare Pages and Workers, fast pages, SEO, lead capture, multilingual sites, and AI-assisted workflows with human approval.", "- Service area: US-wide. Danny Gong builds websites and AI tools for clients across the United States, including Texas, Hawaii, and New York.", "",
             "## Work (built for clients and portfolio projects)"]
    for p in PROJECTS:
        lines.append(f"- [{p['title']}]({p['url']}): {p['desc']}")
    lines += ["", "## Channels"]
    for y in YOUTUBE:
        lines.append(f"- [{y['handle']}]({y['url']}): {y['desc']}")
    lines += ["", "## Elsewhere", f"- New Media Interpreting: {NMI_URL}"]
    lines += [f"- {s[2]}: {s[3]}" for s in SOCIALS if s[0] in ("x", "tiktok", "facebook", "instagram", "linkedin")]
    (OUT / "llms.txt").write_text("\n".join(lines) + "\n")
    (OUT / "_headers").write_text("""/*
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=()
  Content-Security-Policy: default-src 'self'; img-src 'self' data:; style-src 'self'; font-src 'self'; script-src 'self' https://challenges.cloudflare.com; frame-src https://challenges.cloudflare.com; connect-src 'self' https://challenges.cloudflare.com; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'

/assets/fonts/*
  Cache-Control: public, max-age=31536000, immutable

/assets/img/*
  Cache-Control: public, max-age=604800

/assets/css/*
  Cache-Control: public, max-age=86400
""")
    with (OUT / "_headers").open("a", encoding="utf-8") as headers:
        headers.write(f"\n/{key_file.name}\n  Content-Type: text/plain; charset=utf-8\n")


def indexnow_key_file():
    sources = [p for p in SRC.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem)]
    if len(sources) != 1:
        raise SystemExit("Expected exactly one IndexNow key file in scripts/src/")
    source = sources[0]
    if source.read_bytes() != source.stem.encode("utf-8"):
        raise SystemExit("The IndexNow key file must contain only its filename key")
    return source


def stage_deploy(destination):
    """Copy only public site files into a new or empty upload directory."""
    dest = Path(destination).resolve()
    if dest == ROOT or ROOT in dest.parents or dest in ROOT.parents:
        raise SystemExit("Choose a staging directory outside the repository")
    if dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
        raise SystemExit("The staging directory must be new or empty")

    files = [
        "index.html", "404.html", "privacy/index.html", "terms/index.html",
        "_headers", "apple-touch-icon.png", "favicon.ico", "favicon.svg",
        "llms.txt", "robots.txt", "sitemap.xml", "_worker.js",
        indexnow_key_file().name,
    ]
    tracked = subprocess.check_output(["git", "ls-files", "-z", "--", "assets"], cwd=ROOT).decode("utf-8").split("\0")
    for path in sorted(ROOT / name for name in tracked if name):
        rel = path.relative_to(ROOT)
        if path.is_symlink():
            raise SystemExit(f"Refusing to stage a symbolic link: {rel}")
        if not path.is_file():
            continue
        if any(part.startswith(".") or part == "docs" for part in rel.parts):
            continue
        if path.suffix.lower() in (".md", ".pyc"):
            continue
        files.append(rel.as_posix())

    for name in files:
        source = OUT / name
        if source.is_symlink() or not source.is_file():
            raise SystemExit(f"Missing deployment file: {name}. Build the worker first with scripts/build_worker.sh.")
    for name in files:
        target = dest / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(OUT / name, target)
    print(f"staged {len(files)} public files in {dest}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", metavar="DIR", help="also copy only public site files to a new or empty upload directory")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "index.html").write_text(build_index(), encoding="utf-8")
    (OUT / "404.html").write_text(build_404(), encoding="utf-8")
    for slug, fn in (("privacy", build_privacy), ("terms", build_terms)):
        (OUT / slug).mkdir(exist_ok=True)
        (OUT / slug / "index.html").write_text(fn(), encoding="utf-8")
    build_misc()
    print("updated index.html, 404.html, privacy/index.html, terms/index.html, assets/css/style.css, _headers, robots.txt, sitemap.xml, llms.txt and " + indexnow_key_file().name)
    if args.stage:
        stage_deploy(args.stage)

if __name__ == "__main__":
    main()
