"""Tool page bodies. Logic lives in assets/js/tools.js (keyed by data-tool)."""
import json

from data import SECTIONS, STATES
from pages import esc, state_options, lang_options

PRIVACY = '<p class="note">Private: this tool runs in your browser. Nothing is sent to FiR.in. Drafts are saved on this device until you clear them.</p>'

INCIDENTS = ["Theft", "Burglary or house-breaking", "Vehicle theft", "Mobile phone theft or snatching", "Cheating or fraud (offline)",
             "Online or cyber fraud", "Assault or hurt", "Threats or intimidation", "Harassment or stalking", "Cruelty or dowry harassment",
             "Missing person", "Road accident", "Property damage", "Other"]

TOOL_META = {
 "fir-draft-builder": {
  "title": "FIR draft builder: write your police complaint in minutes",
  "h1": "FIR draft builder",
  "desc": "Free FIR format generator for India. Answer guided questions and get a complete, well-structured complaint letter to the SHO under Section 173 BNSS, ready to print.",
  "lede": "Answer a few questions and get a clear, complete complaint to hand to the police station or paste into an e-FIR form.",
 },
 "which-route": {
  "title": "Which route? Find the right police or complaint channel",
  "h1": "Which route should you take?",
  "desc": "Tell us what happened and get the right channel in India: FIR, e-FIR, lost report, 1930 cyber fraud, women's helpline, consumer helpline, NHRC or a magistrate.",
  "lede": "Different problems go to different places. Pick what happened and we show the fastest correct route.",
 },
 "section-finder": {
  "title": "IPC to BNS section finder with cognizable and bailable status",
  "h1": "IPC to BNS section finder",
  "desc": "Search common offences by old IPC or new BNS section number and see whether each is cognizable and bailable. Updated for the 2024 criminal laws.",
  "lede": "Search by offence name, old IPC number or new BNS number.",
 },
 "deadline-calculator": {
  "title": "FIR deadline calculator: e-FIR, enquiry, 90-day update, limitation",
  "h1": "Deadline calculator",
  "desc": "Calculate key FIR deadlines in India: e-FIR signature (3 days), preliminary enquiry (14 days), 90-day progress update, limitation under Section 514 BNSS and bank fraud reporting windows.",
  "lede": "Pick what happened and when. We work out the date the law sets.",
 },
 "refusal-letter": {
  "title": "Police refused FIR? Letter to SP under Section 173(4) BNSS",
  "h1": "Refusal letter generator",
  "desc": "Generate a letter to the Superintendent of Police under Section 173(4) BNSS when police refuse your FIR, plus an outline application to the magistrate under Section 175(3).",
  "lede": "Fill in the details once. Get a letter for the SP or DCP and an outline for a magistrate application.",
 },
 "cyber-fraud-checklist": {
  "title": "Cyber fraud checklist: golden-hour steps and transaction log",
  "h1": "Cyber fraud checklist",
  "desc": "Step-by-step first response to online fraud in India with a golden-hour timer, checklist and transaction log ready for 1930 and cybercrime.gov.in.",
  "lede": "Work through this while you call 1930. Your progress is saved on this device.",
 },
 "incident-timeline": {
  "title": "Incident timeline: a private, dated record for your FIR",
  "h1": "Incident timeline",
  "desc": "Log incidents of harassment, threats or repeated offences with dates, times, witnesses and evidence, privately in your browser, and export a record for police or court.",
  "lede": "Repeated incidents are easier to prove with a dated record. Add each one as it happens.",
 },
}


def draft():
    types = "".join(f"<option>{esc(t)}</option>" for t in INCIDENTS)
    return f"""
<div class="wrap" style="padding-bottom:var(--sp-8)">
<div class="article" style="padding-bottom:0">
<div>
<form class="form panel" data-tool="draft" novalidate id="draft-form">
<ol class="stepper"><li class="is-on">1. Where and who</li><li>2. What happened</li><li>3. People and property</li></ol>
<fieldset class="step" data-step="1">
 <legend class="visually-hidden">Where and who</legend>
 <div class="row">
  <div class="field"><label for="d-state">State or UT</label><select id="d-state" name="state">{state_options()}</select></div>
  <div class="field"><label for="d-dist">District or city</label><input id="d-dist" name="district" type="text"></div>
 </div>
 <div class="field"><label for="d-ps">Police station <span class="hint">(leave blank if unsure; any station can register a Zero FIR)</span></label><input id="d-ps" name="ps" type="text"></div>
 <div class="row">
  <div class="field"><label for="d-name">Your full name</label><input id="d-name" name="name" type="text" required autocomplete="name"></div>
  <div class="field"><label for="d-rel">Relation and name <span class="hint">(e.g. D/o Ramesh Kumar)</span></label><input id="d-rel" name="relation" type="text"></div>
 </div>
 <div class="row">
  <div class="field"><label for="d-age">Age</label><input id="d-age" name="age" type="number" min="1" max="120" inputmode="numeric"></div>
  <div class="field"><label for="d-phone">Mobile</label><input id="d-phone" name="phone" type="tel" autocomplete="tel"></div>
 </div>
 <div class="field"><label for="d-addr">Address</label><textarea id="d-addr" name="address" style="min-height:4.5rem" autocomplete="street-address"></textarea></div>
 <div class="field"><label for="d-victim">You are</label><select id="d-victim" name="role"><option>the victim</option><option>a relative of the victim</option><option>a witness</option><option>a person with knowledge of the offence</option></select></div>
 <div class="step-nav"><button type="button" class="btn btn--ghost" data-clear>Clear all</button><button type="button" class="btn" data-next>Continue</button></div>
</fieldset>
<fieldset class="step" data-step="2" hidden>
 <legend class="visually-hidden">What happened</legend>
 <div class="field"><label for="d-type">What happened?</label><select id="d-type" name="type" required><option value="">Select</option>{types}</select></div>
 <div class="row">
  <div class="field"><label for="d-from">Date and time it happened (or started)</label><input id="d-from" name="from" type="datetime-local" required></div>
  <div class="field"><label for="d-to">Until <span class="hint">(optional, if over a period)</span></label><input id="d-to" name="to" type="datetime-local"></div>
 </div>
 <div class="field"><label for="d-place">Exact place</label><input id="d-place" name="place" type="text" required placeholder="e.g. Outside gate 2, Sector 18 metro station, Noida"></div>
 <div class="field"><label for="d-story">What happened, in order <span class="hint">Write in your own words: what you saw, heard and did. Facts, not guesses.</span></label><textarea id="d-story" name="story" required style="min-height:11rem"></textarea></div>
 <div class="field"><label for="d-inj">Injuries <span class="hint">(optional)</span></label><input id="d-inj" name="injuries" type="text" placeholder="e.g. Cut on left hand; treated at District Hospital"></div>
 <div class="step-nav"><button type="button" class="btn btn--ghost" data-back>Back</button><button type="button" class="btn" data-next>Continue</button></div>
</fieldset>
<fieldset class="step" data-step="3" hidden>
 <legend class="visually-hidden">People and property</legend>
 <div class="field"><label for="d-acc">Who did it? <span class="hint">Name, description, vehicle number. Write 'unknown' if you don't know. Say 'I suspect' if unsure.</span></label><textarea id="d-acc" name="accused" style="min-height:5rem"></textarea></div>
 <div class="field"><label for="d-wit">Witnesses <span class="hint">(names and phone numbers)</span></label><textarea id="d-wit" name="witnesses" style="min-height:4.5rem"></textarea></div>
 <div class="field"><label for="d-prop">Property lost or damaged <span class="hint">One per line: item, value, identifying number (IMEI, chassis, serial)</span></label><textarea id="d-prop" name="property" style="min-height:5rem"></textarea></div>
 <div class="field"><label for="d-evi">Evidence you have <span class="hint">(CCTV, photos, screenshots, bills, medical papers)</span></label><textarea id="d-evi" name="evidence" style="min-height:4.5rem"></textarea></div>
 <div class="field"><label for="d-delay">Reason for any delay in reporting <span class="hint">(optional)</span></label><input id="d-delay" name="delay" type="text"></div>
 <div class="field"><label for="d-lang">Letter heading</label><select id="d-lang" name="heading"><option value="en">English</option><option value="bi">English with Hindi heading</option></select></div>
 <div class="step-nav"><button type="button" class="btn btn--ghost" data-back>Back</button><button type="submit" class="btn">Create my draft</button></div>
</fieldset>
</form>
{PRIVACY}
<div class="out" id="draft-out" hidden tabindex="-1">
 <h2 style="margin-top:0">Your draft</h2>
 <p class="muted">Check every line. Edit anything that is not exactly right. Take two printed copies; keep one with the station's stamp or signature.</p>
 <pre class="letter" id="draft-letter"></pre>
 <div class="tool-actions"><button type="button" class="btn" data-act="copy">Copy text</button><button type="button" class="btn btn--ghost" data-act="print">Print</button><button type="button" class="btn btn--ghost" data-act="download">Download .txt</button><button type="button" class="btn btn--ghost" data-act="edit">Edit answers</button></div>
 <p class="tool-msg small muted" aria-live="polite"></p>
</div>
</div>
<aside class="rail"><div class="rail-inner">
 <div class="panel mini-cta"><h2>Want a second pair of eyes?</h2><p>Request a callback to have someone go through your complaint and next steps with you.</p><a class="btn btn--small" href="{{R}}get-help/?need=draft">Get help</a></div>
 <div class="panel"><h2 style="font-family:var(--f-text);font-size:1rem;font-weight:600;margin:0 0 .5rem">Tips</h2><ul class="small" style="margin:0;padding-left:1rem"><li>Write events in the order they happened.</li><li>Give times, even approximate.</li><li>List every identifying number.</li><li>Don't add names you only suspect without saying so.</li></ul></div>
</div></aside>
</div>
</div>"""


ROUTE_OPTS = [
 ("cyber", "Money lost online, by UPI, card or net banking"),
 ("phone", "My phone was lost or stolen"),
 ("theft", "Theft, burglary or vehicle theft"),
 ("violence", "Assault, injury or threats"),
 ("women", "Harassment or violence against a woman"),
 ("child", "A child is at risk or missing"),
 ("online", "Online harassment, fake profile or morphed photos"),
 ("documents", "I lost documents or items (not stolen)"),
 ("refused", "Police refused to register my FIR"),
 ("against", "An FIR has been filed against me"),
 ("consumer", "A company cheated me on a product or service"),
 ("official", "A public official abused power or denied a service"),
]


def route():
    opts = "".join(f'<label class="choice"><input type="radio" name="q" value="{v}"><span>{esc(t)}</span></label>' for v, t in ROUTE_OPTS)
    return f"""
<div class="wrap" style="padding-bottom:var(--sp-8)">
<div class="article" style="padding-bottom:0"><div>
<form class="form panel" data-tool="route" novalidate>
 <fieldset><legend class="label">What happened?</legend><div class="choices" style="margin-top:.6rem">{opts}</div></fieldset>
 <fieldset><legend class="label">Is anyone in danger right now?</legend>
  <div class="choices" style="margin-top:.6rem"><label class="choice"><input type="radio" name="danger" value="yes"><span>Yes</span></label><label class="choice"><input type="radio" name="danger" value="no" checked><span>No</span></label></div>
 </fieldset>
</form>
<div id="route-out" aria-live="polite"></div>
</div>
<aside class="rail"><div class="rail-inner"><div class="panel mini-cta"><h2>Not sure it fits?</h2><p>Request a callback and we help you pick the route.</p><a class="btn btn--small" href="{{R}}get-help/">Get help</a></div></div></aside>
</div></div>"""


def sections():
    data = json.dumps([{"o": a, "ipc": b, "bns": c, "cog": d, "bail": e} for a, b, c, d, e in SECTIONS], ensure_ascii=False)
    return f"""
<div class="wrap" style="padding-bottom:var(--sp-8)">
 <div class="qfilter" data-tool="sections">
  <div class="field"><label for="sf-q">Search</label><input id="sf-q" type="search" placeholder="e.g. cheating, 420, 318"></div>
  <div class="field"><label for="sf-cog">Cognizable?</label><select id="sf-cog"><option value="">All</option><option>Cognizable</option><option>Non-cognizable</option></select></div>
  <div class="field"><label for="sf-bail">Bailable?</label><select id="sf-bail"><option value="">All</option><option value="Bailable">Bailable</option><option value="Non-bailable">Non-bailable</option></select></div>
 </div>
 <p class="small muted" id="sf-count" aria-live="polite"></p>
 <div class="table-scroll"><table class="t"><thead><tr><th scope="col">Offence</th><th scope="col">IPC (old)</th><th scope="col">BNS (new)</th><th scope="col">Cognizable</th><th scope="col">Bailable</th></tr></thead><tbody id="sf-body"></tbody></table></div>
 <script type="application/json" id="sections-data">{data}</script>
 <p class="note">General guide based on the First Schedule of the BNSS. Classification can depend on the sub-section, facts and state amendments. Check the current text on <a href="https://www.indiacode.gov.in/" rel="noopener" target="_blank">India Code</a>. Offences committed before 1 July 2024 fall under the IPC. Read <a href="{{R}}guides/ipc-to-bns-sections/">IPC to BNS explained</a>.</p>
</div>"""


def deadline():
    return f"""
<div class="wrap" style="padding-bottom:var(--sp-8)">
<div class="article" style="padding-bottom:0"><div>
<form class="form panel" data-tool="deadline" novalidate>
 <div class="field"><label for="dl-kind">What do you want to calculate?</label>
  <select id="dl-kind" name="kind">
   <option value="efir">I submitted an e-FIR: by when must I sign it?</option>
   <option value="enquiry">Police began a preliminary enquiry: when must it end?</option>
   <option value="progress">FIR registered: when is the 90-day progress update due?</option>
   <option value="bank">Card, UPI or net banking fraud: my bank reporting window</option>
   <option value="limit">Time limit for a court to take cognizance (smaller offences)</option>
   <option value="arrest">Someone was arrested: by when must they see a magistrate?</option>
  </select></div>
 <div class="row">
  <div class="field"><label for="dl-date" id="dl-date-label">Date</label><input id="dl-date" name="date" type="date" required></div>
  <div class="field" id="dl-time-wrap" hidden><label for="dl-time">Time</label><input id="dl-time" name="time" type="time"></div>
 </div>
 <div class="field" id="dl-pun-wrap" hidden><label for="dl-pun">Maximum punishment for the offence</label>
  <select id="dl-pun" name="pun"><option value="fine">Fine only</option><option value="1">Imprisonment up to 1 year</option><option value="3">More than 1 year, up to 3 years</option><option value="more">More than 3 years</option></select>
  <span class="hint">Use the <a href="{{R}}tools/section-finder/">section finder</a> or ask a lawyer if unsure.</span></div>
 <button type="submit" class="btn">Calculate</button>
</form>
<div id="dl-out" aria-live="polite"></div>
</div>
<aside class="rail"><div class="rail-inner"><div class="panel"><h2 style="font-family:var(--f-text);font-size:1rem;font-weight:600;margin:0 0 .5rem">The rules used</h2><ul class="small" style="margin:0;padding-left:1rem"><li>e-FIR signed within 3 days: Section 173(1)(ii) BNSS</li><li>Preliminary enquiry within 14 days: Section 173(3)</li><li>Progress update within 90 days: Section 193(3)(ii)</li><li>Limitation: Section 514 BNSS</li><li>Magistrate within 24 hours: Section 58 BNSS</li><li>Bank windows: RBI customer liability rules</li></ul></div></div></aside>
</div></div>"""


def refusal():
    return f"""
<div class="wrap" style="padding-bottom:var(--sp-8)">
<div class="article" style="padding-bottom:0"><div>
<form class="form panel" data-tool="refusal" novalidate>
 <div class="row">
  <div class="field"><label for="r-name">Your name</label><input id="r-name" name="name" required autocomplete="name"></div>
  <div class="field"><label for="r-phone">Mobile</label><input id="r-phone" name="phone" type="tel" autocomplete="tel"></div>
 </div>
 <div class="field"><label for="r-addr">Your address</label><textarea id="r-addr" name="address" style="min-height:4rem"></textarea></div>
 <div class="row">
  <div class="field"><label for="r-dist">District or commissionerate</label><input id="r-dist" name="district" required></div>
  <div class="field"><label for="r-state">State or UT</label><select id="r-state" name="state">{state_options()}</select></div>
 </div>
 <div class="row">
  <div class="field"><label for="r-ps">Police station that refused</label><input id="r-ps" name="ps" required></div>
  <div class="field"><label for="r-date">Date you approached the station</label><input id="r-date" name="date" type="date" required></div>
 </div>
 <div class="field"><label for="r-off">Officer's name or rank <span class="hint">(if known)</span></label><input id="r-off" name="officer"></div>
 <div class="field"><label for="r-inc">The offence, briefly <span class="hint">What happened, when and where. Attach your full complaint separately.</span></label><textarea id="r-inc" name="incident" required></textarea></div>
 <div class="field"><label for="r-said">What the police said or did</label><textarea id="r-said" name="said" style="min-height:4.5rem" placeholder="e.g. Told me to come back later; said it was a civil matter; refused to take my written complaint"></textarea></div>
 <div class="field"><label for="r-who">Address the letter to</label><select id="r-who" name="to"><option value="sp">Superintendent of Police (district)</option><option value="dcp">Deputy Commissioner of Police (commissionerate)</option></select></div>
 <div class="tool-actions" style="margin-top:0"><button type="submit" class="btn">Create letters</button><button type="button" class="btn btn--ghost" data-clear>Clear</button></div>
</form>
{PRIVACY}
<div class="out" id="ref-out" hidden tabindex="-1">
 <h2 style="margin-top:0">1. Letter to the SP or DCP</h2>
 <p class="muted">Send by registered post with acknowledgement, and email the office too. Keep the receipts.</p>
 <pre class="letter" id="ref-sp"></pre>
 <div class="tool-actions"><button type="button" class="btn" data-copy="ref-sp">Copy</button><button type="button" class="btn btn--ghost" data-dl="ref-sp">Download .txt</button><button type="button" class="btn btn--ghost" data-act="print">Print</button></div>
 <h2>2. Outline for a magistrate application</h2>
 <p class="muted">Use this if the SP does not act. A magistrate application under Section 175(3) BNSS needs an affidavit; ask an advocate or your District Legal Services Authority to finalise it.</p>
 <pre class="letter" id="ref-mag"></pre>
 <div class="tool-actions"><button type="button" class="btn" data-copy="ref-mag">Copy</button><button type="button" class="btn btn--ghost" data-dl="ref-mag">Download .txt</button></div>
 <p class="tool-msg small muted" aria-live="polite"></p>
</div>
</div>
<aside class="rail"><div class="rail-inner"><div class="panel mini-cta"><h2>Want this handled?</h2><p>Request a callback for help with the SP letter or a magistrate application.</p><a class="btn btn--small" href="{{R}}get-help/?need=refused">Get help</a></div></div></aside>
</div></div>"""


CYBER_STEPS = [
 ("call1930", "Called 1930 and noted the acknowledgement number"),
 ("bank", "Called my bank's official number; card, UPI or account blocked; reference number noted"),
 ("ncrp", "Filed or completed the complaint on cybercrime.gov.in"),
 ("evidence", "Saved screenshots, chats, call logs, links and bank SMS"),
 ("secure", "Changed passwords and UPI PIN from a clean device; removed screen-sharing apps"),
 ("chakshu", "Reported the fraud number or message on Sanchar Saathi (Chakshu)"),
 ("platform", "Reported the profile, page or ad on the platform used"),
 ("fir", "Asked about an FIR or e-Zero FIR at the cyber police station"),
 ("family", "Told family members so they are not targeted next"),
]


def cyber():
    steps = "".join(f'<li><label class="consent" style="font-size:1rem;color:var(--ink)"><input type="checkbox" data-step="{k}"> <span>{esc(t)}</span></label></li>' for k, t in CYBER_STEPS)
    return f"""
<div class="wrap" style="padding-bottom:var(--sp-8)" data-tool="cyber">
 <div class="callout callout--urgent"><p><strong>Have you called 1930?</strong> If not, do it now. Keep this page open while you call.</p><p><a class="btn btn--stamp" href="tel:1930">Call 1930</a></p></div>
 <div class="grid-2" style="gap:var(--sp-7)">
  <div>
   <h2 style="margin-top:0">1. When did the fraud happen?</h2>
   <div class="row form"><div class="field"><label for="cf-when">Date and time of the first transaction</label><input id="cf-when" type="datetime-local"></div></div>
   <div id="cf-clock" class="result-card" hidden></div>
   <h2>2. Steps</h2>
   <ul style="list-style:none;padding:0" id="cf-steps">{steps}</ul>
   <p class="small muted" id="cf-progress" aria-live="polite"></p>
  </div>
  <div>
   <h2 style="margin-top:0">3. Transaction log</h2>
   <p class="muted">Add each transaction. The portal and the bank ask for exactly these fields.</p>
   <form class="form panel" id="cf-form" novalidate>
    <div class="row"><div class="field"><label for="cf-dt">Date and time</label><input id="cf-dt" name="dt" type="datetime-local" required></div><div class="field"><label for="cf-amt">Amount (₹)</label><input id="cf-amt" name="amt" type="number" min="1" step="0.01" required inputmode="decimal"></div></div>
    <div class="row"><div class="field"><label for="cf-utr">UTR or reference number</label><input id="cf-utr" name="utr"></div><div class="field"><label for="cf-mode">Mode</label><select id="cf-mode" name="mode"><option>UPI</option><option>Debit card</option><option>Credit card</option><option>Net banking (IMPS/NEFT/RTGS)</option><option>Wallet</option><option>Crypto</option><option>Other</option></select></div></div>
    <div class="row"><div class="field"><label for="cf-from">From (your bank / account last 4 digits)</label><input id="cf-from" name="from"></div><div class="field"><label for="cf-to">To (UPI ID, account, merchant)</label><input id="cf-to" name="to"></div></div>
    <button type="submit" class="btn">Add transaction</button>
   </form>
   <div class="table-scroll" style="margin-top:var(--sp-4)"><table class="t"><thead><tr><th scope="col">When</th><th scope="col">Amount</th><th scope="col">Mode</th><th scope="col">UTR</th><th scope="col">To</th><th scope="col"><span class="visually-hidden">Remove</span></th></tr></thead><tbody id="cf-body"></tbody></table></div>
   <p class="small" id="cf-total"></p>
   <div class="tool-actions"><button type="button" class="btn" data-act="export">Copy summary</button><button type="button" class="btn btn--ghost" data-act="download">Download .txt</button><button type="button" class="btn btn--ghost" data-act="clear">Clear all</button></div>
   <p class="tool-msg small muted" aria-live="polite"></p>
  </div>
 </div>
 {PRIVACY}
 <div class="callout"><p><strong>Beware of 'recovery' offers.</strong> Anyone promising to recover your money for a fee is running a second scam. Refunds come through your bank or a court after police freeze the money. Read the full <a href="{{R}}guides/cyber-fraud-what-to-do/">cyber fraud guide</a>.</p></div>
</div>"""


def timeline():
    return f"""
<div class="wrap" style="padding-bottom:var(--sp-8)" data-tool="timeline">
 <div class="grid-2" style="gap:var(--sp-7)">
  <form class="form panel" id="tl-form" novalidate>
   <h2 style="margin-top:0">Add an entry</h2>
   <div class="field"><label for="tl-dt">Date and time</label><input id="tl-dt" name="dt" type="datetime-local" required></div>
   <div class="field"><label for="tl-what">What happened</label><textarea id="tl-what" name="what" required></textarea></div>
   <div class="row"><div class="field"><label for="tl-where">Where</label><input id="tl-where" name="where"></div><div class="field"><label for="tl-who">Who was involved</label><input id="tl-who" name="who"></div></div>
   <div class="row"><div class="field"><label for="tl-wit">Witnesses</label><input id="tl-wit" name="wit"></div><div class="field"><label for="tl-evi">Evidence saved</label><input id="tl-evi" name="evi" placeholder="e.g. screenshot, voice note"></div></div>
   <button type="submit" class="btn">Add to timeline</button>
  </form>
  <div>
   <h2 style="margin-top:0">Your timeline</h2>
   <ol class="tl-list" id="tl-list"></ol>
   <p class="empty" id="tl-empty">No entries yet. Your first entry appears here.</p>
   <div class="tool-actions"><button type="button" class="btn" data-act="export">Copy as text</button><button type="button" class="btn btn--ghost" data-act="download">Download .txt</button><button type="button" class="btn btn--ghost" data-act="print">Print</button><button type="button" class="btn btn--ghost" data-act="clear">Clear all</button></div>
   <p class="tool-msg small muted" aria-live="polite"></p>
  </div>
 </div>
 {PRIVACY}
 <p class="note">On a shared phone? Use a private window, or press 'Clear all' when you finish. Read the <a href="{{R}}guides/evidence-checklist/">evidence checklist</a>.</p>
</div>"""


BODIES = {
 "fir-draft-builder": draft,
 "which-route": route,
 "section-finder": sections,
 "deadline-calculator": deadline,
 "refusal-letter": refusal,
 "cyber-fraud-checklist": cyber,
 "incident-timeline": timeline,
}
