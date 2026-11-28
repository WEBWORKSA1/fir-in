#!/usr/bin/env python3
"""FiR.in static site generator.

Reads content from src/ (guides, tools, pages, data), wraps each page in the
shared layout and writes static HTML into the repo root so GitHub Pages can
serve it straight from the main branch. Every link is relative, so the site
works on <user>.github.io/<repo>/ and on the custom domain.

Run:  python3 scripts/build.py
"""
import datetime
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

import data  # noqa: E402
import guides as G  # noqa: E402
import pages as P  # noqa: E402
import tools as T  # noqa: E402

SITE = "https://fir.in"
BRAND = "FiR.in"
REVIEWED = "2026-11-28"
REVIEWED_H = "28 November 2026"
VER = datetime.date.today().strftime("%Y%m%d")
ADSENSE = ('<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js'
           '?client=ca-pub-6620975821265271" crossorigin="anonymous"></script>')
TOP_TEXT = "Contact, if you are interested in this website/domain name/Sponsorship/Advertisement/Partnership"
TOP_LINK = "https://web.works/contact"
FONTS = ("https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900"
         "&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600"
         "&family=IBM+Plex+Sans+Devanagari:wght@400;600&display=swap")

NAV = [("guides/", "Guides", "guides"), ("tools/", "Tools", "tools"), ("states/", "State portals", "states"),
       ("helplines/", "Helplines", "helplines"), ("updates/", "Updates", "updates")]

PAGES = []
NOINDEX = ("updates/", "videos/", "search/")


def esc(s):
    return html.escape(s, quote=True)


def add(path, title, desc, body, h1=None, lede=None, crumbs=None, nav=None, schema=None,
        scripts=("site",), kind="page", priority="0.6", head_extra="", page_head=True):
    PAGES.append(dict(path=path, title=title, desc=desc, body=body, h1=h1, lede=lede, crumbs=crumbs or [],
                      nav=nav, schema=schema or [], scripts=scripts, kind=kind, priority=priority,
                      head_extra=head_extra, page_head=page_head))


def rel_root(path):
    depth = path.count("/")
    return "../" * depth


def crumbs_html(crumbs, title):
    if not crumbs:
        return ""
    items = ['<li><a href="{R}">Home</a></li>']
    for href, label in crumbs:
        items.append(f'<li><a href="{{R}}{href}">{esc(label)}</a></li>')
    items.append(f'<li aria-current="page">{esc(title)}</li>')
    return f'<nav class="crumbs wrap" aria-label="Breadcrumb"><ol>{"".join(items)}</ol></nav>'


def breadcrumb_ld(crumbs, title, path):
    els = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}]
    for i, (href, label) in enumerate(crumbs, start=2):
        els.append({"@type": "ListItem", "position": i, "name": label, "item": f"{SITE}/{href}"})
    els.append({"@type": "ListItem", "position": len(els) + 1, "name": title, "item": f"{SITE}/{path}"})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": els}


def header(nav_key):
    links = "".join(
        f'<a href="{{R}}{h}"{" aria-current=\"page\"" if k == nav_key else ""}>{t}</a>' for h, t, k in NAV)
    return f"""<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><a href="{TOP_LINK}" rel="noopener" target="_blank">{TOP_TEXT}</a></div>
<header class="site-head"><div class="wrap">
 <a class="brand" href="{{R}}" aria-label="FiR.in home"><b>FiR</b><span>.in</span></a>
 <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
 <nav class="nav" id="nav" aria-label="Main">{links}<a href="{{R}}get-help/" class="nav-help-mobile">Get help</a></nav>
 <form class="head-search" action="{{R}}search/" role="search"><label class="visually-hidden" for="hs">Search</label><input id="hs" name="q" type="search" placeholder="Search guides"></form>
 <a class="btn btn--help" href="{{R}}get-help/">Get help</a>
</div></header>
<div class="indep"><div class="wrap">Independent guide, not a government or police website. Emergency: <a href="tel:112">112</a>. Cyber fraud: <a href="tel:1930">1930</a>.</div></div>"""


def footer():
    gl = "".join(f'<li><a href="{{R}}guides/{g["slug"]}/">{esc(g["short"])}</a></li>' for g in G.GUIDES[:8])
    tl = "".join(f'<li><a href="{{R}}tools/{s}/">{esc(t)}</a></li>' for s, t, _, _ in P.TOOLS)
    return f"""<footer class="site-foot"><div class="wrap">
 <div class="foot-grid">
  <div>
   <a class="brand" href="{{R}}"><b>FiR</b><span>.in</span></a>
   <p style="margin-top:.75rem">File it right. Plain-language help for First Information Reports in India.</p>
   <form class="foot-news form" data-fs="Newsletter" novalidate>
    <label class="visually-hidden" for="nl">Email for safety alerts</label>
    <input id="nl" name="email" type="email" placeholder="Email for safety alerts" required autocomplete="email">
    {P.hp()}<button class="btn btn--small" type="submit">Subscribe</button>
    <input type="hidden" name="form" value="Newsletter">
   </form>
   <p class="form-status" role="status" aria-live="polite" style="margin-top:.5rem"></p>
   <div class="foot-lines"><a href="tel:112">112 Emergency</a><a href="tel:1930">1930 Cyber fraud</a><a href="tel:181">181 Women</a><a href="tel:1098">1098 Child</a></div>
  </div>
  <div><h2>Guides</h2><ul>{gl}<li><a href="{{R}}guides/">All guides</a></li></ul></div>
  <div><h2>Tools</h2><ul>{tl}</ul></div>
  <div><h2>FiR.in</h2><ul>
   <li><a href="{{R}}get-help/">Get help</a></li><li><a href="{{R}}partners/">Partner or advertise</a></li>
   <li><a href="{{R}}donate/">Donate</a></li><li><a href="{{R}}contests/">Contests</a></li><li><a href="{{R}}careers/">Careers</a></li>
   <li><a href="{{R}}about/">About</a></li><li><a href="{{R}}editorial-policy/">Editorial policy</a></li><li><a href="{{R}}contact/">Contact</a></li>
   <li><a href="{{R}}faq/">FAQ</a></li><li><a href="{{R}}glossary/">Glossary</a></li><li><a href="{{R}}videos/">Videos</a></li>
  </ul></div>
 </div>
 <div class="foot-legal">
  <p style="margin:0">FiR.in is an independent information website. It is not run by, affiliated with or endorsed by any police force, government ministry, court, NCRB, I4C or CCTNS, and it cannot register FIRs. Content is general information, not legal advice.</p>
  <p style="margin:0"><a href="{{R}}privacy/">Privacy</a> &nbsp; <a href="{{R}}terms/">Terms</a> &nbsp; <a href="{{R}}disclaimer/">Disclaimer</a> &nbsp; <a href="{{R}}trademark/">Trademark and copyright</a> &nbsp; <a href="{{R}}sitemap.xml">Sitemap</a></p>
  <p style="margin:0">© 2026 FiR.in. "FIR" is used descriptively for First Information Report; all third-party names belong to their owners.</p>
 </div>
</div></footer>
<div class="dock"><a class="btn btn--small" href="{{R}}get-help/">Get help with my case</a><a class="btn btn--small btn--stamp" href="tel:1930">Call 1930</a></div>"""


def render(p):
    R = rel_root(p["path"])
    canonical = f"{SITE}/{p['path']}"
    title = p["title"] if p["path"] == "" else f"{p['title']} | {BRAND}"
    ld = list(p["schema"])
    if p["crumbs"] or p["path"]:
        if p["kind"] != "home" and p["path"] != "404.html":
            ld.append(breadcrumb_ld(p["crumbs"], p["h1"] or p["title"], p["path"]))
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    head_ph = ""
    if p["page_head"]:
        lede = f'<p class="lede">{p["lede"]}</p>' if p["lede"] else ""
        head_ph = f'{crumbs_html(p["crumbs"], p["h1"] or p["title"])}<div class="wrap page-head"><h1>{esc(p["h1"] or p["title"])}</h1>{lede}</div>'
    scripts = "".join(f'<script src="{{R}}assets/js/{s}.js?v={VER}" defer></script>' for s in p["scripts"])
    robots = "noindex" if p["path"] == "404.html" else ("noindex,follow" if p["path"] in NOINDEX else "index,follow,max-image-preview:large")
    base = ""
    if p["path"] == "404.html":
        base = ("<script>document.write('<base href=\"'+(location.hostname.endsWith('github.io')?"
                "'/'+location.pathname.split('/')[1]+'/':'/')+'\">')</script>")
    out = f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
{base}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(p['desc'])}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="{robots}">
<meta property="og:type" content="{'article' if p['kind'] == 'guide' else 'website'}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(p['h1'] or p['title'])}">
<meta property="og:description" content="{esc(p['desc'])}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/assets/img/og.png">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1A2233">
<link rel="icon" href="{{R}}assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{{R}}assets/img/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="{{R}}assets/css/site.css?v={VER}">
{ADSENSE}
{p['head_extra']}{ld_html}
</head>
<body data-root="{{R}}">
{header(p['nav'])}
<main id="main">
{head_ph}
{p['body']}
</main>
{footer()}
{scripts}
</body>
</html>
"""
    return out.replace("{R}", R if p["path"] != "404.html" else "")


def write(path, content):
    full = os.path.join(ROOT, path if path.endswith(".html") else os.path.join(path, "index.html"))
    os.makedirs(os.path.dirname(full) or ROOT, exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


def toc_from(body):
    return re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)


def guide_body(g):
    toc = toc_from(g["body"])
    toc_html = "".join(f'<li><a href="#{i}">{re.sub("<.*?>", "", t)}</a></li>' for i, t in toc)
    tk = "".join(f"<li>{esc(t)}</li>" for t in g["takeaways"])
    src = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{esc(n)}</a></li>' for n, u in g["sources"])
    bymap = {x["slug"]: x for x in G.GUIDES}
    rel = "".join(f'<li><a href="{{R}}guides/{s}/">{esc(bymap[s]["title"])}</a></li>' for s in g["related"] if s in bymap)
    need = g["need"]
    return f"""
<div class="wrap article">
 <div class="body">
  <p class="meta"><span>Reviewed {REVIEWED_H}</span><span>{g['mins']} min read</span><span>{esc(g['cat'])}</span></p>
  <section class="takeaways" aria-labelledby="tk"><h2 id="tk">In short</h2><ul>{tk}</ul></section>
  {g['body']}
  <div class="callout" style="margin-top:var(--sp-6)"><p><strong>Want help with this?</strong> Tell us what happened and we call you back with your options, free.</p><p><a class="btn" href="{{R}}get-help/?need={need}">Request a callback</a></p></div>
  <section class="sources" aria-labelledby="src-h"><h2 id="src-h">Sources</h2><ul>{src}</ul></section>
  <section class="sources" aria-labelledby="rel-h"><h2 id="rel-h">Related guides</h2><ul class="related">{rel}</ul></section>
  <p class="disclaim">General information, not legal advice. FiR.in is independent and not a government or police website. Laws and portals change; check official sources and consult an advocate or your District Legal Services Authority for your case.</p>
 </div>
 <aside class="rail"><div class="rail-inner">
  <nav class="toc" aria-label="On this page"><h2>On this page</h2><ol>{toc_html}</ol></nav>
  <div class="panel mini-cta"><h2>Talk it through</h2><p>Free callback, in your language. We connect you to legal aid or one suitable partner.</p><a class="btn btn--small" href="{{R}}get-help/?need={need}">Get help</a></div>
  <div class="panel mini-cta"><h2>Emergency</h2><p><a href="tel:112"><strong>112</strong></a> danger now<br><a href="tel:1930"><strong>1930</strong></a> money lost online</p></div>
 </div></aside>
</div>"""


ORG = {"@context": "https://schema.org", "@type": "Organization", "name": BRAND, "url": SITE + "/",
       "logo": SITE + "/assets/img/icon-512.png",
       "description": "Independent plain-language guide to First Information Reports (FIRs) in India."}


def build():
    # home
    add("", "FiR.in: How to file an FIR in India, step by step, with free tools",
        "File an FIR in India the right way: Zero FIR, e-FIR, your free copy, what to do if police refuse, cyber fraud first steps, state police portals and free FIR draft tools.",
        P.home(G.GUIDES, []), kind="home", priority="1.0", page_head=False,
        schema=[ORG, {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": SITE + "/",
                      "inLanguage": "en-IN",
                      "potentialAction": {"@type": "SearchAction", "target": SITE + "/search/?q={query}",
                                          "query-input": "required name=query"}},
                {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in data.FAQS[:6]]}])

    # guides
    add("guides/", "FIR guides: filing, Zero FIR, e-FIR, refusals and rights",
        "Plain-language guides to FIRs in India under the BNSS: how to file, Zero FIR, e-FIR, police refusal, FIR copy and status, cyber fraud, women's safety and rights at arrest.",
        P.guides_hub(G.GUIDES), h1="Guides", lede="Everything about the First Information Report, in the order you need it.",
        crumbs=[], nav="guides", priority="0.9")
    for g in G.GUIDES:
        art = {"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["desc"],
               "datePublished": REVIEWED, "dateModified": REVIEWED, "inLanguage": "en-IN",
               "author": {"@type": "Organization", "name": BRAND, "url": SITE + "/"},
               "publisher": {"@type": "Organization", "name": BRAND, "logo": {"@type": "ImageObject", "url": SITE + "/assets/img/icon-512.png"}},
               "mainEntityOfPage": f"{SITE}/guides/{g['slug']}/", "image": SITE + "/assets/img/og.png"}
        add(f"guides/{g['slug']}/", g["title"], g["desc"], guide_body(g), h1=g["title"], lede=None,
            crumbs=[("guides/", "Guides")], nav="guides", schema=[art], kind="guide", priority="0.8")

    # tools
    add("tools/", "Free FIR tools: draft builder, section finder, deadlines and more",
        "Free FIR tools for India: FIR draft builder, complaint route finder, IPC to BNS section finder, deadline calculator, refusal letters, cyber fraud checklist and incident timeline.",
        P.tools_hub(), h1="Free tools", lede="They run in your browser. Nothing you type is sent anywhere unless you choose to ask for help.",
        nav="tools", priority="0.9")
    for slug, meta in T.TOOL_META.items():
        app = {"@context": "https://schema.org", "@type": "WebApplication", "name": meta["h1"], "url": f"{SITE}/tools/{slug}/",
               "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "description": meta["desc"],
               "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}}
        add(f"tools/{slug}/", meta["title"], meta["desc"], T.BODIES[slug](), h1=meta["h1"], lede=meta["lede"],
            crumbs=[("tools/", "Tools")], nav="tools", schema=[app], scripts=("site", "tools"), kind="tool", priority="0.85")

    # directory, helplines, feeds
    add("states/", "State police e-FIR portals and citizen services: all 36 states and UTs",
        "Official police websites and online FIR, e-FIR and citizen-service portals for every Indian state and union territory, with what each offers. Links checked weekly.",
        P.states_page(), h1="State police portals", lede="Official websites and online services for all 36 states and union territories.",
        nav="states", priority="0.9")
    add("helplines/", "Police, cyber fraud, women and child helpline numbers in India",
        "Emergency 112, cyber fraud 1930, women 181, child 1098, legal aid 15100, Elder Line 14567 and other national helplines in India, with when to use each.",
        P.helplines_page(), h1="Helplines", lede="National numbers that work across India, and when to use each.", nav="helplines", priority="0.8")
    add("updates/", "Latest news on FIRs, police, new criminal laws and cyber fraud",
        "Automatically updated headlines on FIR registration, Zero FIR, e-FIR, the BNSS, court rulings and cyber fraud alerts in India.",
        P.updates_page(), h1="Updates", lede="Headlines on FIRs, policing, the new criminal laws and scams, refreshed every six hours.", nav="updates", priority="0.7")
    add("videos/", "Videos: cyber safety and legal explainers",
        "Latest cyber-safety and legal-awareness videos from official and legal-news YouTube channels, refreshed automatically.",
        P.videos_page(), h1="Videos", lede="Cyber-safety and legal explainers from official and legal-news channels.", nav="updates", priority="0.6")
    add("faq/", "FIR FAQ: 30 common questions answered",
        "Answers to 30 common questions about FIRs in India: fees, refusals, Zero FIR, e-FIR, copies, status, NCR, false FIRs, arrests and legal aid.",
        P.faq_page(), h1="Frequently asked questions", lede="Short answers, with the section of law behind each.", priority="0.8",
        schema=[{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in data.FAQS]}])
    add("glossary/", "Glossary of FIR and criminal law terms",
        "Plain-language meanings of FIR, cognizable, NCR, Zero FIR, e-FIR, BNS, BNSS, chargesheet, closure report, anticipatory bail and more.",
        P.glossary_page(), h1="Glossary", lede="Forty terms you will meet on an FIR, in court papers and on police portals.", priority="0.6")

    # lead gen and monetisation
    add("get-help/", "Get help with an FIR, police refusal or cyber fraud",
        "Request a free callback about an FIR, police refusal, cyber fraud, an FIR against you or a stuck case. We connect you to free legal aid or one suitable partner.",
        P.get_help_page(), h1="Get help with your case", lede="Free callback in your language. Three short steps.", priority="0.9")
    add("partners/", "Partner or advertise with FiR.in",
        "Reach people at the moment they need security, insurance, verification or legal services. Sponsored guides, category lead partnerships, contests and campaigns.",
        P.partners_page(), h1="Partner or advertise", lede="Reach people when they need to act, with placements that are labelled and useful.", priority="0.6")
    add("donate/", "Support FiR.in", "Donate to keep FiR.in free, accurate and available in Indian languages: operations, promotion, hiring talent, contests and prizes.",
        P.donate_page(), h1="Support FiR.in", lede=None, scripts=("site", "tools"), priority="0.5")
    add("contests/", "Know Your FIR contests: quiz, video, poster and essay",
        "Free, skill-based contests on FIR rights and cyber safety with prizes: quiz championship, 60-second video, poster and essay contests. Practice quiz included.",
        P.contests_page(), h1="Know Your FIR contests", lede="Learn your rights, explain them well, win prizes.", scripts=("site", "tools"), priority="0.6")
    add("careers/", "Careers at FiR.in", "Work with FiR.in: legal content writers, regional-language translators, video creators, help-desk coordinators, partnerships and campus ambassadors.",
        P.careers_page(), h1="Careers", lede="Help millions of people use their rights. Remote, flexible roles.", priority="0.5")

    # about and legal
    add("about/", "About FiR.in", "FiR.in is an independent, plain-language guide to First Information Reports in India. What we do, what we don't and how we are funded.",
        P.legal_page("about"), h1="About FiR.in", priority="0.5")
    add("editorial-policy/", "Editorial policy", "How FiR.in researches, writes, updates and corrects its guides, and how it keeps sponsors separate from content.",
        P.legal_page("editorial-policy"), h1="Editorial policy", priority="0.4")
    add("contact/", "Contact FiR.in", "Send feedback, corrections, media or general questions to FiR.in. Not an emergency line: call 112 or 1930.",
        P.contact_page(), h1="Contact", priority="0.5")
    add("privacy/", "Privacy policy", "How FiR.in handles data: browser-only tools, form delivery, Google AdSense cookies, YouTube embeds and your rights under the DPDP Act, 2023.",
        P.legal_page("privacy"), h1="Privacy policy", priority="0.3")
    add("terms/", "Terms of use", "Terms for using FiR.in, its tools, contests and partner connections.", P.legal_page("terms"), h1="Terms of use", priority="0.3")
    add("disclaimer/", "Disclaimer", "FiR.in is not a government or police website and does not give legal advice.", P.legal_page("disclaimer"), h1="Disclaimer", priority="0.3")
    add("trademark/", "Trademark and copyright disclosure", "FiR.in uses 'FIR' descriptively for First Information Report. No affiliation with police, government or any work titled F.I.R. Copyright notice.",
        P.legal_page("trademark"), h1="Trademark and copyright disclosure", priority="0.3")
    add("search/", "Search", "Search FiR.in guides, tools and pages.", P.search_page(), h1="Search", priority="0.2")
    add("404.html", "Page not found", "This page does not exist.",
        '<div class="wrap prose" style="padding-bottom:var(--sp-8)"><p>Try the <a href="">homepage</a>, the <a href="guides/">guides</a> or <a href="search/">search</a>. In an emergency call <a href="tel:112">112</a>.</p></div>',
        h1="Page not found", lede="The page may have moved.", priority="0")

    for p in PAGES:
        write(p["path"] or "", render(p))

    # search index
    idx = []
    for p in PAGES:
        if p["path"] in ("404.html", "search/"):
            continue
        text = re.sub(r"<[^>]+>", " ", p["body"])
        text = re.sub(r"\{R\}", "", text)
        text = re.sub(r"\s+", " ", text)
        idx.append({"t": p["h1"] or p["title"], "d": p["desc"], "u": p["path"], "x": text[:1800].lower()})
    for t, d in data.GLOSSARY:
        idx.append({"t": t, "d": d, "u": "glossary/", "x": (t + " " + d).lower()})
    with open(os.path.join(ROOT, "data", "search.json"), "w", encoding="utf-8") as f:
        json.dump(idx, f, ensure_ascii=False, separators=(",", ":"))

    # sitemap
    urls = []
    for p in PAGES:
        if p["path"] == "404.html" or p["path"] in NOINDEX:
            continue
        urls.append(f"  <url><loc>{SITE}/{p['path']}</loc><lastmod>{REVIEWED}</lastmod><priority>{p['priority']}</priority></url>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n")

    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    with open(os.path.join(ROOT, "ads.txt"), "w") as f:
        f.write("google.com, pub-6620975821265271, DIRECT, f08c47fec0942fa0\n")
    open(os.path.join(ROOT, ".nojekyll"), "w").close()
    print(f"Built {len(PAGES)} pages")


if __name__ == "__main__":
    build()
