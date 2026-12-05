"""Static page bodies. {R} = relative root. Built by scripts/build.py."""
import html as _h

from data import STATES, HELPLINES, FAQS, GLOSSARY, QUIZ

ICON = {
 "draft": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M7 3h13l5 5v21H7z"/><path d="M20 3v5h5M11 13h10M11 18h10M11 23h6"/></svg>',
 "route": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M16 3v26M16 7h9l3 3-3 3h-9M16 16H7l-3 3 3 3h9"/></svg>',
 "book": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M5 5h9a3 3 0 0 1 3 3v19a3 3 0 0 0-3-3H5zM27 5h-7a3 3 0 0 0-3 3v19a3 3 0 0 1 3-3h7z"/></svg>',
 "clock": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="4" y="6" width="24" height="22" rx="2"/><path d="M4 12h24M10 3v6M22 3v6M16 16v5l3 2"/></svg>',
 "letter": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="7" width="26" height="18" rx="2"/><path d="m4 8 12 9 12-9"/></svg>',
 "shield": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M16 3 5 7v8c0 7 5 12 11 14 6-2 11-7 11-14V7z"/><path d="m11 16 4 4 7-8"/></svg>',
 "timeline": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M8 4v24"/><circle cx="8" cy="8" r="2.5"/><circle cx="8" cy="16" r="2.5"/><circle cx="8" cy="24" r="2.5"/><path d="M14 8h13M14 16h13M14 24h9"/></svg>',
}

TOOLS = [
 ("fir-draft-builder", "FIR draft builder", "Answer guided questions and print a complete, well-structured complaint for the police station.", "draft"),
 ("which-route", "Which route? Complaint finder", "Tell us what happened; get the right channel, helpline and official link.", "route"),
 ("section-finder", "IPC to BNS section finder", "Search common offences by old or new section; see cognizable and bailable status.", "book"),
 ("deadline-calculator", "Deadline calculator", "e-FIR signature, preliminary enquiry, 90-day update, limitation and bank-reporting windows.", "clock"),
 ("refusal-letter", "Refusal letter generator", "Police refused your FIR? Generate the letter to the SP and an outline for the magistrate.", "letter"),
 ("cyber-fraud-checklist", "Cyber fraud checklist", "Golden-hour timer, step checklist and a transaction log formatted for the portal.", "shield"),
 ("incident-timeline", "Incident timeline", "Log events as they happen, privately in your browser, and export a dated record.", "timeline"),
]


def esc(s):
    return _h.escape(s, quote=True)


def state_options(selected=""):
    out = ['<option value="">Select</option>']
    for s in STATES:
        out.append(f'<option{" selected" if s["name"] == selected else ""}>{esc(s["name"])}</option>')
    return "".join(out)


LANGS = ["English", "Hindi", "Bengali", "Marathi", "Telugu", "Tamil", "Gujarati", "Kannada", "Malayalam", "Odia", "Punjabi", "Assamese", "Urdu"]


def lang_options():
    return '<option value="">Select</option>' + "".join(f"<option>{l}</option>" for l in LANGS)


def hp():
    return '<div class="hp" aria-hidden="true"><label>Leave this empty<input type="text" name="_honey" tabindex="-1" autocomplete="off"></label></div>'


def status():
    return '<p class="form-status" role="status" aria-live="polite"></p><noscript><p class="noscript">This form needs JavaScript to send.</p></noscript>'


def consent(text=None):
    text = text or ("I agree that FiR.in may contact me about this request and, if I need it, share it with one "
                    "suitable partner (such as free legal aid, a legal-services firm, an insurer or a security installer). "
                    "FiR.in is not a law firm or a government body. See the <a href=\"{R}privacy/\">privacy policy</a>.")
    return f'<label class="consent"><input type="checkbox" name="consent" value="yes" required> <span>{text}</span></label>'


NEEDS = [
 ("refused", "Police won't register my FIR"),
 ("cyber", "I lost money to online fraud"),
 ("against", "An FIR has been filed against me"),
 ("draft", "Help writing my complaint or FIR"),
 ("status", "My case is stuck after the FIR"),
 ("women", "Safety of a woman or child"),
 ("theft", "Theft or burglary: security and insurance"),
 ("documents", "Lost documents or phone"),
 ("accident", "Road accident claim"),
 ("business", "Business: verification, POSH or staff training"),
]


def need_choices(name="need"):
    return "".join(
        f'<label class="choice"><input type="radio" name="{name}" value="{v}" required><span>{esc(t)}</span></label>' for v, t in NEEDS)


def need_options():
    return '<option value="">Select</option>' + "".join(f'<option value="{v}">{esc(t)}</option>' for v, t in NEEDS)


# --------------------------------------------------------------------------- lead forms
def lead_form_full():
    return f"""
<form class="form" data-fs="Help request" data-steps novalidate id="lead-form">
<ol class="stepper" aria-label="Form progress"><li class="is-on">1. Your need</li><li>2. Details</li><li>3. Contact</li></ol>
<fieldset class="step" data-step="1">
  <legend class="label">What do you need help with?</legend>
  <div class="choices" style="margin-top:.6rem">{need_choices()}</div>
  <div class="step-nav"><span class="small muted">Takes about a minute. Free for you.</span><button type="button" class="btn" data-next>Continue</button></div>
</fieldset>
<fieldset class="step" data-step="2" hidden>
  <legend class="visually-hidden">Details</legend>
  <div class="row">
    <div class="field"><label for="l-state">State or UT</label><select id="l-state" name="state" required>{state_options()}</select></div>
    <div class="field"><label for="l-city">City or district</label><input id="l-city" name="city" type="text" autocomplete="address-level2" required></div>
  </div>
  <div class="row">
    <div class="field"><label for="l-when">When did it happen?</label><select id="l-when" name="when" required><option value="">Select</option><option>Today</option><option>In the last 7 days</option><option>In the last month</option><option>Earlier</option><option>Not applicable</option></select></div>
    <div class="field"><label for="l-fir">FIR status</label><select id="l-fir" name="fir_status" required><option value="">Select</option><option>Not filed yet</option><option>FIR filed</option><option>Police refused</option><option>Filed against me</option><option>Online complaint only</option><option>Not sure</option></select></div>
  </div>
  <div class="row">
    <div class="field"><label for="l-amt">Money involved <span class="hint">(optional)</span></label><select id="l-amt" name="amount"><option value="">Select</option><option>None</option><option>Under ₹10,000</option><option>₹10,000 to ₹1 lakh</option><option>₹1 lakh to ₹10 lakh</option><option>Above ₹10 lakh</option></select></div>
    <div class="field"><label for="l-lang">Preferred language</label><select id="l-lang" name="language" required>{lang_options()}</select></div>
  </div>
  <div class="field"><label for="l-desc">What happened, briefly <span class="hint">(optional, never share passwords, OTPs or PINs)</span></label><textarea id="l-desc" name="details" maxlength="800"></textarea></div>
  <div class="step-nav"><button type="button" class="btn btn--ghost" data-back>Back</button><button type="button" class="btn" data-next>Continue</button></div>
</fieldset>
<fieldset class="step" data-step="3" hidden>
  <legend class="visually-hidden">Contact</legend>
  <div class="row">
    <div class="field"><label for="l-name">Your name</label><input id="l-name" name="name" type="text" autocomplete="name" required></div>
    <div class="field"><label for="l-phone">Mobile or WhatsApp</label><input id="l-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" pattern="[0-9+ \\-]{{10,15}}" required></div>
  </div>
  <div class="row">
    <div class="field"><label for="l-email">Email <span class="hint">(optional)</span></label><input id="l-email" name="email" type="email" autocomplete="email"></div>
    <div class="field"><label for="l-time">Best time to call</label><select id="l-time" name="call_time"><option>Any time</option><option>Morning (9 am to 12 pm)</option><option>Afternoon (12 pm to 5 pm)</option><option>Evening (5 pm to 9 pm)</option><option>WhatsApp message only</option></select></div>
  </div>
  {consent()}
  <label class="consent"><input type="checkbox" name="updates" value="yes"> <span>Send me FiR.in safety alerts and new guides (occasional).</span></label>
  {hp()}
  <div class="step-nav"><button type="button" class="btn btn--ghost" data-back>Back</button><button type="submit" class="btn">Request a callback</button></div>
  {status()}
</fieldset>
<input type="hidden" name="form" value="Get help (3-step)">
</form>"""


def lead_form_quick():
    return f"""
<form class="form panel" data-fs="Quick callback" novalidate>
  <div class="field"><label for="q-need">I need help with</label><select id="q-need" name="need" required>{need_options()}</select></div>
  <div class="row">
    <div class="field"><label for="q-name">Name</label><input id="q-name" name="name" type="text" autocomplete="name" required></div>
    <div class="field"><label for="q-phone">Mobile or WhatsApp</label><input id="q-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" pattern="[0-9+ \\-]{{10,15}}" required></div>
  </div>
  <div class="field"><label for="q-state">State or UT</label><select id="q-state" name="state" required>{state_options()}</select></div>
  {consent()}
  {hp()}
  <button type="submit" class="btn">Request a callback</button>
  {status()}
  <input type="hidden" name="form" value="Quick callback">
</form>"""


def lead_section(title="Need someone to handle this with you?"):
    return f"""
<section class="section section--sheet" id="get-help" aria-labelledby="lead-h">
 <div class="wrap lead">
  <div class="lead-copy">
   <h2 id="lead-h" style="margin-top:0">{esc(title)}</h2>
   <p class="lede">Tell us what happened. We call you back, explain your options in your language and connect you with the right help.</p>
   <ul>
    <li>Free legal aid if you qualify (women, children, SC/ST, low income and others).</li>
    <li>A verified legal-services partner for refusals, bail and stuck cases.</li>
    <li>Cyber-fraud first response: we check you have done the 1930 steps.</li>
    <li>After a theft: insurance claim help and home-security quotes.</li>
   </ul>
   <div class="trust">
    <span>Free for you. We never charge victims and never sell 'money recovery'.</span>
    <span>We do not rank or advertise lawyers.</span>
    <span>Your details go to one partner at most, only with your consent.</span>
   </div>
  </div>
  {lead_form_quick()}
 </div>
</section>"""


# --------------------------------------------------------------------------- home
def home(guides, news_items):
    g = {x["slug"]: x for x in guides}
    chips = [
        ("tools/which-route/?q=cyber", "Money stolen online", True),
        ("tools/which-route/?q=phone", "Phone lost or stolen", False),
        ("tools/which-route/?q=theft", "Theft or burglary", False),
        ("tools/which-route/?q=violence", "Assault or threats", False),
        ("tools/which-route/?q=women", "Harassment of a woman", False),
        ("tools/which-route/?q=refused", "Police won't register", False),
        ("tools/which-route/?q=against", "FIR filed against me", False),
        ("tools/which-route/?q=documents", "Lost documents", False),
    ]
    chip_html = "".join(
        f'<li><a href="{{R}}{u}"{" class=\"urgent\"" if urg else ""}>{esc(t)}</a></li>' for u, t, urg in chips)
    lines = [h for h in HELPLINES if h["num"] in ("112", "1930", "181", "1098")]
    lines_html = "".join(
        f'<li{" class=\"urgent\"" if h["num"] == "1930" else ""}><a href="tel:{h["num"]}"><b>{h["num"]}</b><span>{esc(h["name"])}</span></a></li>'
        for h in lines)
    path = [
        ("Pick the right route", "Crime, lost item, cyber fraud or consumer issue: each has its own channel.", "tools/which-route/", "Find your route"),
        ("Write your account", "Who, what, when, where, witnesses and property, in your own words.", "tools/fir-draft-builder/", "Build a draft"),
        ("File at any station or online", "Zero FIR means jurisdiction is never a reason to turn you away.", "guides/how-to-file-an-fir/", "How to file"),
        ("Take your free copy", "Check the FIR number, sections and your account before you leave.", "guides/fir-copy-and-status/", "Copy and status"),
        ("Track the investigation", "Police must update you on progress within 90 days.", "guides/after-the-fir/", "What happens next"),
        ("Escalate if stuck", "SP under Section 173(4), then the magistrate under 175(3).", "guides/police-refuse-to-register-fir/", "Your remedies"),
    ]
    path_html = "".join(
        f'<li><h3>{esc(a)}</h3><p>{esc(b)}</p><a href="{{R}}{u}">{esc(c)}</a></li>' for a, b, u, c in path)
    tools_html = "".join(
        f'<li><a href="{{R}}tools/{s}/">{ICON[i]}<span><h3>{esc(t)}</h3><p>{esc(d)}</p></span></a></li>' for s, t, d, i in TOOLS)
    faqs = FAQS[:6]
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faqs)
    return f"""
<section class="hero" aria-labelledby="hero-h">
 <div class="wrap">
  <div>
   <h1 id="hero-h">File it right.</h1>
   <p class="hi" lang="hi">प्रथम सूचना रिपोर्ट: आपका अधिकार, आपकी कॉपी</p>
   <p class="lede">Plain-language help for every step of an FIR in India: how to file, what police must do, and what to do when they don't.</p>
   <div class="router">
    <p id="router-h">What happened?</p>
    <ul class="chips" aria-labelledby="router-h">{chip_html}</ul>
   </div>
  </div>
  <figure class="sheetfig" aria-label="Illustration of a completed FIR copy">
  <div class="sheetwrap">
   <div class="sheet-carbon" aria-hidden="true"></div>
   <div class="sheet" id="fir-sheet">
    <div class="sheet-head"><strong>First Information Report</strong><span>Sample illustration<br>Section 173 BNSS</span></div>
    <dl>
     <dt>Police station</dt><dd data-type="Any station (Zero FIR)"></dd>
     <dt>Information given</dt><dd data-type="Oral, written or electronic"></dd>
     <dt class="opt">Occurrence</dt><dd class="opt" data-type="12 Mar, 21:40 to 21:55"></dd>
     <dt>Offence</dt><dd data-type="Theft, Section 303(2) BNS"></dd>
     <dt class="opt">Property</dt><dd class="opt" data-type="Phone, IMEI 35 209…"></dd>
     <dt>Account</dt><dd class="long" data-type="Read over to informant and signed."></dd>
    </dl>
    <div class="sheet-foot"><span>Signature of informant</span><div class="stamp" id="fir-stamp">COPY GIVEN FREE<small>Section 173(2) BNSS</small></div></div>
   </div>
  </div>
  <figcaption class="sheet-note">Illustration only. Real FIRs are registered by police.</figcaption>
  </figure>
 </div>
</section>

<nav class="lines" aria-label="Helplines"><div class="wrap"><ul>{lines_html}</ul></div></nav>

<section class="section" aria-labelledby="path-h">
 <div class="wrap">
  <div class="section-head"><h2 id="path-h">The path of an FIR, in six steps</h2><p>Each step links to the guide or tool you need at that moment.</p></div>
  <ol class="path">{path_html}</ol>
 </div>
</section>

<section class="section section--sheet" aria-labelledby="rights-h">
 <div class="wrap">
  <div class="section-head"><h2 id="rights-h">Four rights to know before you walk in</h2></div>
  <div class="rights">
   <div><h3>Your copy is free</h3><p><mark>A copy of the FIR is given to you free of cost</mark> (Section 173(2) BNSS). Nobody may charge you to register an FIR.</p></div>
   <div><h3>Any station will do</h3><p>Police must record a cognizable offence <mark>irrespective of where it happened</mark> (Zero FIR, Section 173(1)).</p></div>
   <div><h3>Registration is mandatory</h3><p>If the information discloses a cognizable offence, <mark>police must register it</mark> (Lalita Kumari, Supreme Court, 2013). The only stall allowed is a 14-day enquiry for mid-range offences.</p></div>
   <div><h3>Refusal has a remedy</h3><p>Write to the SP (Section 173(4)), then <mark>ask the magistrate to order an FIR</mark> (Section 175(3)).</p></div>
  </div>
 </div>
</section>

<section class="section" aria-labelledby="tools-h">
 <div class="wrap">
  <div class="section-head"><h2 id="tools-h">Free tools</h2><p>They run in your browser. Nothing you type is sent anywhere unless you choose to ask for help.</p></div>
  <ul class="toollist">{tools_html}</ul>
 </div>
</section>

{lead_section()}

<section class="section" aria-labelledby="news-h">
 <div class="wrap grid-2" style="gap:var(--sp-7)">
  <div>
   <h2 id="news-h" style="margin-top:0">Latest on FIRs, police and cyber fraud</h2>
   <p class="muted small" data-updated="news"></p>
   <ul class="feed" data-feed="news" data-limit="8"><li class="empty">Loading the latest headlines…</li></ul>
   <p><a href="{{R}}updates/">All updates</a></p>
  </div>
  <div>
   <h2 style="margin-top:0">Common questions</h2>
   <div class="faq">{faq_html}</div>
   <p style="margin-top:1rem"><a href="{{R}}faq/">All 30 questions</a></p>
  </div>
 </div>
</section>

<section class="section section--sheet" aria-labelledby="vid-h">
 <div class="wrap">
  <div class="section-head"><h2 id="vid-h">Watch: cyber safety and legal explainers</h2><p>Latest videos from official and legal-news channels, refreshed automatically.</p></div>
  <ul class="vids" data-feed="videos" data-limit="6"><li class="empty">Loading videos…</li></ul>
  <p style="margin-top:1rem"><a href="{{R}}videos/">All videos</a></p>
 </div>
</section>

<section class="section" aria-labelledby="sup-h">
 <div class="wrap">
  <h2 id="sup-h" class="visually-hidden">Get involved</h2>
  <div class="support">
   <div><h3>Support FiR.in</h3><p>Donations fund translations into Indian languages, awareness camps, contests and the help desk.</p><a class="btn btn--ghost" href="{{R}}donate/">Donate</a></div>
   <div><h3>Know Your FIR contests</h3><p>Monthly quiz, short-video and poster contests with prizes. Free to enter, skill-based.</p><a class="btn btn--ghost" href="{{R}}contests/">See contests</a></div>
   <div><h3>Partner or advertise</h3><p>Reach people at the moment they need security, insurance, verification or legal services.</p><a class="btn btn--ghost" href="{{R}}partners/">Partner with us</a></div>
  </div>
 </div>
</section>
"""


# --------------------------------------------------------------------------- hubs
def guides_hub(guides):
    cats = []
    for g in guides:
        if g["cat"] not in cats:
            cats.append(g["cat"])
    blocks = []
    for c in cats:
        items = "".join(
            f'<li><a href="{{R}}guides/{g["slug"]}/">{esc(g["title"])}</a><p>{esc(g["desc"])}</p></li>' for g in guides if g["cat"] == c)
        blocks.append(f'<section><h2 style="margin-top:0">{esc(c)}</h2><ul class="glist">{items}</ul></section>')
    return f'<div class="wrap" style="padding-bottom:var(--sp-8)"><div class="guide-groups">{"".join(blocks)}</div></div>'


def tools_hub():
    items = "".join(
        f'<li><a href="{{R}}tools/{s}/">{ICON[i]}<span><h3>{esc(t)}</h3><p>{esc(d)}</p></span></a></li>' for s, t, d, i in TOOLS)
    return f'<div class="wrap" style="padding-bottom:var(--sp-8)"><ul class="toollist">{items}</ul></div>'


def states_page():
    rows = []
    chev = '<svg class="chev" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m5 7 5 6 5-6"/></svg>'
    for s in STATES:
        links = []
        if s["site"]:
            links.append(f'<a href="{s["site"]}" rel="noopener" target="_blank" data-check="{s["site"]}">Official police website</a>')
        if s["portal"]:
            links.append(f'<a href="{s["portal"]}" rel="noopener" target="_blank" data-check="{s["portal"]}">Citizen services portal</a>')
        links.append('<a href="https://digitalpolice.gov.in/" rel="noopener" target="_blank">Digital Police (national)</a>')
        links.append('<a href="https://cybercrime.gov.in/" rel="noopener" target="_blank">Cyber crime portal</a>')
        rows.append(f"""<li data-name="{esc(s['name'].lower())} {s['code'].lower()}"><details id="{s['code'].lower()}"><summary><span class="code">{s['code']}</span><span><span class="nm">{esc(s['name'])}</span> <span class="ut">{s['type']}</span></span>{chev}</summary>
<div class="inner"><p>{esc(s['efir'])}</p><div class="links">{''.join(links)}</div></div></details></li>""")
    return f"""
<div class="wrap" style="padding-bottom:var(--sp-8)">
 <div class="callout"><p><strong>Before you type anything:</strong> check the address bar shows a <strong>.gov.in</strong> or <strong>.nic.in</strong> address. Police never charge a fee to register an FIR. A scheduled job checks these links every week; a green tick shows the last successful check.</p></div>
 <div class="qfilter"><div class="field"><label for="st-q">Find your state or UT</label><input id="st-q" type="search" placeholder="Type a name, e.g. Kerala or KL" data-filter=".states > li"></div></div>
 <ul class="states">{''.join(rows)}</ul>
 <section style="margin-top:var(--sp-7)" class="grid-2">
  <div class="panel"><h2>Report a broken or changed link</h2><p class="muted">Portals move often. Tell us and we fix it within days.</p>
  <form class="form" data-fs="Broken link report" novalidate>
   <div class="field"><label for="bl-state">State or UT</label><select id="bl-state" name="state" required>{state_options()}</select></div>
   <div class="field"><label for="bl-note">What is wrong?</label><textarea id="bl-note" name="note" required maxlength="600"></textarea></div>
   <div class="field"><label for="bl-email">Your email <span class="hint">(optional)</span></label><input id="bl-email" name="email" type="email"></div>
   {hp()}<button class="btn" type="submit">Send report</button>{status()}
   <input type="hidden" name="form" value="Broken link report">
  </form></div>
  <div class="panel panel--carbon"><h2>No portal for your case?</h2><p>Every state accepts FIRs at police stations, and any station can register a Zero FIR. Prepare your account with the <a href="{{R}}tools/fir-draft-builder/">draft builder</a>, then follow the <a href="{{R}}guides/how-to-file-an-fir/">filing guide</a>.</p><p>Online money fraud always goes to <a href="tel:1930">1930</a> and <a href="https://cybercrime.gov.in/" rel="noopener" target="_blank">cybercrime.gov.in</a>.</p></div>
 </section>
</div>"""


def helplines_page():
    rows = "".join(
        f'<tr><td><a href="tel:{h["num"]}" class="{"" if not h["urgent"] else "urgent-num"}"><strong>{h["num"]}</strong></a></td><td>{esc(h["name"])}</td><td>{esc(h["when"])}</td></tr>'
        for h in HELPLINES)
    return f"""
<div class="wrap prose" style="padding-bottom:var(--sp-8)">
 <div class="callout callout--urgent"><p><strong>Danger right now? Call 112.</strong> Money just lost online? Call 1930 before anything else.</p></div>
 <div class="table-scroll"><table class="t"><thead><tr><th scope="col">Number</th><th scope="col">Service</th><th scope="col">Use it when</th></tr></thead><tbody>{rows}</tbody></table></div>
 <h2>Online channels</h2>
 <ul>
  <li><a href="https://cybercrime.gov.in/" rel="noopener" target="_blank">National Cyber Crime Reporting Portal</a>: all cybercrime, including financial fraud and crimes against women and children.</li>
  <li><a href="https://digitalpolice.gov.in/" rel="noopener" target="_blank">Digital Police portal</a>: national CCTNS portal for online complaints and verification requests.</li>
  <li><a href="https://www.sancharsaathi.gov.in/" rel="noopener" target="_blank">Sanchar Saathi</a>: block a lost or stolen phone; report fraud calls and messages (Chakshu).</li>
  <li><a href="https://nalsa.gov.in/" rel="noopener" target="_blank">NALSA</a>: free legal aid applications.</li>
  <li><a href="https://nhrc.nic.in/" rel="noopener" target="_blank">NHRC</a>: human rights complaints, including against public servants.</li>
  <li><a href="https://ncw.nic.in/" rel="noopener" target="_blank">National Commission for Women</a>: complaints by or for women.</li>
  <li><a href="https://consumerhelpline.gov.in/" rel="noopener" target="_blank">National Consumer Helpline</a>: disputes with companies (WhatsApp +91 88000 01915).</li>
  <li><a href="https://pgportal.gov.in/" rel="noopener" target="_blank">CPGRAMS</a>: grievances about government services.</li>
 </ul>
 <p class="note">Numbers last reviewed November 2026. Some states run additional helplines; check your <a href="{{R}}states/">state police site</a>.</p>
</div>"""


def updates_page():
    return """
<div class="wrap" style="padding-bottom:var(--sp-8)">
 <p class="muted small" data-updated="news"></p>
 <div class="grid-2" style="gap:var(--sp-7)">
  <section><h2 style="margin-top:0">FIR, police and new criminal laws</h2><ul class="feed" data-feed="news" data-tag="law" data-limit="30"><li class="empty">Loading…</li></ul></section>
  <section><h2 style="margin-top:0">Cyber fraud and scam alerts</h2><ul class="feed" data-feed="news" data-tag="cyber" data-limit="30"><li class="empty">Loading…</li></ul></section>
 </div>
 <p class="note" style="margin-top:var(--sp-6)">Headlines are collected automatically every six hours from public news feeds and link to the original publishers. FiR.in does not endorse or verify each report. Headlines are not legal advice.</p>
</div>"""


def videos_page():
    return """
<div class="wrap" style="padding-bottom:var(--sp-8)">
 <p class="muted small" data-updated="videos"></p>
 <ul class="vids" data-feed="videos" data-limit="36"><li class="empty">Loading videos…</li></ul>
 <p class="note" style="margin-top:var(--sp-6)">Videos load from YouTube in privacy-enhanced mode only after you press play. Channels belong to their owners; FiR.in is not affiliated with them.</p>
</div>"""


def faq_page():
    items = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in FAQS)
    return f'<div class="wrap prose faq" style="padding-bottom:var(--sp-8)">{items}<p style="margin-top:var(--sp-6)">Still unsure? <a href="{{R}}get-help/">Ask for a callback</a>.</p></div>'


def glossary_page():
    items = "".join(f'<dt id="g-{i}"><strong>{esc(t)}</strong></dt><dd style="margin:0 0 1rem;color:var(--ink-2)">{esc(d)}</dd>' for i, (t, d) in enumerate(GLOSSARY))
    return f'<div class="wrap prose" style="padding-bottom:var(--sp-8)"><div class="qfilter"><div class="field"><label for="gl-q">Filter terms</label><input id="gl-q" type="search" data-filter-dl="#glossary"></div></div><dl id="glossary">{items}</dl></div>'


def get_help_page():
    return f"""
<div class="wrap" style="padding-bottom:var(--sp-8)">
 <div class="lead">
  <div class="lead-copy">
   <div class="callout callout--urgent"><p><strong>Money lost online in the last few hours?</strong> Call <a href="tel:1930">1930</a> first, then fill this in. <strong>In danger?</strong> Call <a href="tel:112">112</a>.</p></div>
   <h2 style="margin-top:var(--sp-5)">How it works</h2>
   <ol class="steps">
    <li><strong>Tell us what happened.</strong> Three short steps. No documents needed now.</li>
    <li><strong>We call or WhatsApp you</strong>, usually within one working day, in your language.</li>
    <li><strong>We explain your options</strong> and, with your consent, connect you to one suitable partner, or to free legal aid if you qualify.</li>
   </ol>
   <h2>Who we connect you with</h2>
   <ul>
    <li>District Legal Services Authorities (free legal aid)</li>
    <li>Verified legal-services firms for refusals, bail, quashing and stuck investigations</li>
    <li>Insurers and claim assistance after theft or accidents</li>
    <li>Home-security and CCTV installers after a burglary</li>
    <li>Document and verification services</li>
   </ul>
   <div class="trust">
    <span>FiR.in is free for people seeking help.</span>
    <span>We do not rank, rate or advertise advocates.</span>
    <span>We never work with 'money recovery' agents.</span>
    <span>Not a government website. We do not register FIRs.</span>
   </div>
  </div>
  <div class="panel">{lead_form_full()}</div>
 </div>
</div>"""


def partners_page():
    rate = [
        ("Sponsored guide", "₹15,000 / month", "Your brand on one high-intent guide (e.g. theft, cyber fraud, road accidents), clearly labelled 'Sponsored'."),
        ("Category lead partner", "From ₹150 / lead", "Consented callback requests in your category and state. Verified business only. Exclusivity available per state."),
        ("Homepage partner", "₹30,000 / month", "One partner slot on the homepage and the helplines page, clearly labelled."),
        ("Contest title sponsor", "From ₹50,000 / edition", "Name a monthly Know Your FIR contest; fund the prize pool; reach students and families."),
        ("Awareness campaign", "Custom", "Cyber-safety webinars, RWA and campus camps, regional-language explainers co-branded with you."),
        ("Newsletter sponsorship", "₹8,000 / issue", "A labelled message in our safety-alert newsletter."),
    ]
    rows = "".join(f"<tr><td><strong>{esc(a)}</strong></td><td>{esc(b)}</td><td>{esc(c)}</td></tr>" for a, b, c in rate)
    return f"""
<div class="wrap" style="padding-bottom:var(--sp-8)">
 <div class="grid-2" style="gap:var(--sp-7)">
  <div class="prose">
   <h2 style="margin-top:0">Who our readers are</h2>
   <p>People who have just been robbed, cheated, hurt or harassed, their families, and those helping them. They arrive needing to act today. India registered 62.41 lakh cognizable crimes in 2023 (NCRB), and the cyber crime portal received 24.02 lakh complaints in 2025.</p>
   <h2>Who we partner with</h2>
   <ul>
    <li>Home security, CCTV and smart-lock companies</li>
    <li>General, motor and cyber insurers; claim-assistance firms</li>
    <li>Legal-services companies that follow Bar Council rules</li>
    <li>Background and tenant verification agencies</li>
    <li>Banks, fintechs and telecoms running fraud-awareness campaigns</li>
    <li>Corporate trainers (POSH, cyber safety) and NGOs</li>
   </ul>
   <h2>Rules we keep</h2>
   <ul>
    <li><strong>No lawyer advertising or rankings.</strong> Rule 36 of the Bar Council of India Rules bars advocates from advertising or soliciting work; we do not publish advocate ads, ratings or prices.</li>
    <li><strong>No 'money recovery' services.</strong> Ever.</li>
    <li><strong>No look-alike government or police ads.</strong></li>
    <li>Every placement is labelled as sponsored. Partners never edit our guides.</li>
    <li>Leads are shared only with the person's consent, with one partner.</li>
   </ul>
  </div>
  <div>
   <h2 style="margin-top:0">Rate card</h2>
   <div class="table-scroll"><table class="t"><thead><tr><th scope="col">Product</th><th scope="col">Price</th><th scope="col">What you get</th></tr></thead><tbody>{rows}</tbody></table></div>
   <p class="note">Prices exclude GST and are indicative for launch. Custom bundles available.</p>
   <div class="panel" style="margin-top:var(--sp-5)">
    <h2>Partnership enquiry</h2>
    <form class="form" data-fs="Partnership enquiry" novalidate>
     <div class="row"><div class="field"><label for="p-co">Company</label><input id="p-co" name="company" required></div><div class="field"><label for="p-name">Your name</label><input id="p-name" name="name" required autocomplete="name"></div></div>
     <div class="row"><div class="field"><label for="p-email">Work email</label><input id="p-email" type="email" name="email" required autocomplete="email"></div><div class="field"><label for="p-phone">Phone</label><input id="p-phone" type="tel" name="phone" autocomplete="tel"></div></div>
     <div class="row"><div class="field"><label for="p-type">Interested in</label><select id="p-type" name="interest" required><option value="">Select</option><option>Category lead partner</option><option>Sponsored guide</option><option>Homepage partner</option><option>Contest sponsorship</option><option>Awareness campaign</option><option>Newsletter</option><option>Buy or partner on the domain/website</option><option>Other</option></select></div>
     <div class="field"><label for="p-states">States you serve</label><input id="p-states" name="states" placeholder="e.g. Delhi NCR, Maharashtra"></div></div>
     <div class="field"><label for="p-msg">Message</label><textarea id="p-msg" name="message" maxlength="1200"></textarea></div>
     {hp()}<button class="btn" type="submit">Send enquiry</button>{status()}
     <input type="hidden" name="form" value="Partnership enquiry">
    </form>
   </div>
  </div>
 </div>
</div>"""


def donate_page():
    tiers = [
        ("Supporter", "₹199", "$5", "Keeps one guide updated after a law change.", False),
        ("Defender", "₹499", "$10", "Funds translation of a guide into one Indian language.", True),
        ("Guardian", "₹1,999", "$25", "Funds a cyber-safety session for a school or housing society.", False),
        ("Patron", "₹9,999", "$120", "Funds a month's contest prize pool and outreach.", False),
    ]
    th = "".join(
        f'<div class="tier{" is-featured" if f else ""}"><h3 style="margin:0">{n}</h3><div class="amt">{a}</div><span class="small muted">or {u}</span><p>{esc(d)}</p><button type="button" class="btn{" btn--ghost" if not f else ""}" data-tier="{n} {a}">Choose {n}</button></div>'
        for n, a, u, d, f in tiers)
    return f"""
<div class="wrap" style="padding-bottom:var(--sp-8)">
 <div class="prose"><p class="lede">FiR.in is free for everyone who needs it. Your support pays for the work that keeps it accurate and reaching more people.</p></div>
 <h2>Where the money goes</h2>
 <div class="grid-3">
  <div><h3 style="margin-top:0">Ongoing operations</h3><p class="muted">Updating guides when laws, portals and helplines change; hosting; legal review.</p></div>
  <div><h3 style="margin-top:0">Reach and promotion</h3><p class="muted">Regional-language versions, awareness camps, campus drives and marketing.</p></div>
  <div><h3 style="margin-top:0">People and prizes</h3><p class="muted">Hiring writers, translators and video creators; contest prizes for students and creators.</p></div>
 </div>
 <h2>Choose an amount</h2>
 <div class="tiers">{th}</div>
 <div class="grid-2" style="margin-top:var(--sp-6);gap:var(--sp-7)">
  <div class="panel" id="pay-box">
   <h2>Pledge your support</h2>
   <p class="muted">Send a pledge and we reply with secure payment options (UPI, card or international transfer) and a receipt. Online checkout is being set up.</p>
   <div id="pay-links"></div>
   <form class="form" data-fs="Donation pledge" novalidate>
    <div class="row"><div class="field"><label for="d-amt">Amount</label><input id="d-amt" name="amount" required placeholder="₹499"></div>
    <div class="field"><label for="d-purpose">Use it for</label><select id="d-purpose" name="purpose"><option>Wherever needed most</option><option>Operations</option><option>Translations and promotion</option><option>Hiring talent</option><option>Contests and prizes</option></select></div></div>
    <div class="row"><div class="field"><label for="d-name">Name</label><input id="d-name" name="name" required autocomplete="name"></div>
    <div class="field"><label for="d-email">Email</label><input id="d-email" type="email" name="email" required autocomplete="email"></div></div>
    <label class="consent"><input type="checkbox" name="public_thanks" value="yes"> <span>You may thank me by name on the supporters list.</span></label>
    {hp()}<button class="btn" type="submit">Send pledge</button>{status()}
    <input type="hidden" name="form" value="Donation pledge">
   </form>
  </div>
  <div class="prose">
   <h2 style="margin-top:0">Good to know</h2>
   <ul>
    <li>FiR.in is an independent project, not a registered charity; donations are not tax-deductible.</li>
    <li>We never ask victims to pay. Donations are voluntary support only.</li>
    <li>Businesses wanting visibility should see <a href="{{R}}partners/">partnerships</a>.</li>
   </ul>
  </div>
 </div>
</div>"""


def contests_page():
    qs = []
    for i, (q, opts, ans, exp) in enumerate(QUIZ):
        ch = "".join(f'<label class="choice"><input type="radio" name="q{i}" value="{j}"><span>{esc(o)}</span></label>' for j, o in enumerate(opts))
        qs.append(f'<div class="quiz-q" data-ans="{ans}"><h3>{i + 1}. {esc(q)}</h3><div class="choices">{ch}</div><p class="exp" hidden>{esc(exp)}</p></div>')
    return f"""
<div class="wrap" style="padding-bottom:var(--sp-8)">
 <div class="grid-2" style="gap:var(--sp-7)">
  <div class="prose">
   <h2 style="margin-top:0">This month's contests</h2>
   <h3>Know Your FIR quiz championship</h3>
   <p>Twenty questions on FIRs, the new criminal laws and cyber safety. Highest score with the fastest time wins. Practise with the ten below.</p>
   <h3>60-second explainer video</h3>
   <p>Explain Zero FIR, e-FIR or the 1930 golden hour in a 60-second reel in any Indian language. Judged on accuracy, clarity and reach.</p>
   <h3>Poster contest for schools and colleges</h3>
   <p>Design a poster on 'Your FIR, your right'. Winning posters are published here with credit.</p>
   <h3>Essay contest for law students</h3>
   <p>800 to 1,500 words on how BNSS changed FIR registration. Best essays are published.</p>
   <h2>Prizes</h2>
   <p>Each edition has a prize pool for first, second and third place plus certificates for the top ten. The pool is funded by sponsors and donations and announced on this page before entries open. <a href="{{R}}partners/">Sponsor a contest</a> or <a href="{{R}}donate/">fund prizes</a>.</p>
   <h2>Rules in brief</h2>
   <ul>
    <li>Free to enter. Skill-based; no luck or purchase involved.</li>
    <li>Open to residents of India. Under-18 entrants need a parent's or teacher's consent.</li>
    <li>Entries must be original. No real victims' names, faces or case details.</li>
    <li>Winners are chosen by a panel; results are posted here. FiR.in may publish winning entries with credit.</li>
   </ul>
  </div>
  <div>
   <div class="panel">
    <h2 style="margin-top:0">Enter a contest</h2>
    <form class="form" data-fs="Contest entry" novalidate>
     <div class="field"><label for="c-contest">Contest</label><select id="c-contest" name="contest" required><option value="">Select</option><option>Know Your FIR quiz championship</option><option>60-second explainer video</option><option>Poster contest</option><option>Essay contest</option></select></div>
     <div class="row"><div class="field"><label for="c-name">Name</label><input id="c-name" name="name" required autocomplete="name"></div>
     <div class="field"><label for="c-email">Email</label><input id="c-email" type="email" name="email" required autocomplete="email"></div></div>
     <div class="row"><div class="field"><label for="c-phone">Phone</label><input id="c-phone" type="tel" name="phone" autocomplete="tel"></div>
     <div class="field"><label for="c-inst">School, college or city</label><input id="c-inst" name="institution"></div></div>
     <div class="field"><label for="c-link">Link to your entry <span class="hint">(video, drive or doc link; quiz entrants leave blank)</span></label><input id="c-link" type="url" name="entry_link"></div>
     <label class="consent"><input type="checkbox" name="rules" value="accepted" required> <span>I accept the contest rules and confirm my entry is original.</span></label>
     {hp()}<button class="btn" type="submit">Submit entry</button>{status()}
     <input type="hidden" name="form" value="Contest entry">
    </form>
   </div>
  </div>
 </div>
 <section style="margin-top:var(--sp-7)" aria-labelledby="quiz-h">
  <h2 id="quiz-h">Practice quiz</h2>
  <div id="quiz">{''.join(qs)}<div class="tool-actions"><button type="button" class="btn" data-quiz-check>Check my answers</button><span class="score" data-quiz-score aria-live="polite"></span></div></div>
 </section>
</div>"""


def careers_page():
    roles = [
        ("Legal content writer", "Law graduates and advocates. Write and update guides in plain language, with sources. Part-time, remote."),
        ("Regional-language translators", "Hindi, Bengali, Marathi, Telugu, Tamil, Gujarati, Kannada, Malayalam, Odia, Punjabi. Per-article fees."),
        ("Video explainer creator", "Short, accurate reels and explainers on FIR rights and cyber safety. Per-video fees."),
        ("Help-desk coordinator", "Call back people who request help, explain options, route to legal aid or partners. Part-time, remote, multilingual."),
        ("Partnerships and sales", "Onboard verified security, insurance and verification partners. Commission-based."),
        ("Campus ambassadors", "Run Know Your FIR quizzes and poster drives in colleges. Certificates and stipends."),
        ("Cyber-safety trainers", "Deliver sessions for schools, RWAs and companies."),
    ]
    rr = "".join(f'<li><h3 style="margin-top:0">{esc(a)}</h3><p class="muted">{esc(b)}</p></li>' for a, b in roles)
    opts = "".join(f"<option>{esc(a)}</option>" for a, _ in roles)
    return f"""
<div class="wrap" style="padding-bottom:var(--sp-8)">
 <div class="grid-2" style="gap:var(--sp-7)">
  <div><h2 style="margin-top:0">Open roles</h2><ul class="glist" style="grid-template-columns:1fr">{rr}</ul></div>
  <div class="panel">
   <h2 style="margin-top:0">Apply</h2>
   <form class="form" data-fs="Job application" novalidate>
    <div class="field"><label for="j-role">Role</label><select id="j-role" name="role" required><option value="">Select</option>{opts}</select></div>
    <div class="row"><div class="field"><label for="j-name">Name</label><input id="j-name" name="name" required autocomplete="name"></div>
    <div class="field"><label for="j-email">Email</label><input id="j-email" type="email" name="email" required autocomplete="email"></div></div>
    <div class="row"><div class="field"><label for="j-phone">Phone</label><input id="j-phone" type="tel" name="phone" autocomplete="tel"></div>
    <div class="field"><label for="j-lang">Languages</label><input id="j-lang" name="languages" placeholder="e.g. Hindi, English"></div></div>
    <div class="field"><label for="j-link">Portfolio, LinkedIn or CV link</label><input id="j-link" type="url" name="link"></div>
    <div class="field"><label for="j-why">Why you?</label><textarea id="j-why" name="message" maxlength="1200" required></textarea></div>
    {hp()}<button class="btn" type="submit">Send application</button>{status()}
    <input type="hidden" name="form" value="Job application">
   </form>
  </div>
 </div>
</div>"""


def contact_page():
    return f"""
<div class="wrap" style="padding-bottom:var(--sp-8)">
 <div class="grid-2" style="gap:var(--sp-7)">
  <div class="prose">
   <div class="callout callout--urgent"><p><strong>This is not an emergency line.</strong> Call 112 in danger and 1930 for cyber fraud. We cannot register FIRs or contact police for you.</p></div>
   <p>Use this form for feedback, corrections, media and general questions. For help with a case, use <a href="{{R}}get-help/">Get help</a>. For advertising or partnerships, see <a href="{{R}}partners/">Partners</a>.</p>
   <p>Interested in this website, the domain name, sponsorship, advertising or a partnership? <a href="https://web.works/contact" rel="noopener" target="_blank">Contact the owner</a>.</p>
  </div>
  <div class="panel">
   <form class="form" data-fs="Contact" novalidate>
    <div class="row"><div class="field"><label for="ct-name">Name</label><input id="ct-name" name="name" required autocomplete="name"></div>
    <div class="field"><label for="ct-email">Email</label><input id="ct-email" type="email" name="email" required autocomplete="email"></div></div>
    <div class="field"><label for="ct-topic">Topic</label><select id="ct-topic" name="topic"><option>Feedback</option><option>Correction to a guide</option><option>Media</option><option>Website or domain enquiry</option><option>Other</option></select></div>
    <div class="field"><label for="ct-msg">Message</label><textarea id="ct-msg" name="message" required maxlength="2000"></textarea></div>
    {hp()}<button class="btn" type="submit">Send message</button>{status()}
    <input type="hidden" name="form" value="Contact">
   </form>
  </div>
 </div>
</div>"""


def legal_page(kind):
    if kind == "about":
        body = """
<p class="lede">FiR.in is an independent, plain-language guide to the First Information Report and the steps around it in India.</p>
<h2>Why it exists</h2>
<p>Most people file an FIR at the worst moment of their year: just robbed, cheated, hurt or afraid. The law gives them strong rights, but the information is spread across 36 police websites, statutes and court rulings. FiR.in puts it in one place, in order, with tools that do the paperwork.</p>
<h2>What we do</h2>
<ul><li>Explain FIR law under the BNSS and BNS in plain language, with sources.</li><li>Build free tools: draft builder, route finder, section finder, deadline calculator, letters and checklists.</li><li>Keep a directory of official state police portals, checked weekly by an automated job.</li><li>Connect people who ask for help with free legal aid or one suitable partner, with consent.</li></ul>
<h2>What we do not do</h2>
<ul><li>We are not the police or any government body, and we do not register FIRs.</li><li>We are not a law firm and do not give legal advice for individual cases.</li><li>We do not advertise, rank or rate advocates.</li><li>We never charge victims and never promote 'money recovery' services.</li></ul>
<h2>How we are funded</h2>
<p>Advertising (Google AdSense), clearly labelled sponsorships, partner referral fees from non-advocate businesses such as insurers and security companies, and donations. Funding never changes what our guides say. Read the <a href="{R}editorial-policy/">editorial policy</a>.</p>"""
    elif kind == "editorial-policy":
        body = """
<h2>Accuracy</h2>
<p>Every guide is written from primary sources: the BNSS, BNS and BSA on India Code, Supreme Court judgments, and official government portals. Guides cite their sources and show the date of the last review.</p>
<h2>Plain language</h2>
<p>We write for someone under stress on a phone. Short sentences, steps in order, legal terms explained the first time.</p>
<h2>Updates</h2>
<p>When a law, rule, portal or helpline changes, we update affected pages and the review date. Automated feeds (news headlines, videos, link checks) refresh every six hours to weekly.</p>
<h2>Independence</h2>
<p>Sponsors and partners never write or edit guides. Sponsored placements are labelled. We do not accept payment to recommend any advocate.</p>
<h2>Corrections</h2>
<p>Found an error? <a href="{R}contact/">Tell us</a>. We fix confirmed errors promptly and note significant corrections on the page.</p>
<h2>Not legal advice</h2>
<p>Guides explain the law generally. For your specific situation, consult an advocate or your District Legal Services Authority.</p>"""
    elif kind == "privacy":
        body = """
<p>Last updated: November 2026. This policy explains what FiR.in collects and why, in line with the Digital Personal Data Protection Act, 2023.</p>
<h2>Tools run in your browser</h2>
<p>The FIR draft builder, refusal letter generator, cyber fraud checklist, incident timeline and deadline calculator process what you type in your own browser. Drafts may be saved in your browser's local storage so you can return; we cannot see them. Clear them with each tool's 'Clear' button or your browser settings.</p>
<h2>Forms you choose to send</h2>
<p>When you submit a form (help request, contact, partnership, contest, donation pledge, job application, broken-link report or newsletter), the fields you fill in are delivered to our private inbox through FormSubmit, a third-party form-delivery service. We use the data only to respond to you and, for help requests where you consent, to share your request with one suitable partner. We do not sell personal data to data brokers. Do not include passwords, OTPs, PINs or full card numbers.</p><p>Since December 2026, form messages first go to our own form service, which runs on Cloudflare and keeps a copy of each message so none is lost; FormSubmit is used only as a backup if that service is unavailable.</p>
<h2>Advertising and cookies</h2>
<p>We use Google AdSense. Google and its partners use cookies to serve ads based on your visits to this and other sites. You can opt out of personalised advertising at <a href="https://www.google.com/settings/ads" rel="noopener" target="_blank">Google Ads Settings</a> or <a href="https://www.aboutads.info/" rel="noopener" target="_blank">aboutads.info</a>. Visitors in the EEA, UK and Switzerland see a consent message managed through Google's certified consent platform.</p>
<h2>Videos</h2>
<p>YouTube videos use the privacy-enhanced youtube-nocookie.com domain and load only after you press play.</p>
<h2>Retention and your rights</h2>
<p>We keep form messages for as long as needed to handle your request and up to 24 months, then delete them. You can ask to access, correct or delete your data through the <a href="{R}contact/">contact form</a>.</p>
<h2>Children</h2>
<p>FiR.in is for general audiences. Contest entries from under-18s need a parent's or teacher's consent.</p>"""
    elif kind == "terms":
        body = """
<h2>Use of the site</h2>
<p>FiR.in provides general legal information and free tools. By using it you agree not to misuse it, including by submitting false information, attempting to disrupt it, or using its content to mislead others.</p>
<h2>No legal advice, no official status</h2>
<p>Content is general information, not legal advice, and does not create a lawyer-client relationship. FiR.in is not a government or police website and cannot register FIRs or complaints.</p>
<h2>Tool output</h2>
<p>Drafts and letters generated by our tools are templates based on your answers. You are responsible for checking them, and for the truth of anything you submit to police or a court. Giving false information to a public servant is an offence.</p>
<h2>Partners and third-party links</h2>
<p>We link to official portals and third-party sites we do not control. Partners we connect you with are independent; any agreement is between you and them.</p>
<h2>Contests</h2>
<p>Contests are free and skill-based. Specific rules and prizes are published with each edition.</p>
<h2>Liability</h2>
<p>We work to keep content accurate but make no warranty that it is complete or current. To the extent permitted by law, FiR.in is not liable for losses arising from use of the site.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of India.</p>"""
    elif kind == "disclaimer":
        body = """
<div class="callout callout--urgent"><p><strong>FiR.in is not a government website.</strong> It is not run by, affiliated with or endorsed by any police force, the Ministry of Home Affairs, NCRB, I4C, CCTNS, any court or any state government.</p></div>
<ul>
<li>To register an official FIR, go to a police station or use your state police's official portal. To report cyber fraud, call 1930 or use cybercrime.gov.in.</li>
<li>Content is general legal information, not legal advice. Laws change; check the current text on India Code and consult an advocate or your District Legal Services Authority.</li>
<li>Section numbers, classifications and procedures are summarised. Classification can vary with facts, sub-sections and state amendments.</li>
<li>Headlines and videos are aggregated automatically from third parties and are their responsibility.</li>
<li>The FIR sheet on our homepage is an illustration, not an official form.</li>
</ul>"""
    else:  # trademark
        body = """
<h2>About the name</h2>
<p>"FIR" is the common abbreviation for First Information Report, a generic legal term used in Indian criminal procedure. FiR.in uses it descriptively, for information about that legal process. We claim no exclusive rights in the term "FIR".</p>
<h2>No affiliation</h2>
<p>FiR.in is not affiliated with, endorsed by or connected to any police force, government ministry, court, the National Crime Records Bureau, the Indian Cyber Crime Coordination Centre, CCTNS, Digital Police, any state e-FIR system or app, or any television programme, film or other work titled "F.I.R." or similar. Any similarity of name with such works is coincidental and descriptive.</p>
<h2>Third-party names and marks</h2>
<p>Names of government bodies, portals, apps, courts, publications and companies mentioned on this site (for example CyberDost, Sanchar Saathi, Digital Police, YouTube, Google, FormSubmit) belong to their respective owners and are used only to identify them. We do not use government emblems, police insignia or state seals.</p>
<h2>Copyright</h2>
<p>Guides, tools, design and code on FiR.in are original works, © 2026 FiR.in. All rights reserved. Statutory text and court judgments are public documents and are summarised, not reproduced at length. Headlines link to their publishers; videos are embedded from YouTube under its terms.</p>
<p>You may link to any page and quote short extracts with attribution. To reuse more, <a href="{R}contact/">ask us</a>.</p>
<h2>Report an issue</h2>
<p>If you believe something on this site infringes your rights, <a href="{R}contact/">contact us</a> with details and we will review it promptly.</p>"""
    return f'<div class="wrap prose" style="padding-bottom:var(--sp-8)">{body}</div>'


def search_page():
    return """
<div class="wrap prose" style="padding-bottom:var(--sp-8)">
 <form class="qfilter" action="./" role="search"><div class="field"><label for="s-q">Search FiR.in</label><input id="s-q" name="q" type="search" autofocus></div><button class="btn" type="submit">Search</button></form>
 <p class="muted small" id="s-count" aria-live="polite"></p>
 <ul class="feed" id="s-results"></ul>
</div>"""
