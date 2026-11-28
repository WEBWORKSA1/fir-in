/* FiR.in tools. Everything runs in the browser; drafts are kept in localStorage only. */
(function () {
  'use strict';
  var ROOT = document.body.getAttribute('data-root') || '';
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };
  var params = new URLSearchParams(location.search);

  /* Optional payment links for the donate page. Fill these in to show buttons. */
  var PAY = { upi: '', razorpay: '', paypal: '', bmc: '' };

  var store = {
    get: function (k, d) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} },
    del: function (k) { try { localStorage.removeItem(k); } catch (e) {} }
  };
  function today() { var d = new Date(); return pad(d.getDate()) + '/' + pad(d.getMonth() + 1) + '/' + d.getFullYear(); }
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function longDate(d) { return d.toLocaleDateString('en-IN', { weekday: 'short', day: 'numeric', month: 'long', year: 'numeric' }); }
  function dt(v) {
    if (!v) return '';
    var d = new Date(v);
    if (isNaN(d)) return v;
    return d.toLocaleString('en-IN', { day: 'numeric', month: 'long', year: 'numeric', hour: 'numeric', minute: '2-digit' });
  }
  function esc(s) { var d = document.createElement('div'); d.textContent = s == null ? '' : String(s); return d.innerHTML; }
  function msg(scope, t) { var m = $('.tool-msg', scope); if (m) { m.textContent = t; setTimeout(function () { m.textContent = ''; }, 3500); } }
  function copy(text, scope) {
    var done = function () { msg(scope, 'Copied to clipboard.'); };
    if (navigator.clipboard && window.isSecureContext) { navigator.clipboard.writeText(text).then(done, fallback); } else fallback();
    function fallback() { var t = document.createElement('textarea'); t.value = text; document.body.appendChild(t); t.select(); try { document.execCommand('copy'); done(); } catch (e) {} t.remove(); }
  }
  function download(text, name) {
    var b = new Blob([text], { type: 'text/plain;charset=utf-8' });
    var a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = name;
    document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  }
  function printText(text, title) {
    var w = window.open('', '_blank');
    if (!w) { window.print(); return; }
    w.document.write('<!DOCTYPE html><html><head><meta charset="utf-8"><title>' + esc(title) + '</title><style>body{font:12pt/1.6 "IBM Plex Mono",ui-monospace,monospace;margin:2cm;color:#000}pre{white-space:pre-wrap;font:inherit}</style></head><body><pre>' + esc(text) + '</pre></body></html>');
    w.document.close(); w.focus(); setTimeout(function () { w.print(); }, 300);
  }
  function persist(form, key) {
    var saved = store.get(key, {});
    $$('input, select, textarea', form).forEach(function (el) {
      if (!el.name || el.type === 'radio' || el.type === 'checkbox') return;
      if (saved[el.name] != null) el.value = saved[el.name];
    });
    form.addEventListener('input', function () {
      var o = {};
      $$('input, select, textarea', form).forEach(function (el) { if (el.name && el.type !== 'radio' && el.type !== 'checkbox') o[el.name] = el.value; });
      store.set(key, o);
    });
  }
  function val(form, n) { var el = form.elements[n]; return el ? String(el.value || '').trim() : ''; }

  /* ================= FIR draft builder ================= */
  var draft = $('form[data-tool="draft"]');
  if (draft) {
    persist(draft, 'fir.draft');
    var out = $('#draft-out'), pre = $('#draft-letter');
    draft.addEventListener('click', function (e) {
      if (e.target.closest('[data-clear]')) {
        if (window.confirm('Clear all your answers?')) { draft.reset(); store.del('fir.draft'); }
      }
    });
    draft.addEventListener('submit', function (e) {
      e.preventDefault();
      var bad = window.FIRvalidate ? window.FIRvalidate(draft) : null;
      if (bad) { var st = bad.closest('.step'); if (st && draft._goto) draft._goto(+st.getAttribute('data-step')); bad.focus(); return; }
      pre.textContent = composeDraft(draft);
      draft.hidden = true; out.hidden = false; out.focus();
      window.scrollTo({ top: out.getBoundingClientRect().top + window.scrollY - 90, behavior: 'smooth' });
    });
    out.addEventListener('click', function (e) {
      var b = e.target.closest('[data-act]'); if (!b) return;
      var t = pre.textContent, a = b.getAttribute('data-act');
      if (a === 'copy') copy(t, out);
      if (a === 'print') printText(t, 'FIR draft');
      if (a === 'download') download(t, 'fir-draft.txt');
      if (a === 'edit') { out.hidden = true; draft.hidden = false; draft._goto && draft._goto(1); }
    });
  }
  function composeDraft(f) {
    var L = [], n = 0, para = function (s) { n++; L.push(n + '. ' + s, ''); };
    if (val(f, 'heading') === 'bi') L.push('प्रथम सूचना रिपोर्ट दर्ज करने हेतु प्रार्थना पत्र', '');
    var ps = val(f, 'ps') || '____________________';
    var place = [val(f, 'district'), val(f, 'state')].filter(Boolean).join(', ');
    L.push('To,', 'The Station House Officer,', ps + ' Police Station,', (place || '____________________') + '.', '', 'Date: ' + today(), '');
    var type = val(f, 'type') || 'an offence';
    L.push('Subject: Information about a cognizable offence (' + type + ') and request to register an FIR under Section 173 of the Bharatiya Nagarik Suraksha Sanhita, 2023', '');
    L.push('Respected Sir/Madam,', '');
    var who = val(f, 'name') + (val(f, 'relation') ? ', ' + val(f, 'relation') : '') + (val(f, 'age') ? ', aged ' + val(f, 'age') + ' years' : '');
    var addr = val(f, 'address') ? ', residing at ' + val(f, 'address').replace(/\s*\n\s*/g, ', ') : '';
    var ph = val(f, 'phone') ? ', mobile ' + val(f, 'phone') : '';
    para('I, ' + who + addr + ph + ', am ' + (val(f, 'role') || 'the victim') + '. I give the following information.');
    var when = dt(val(f, 'from')) + (val(f, 'to') ? ' to ' + dt(val(f, 'to')) : '');
    para('Date and time of occurrence: ' + when + '\n   Place of occurrence: ' + (val(f, 'place') || '____') + '\n\n   What happened:\n   ' + val(f, 'story').replace(/\n/g, '\n   '));
    if (val(f, 'injuries')) para('Injuries: ' + val(f, 'injuries') + '.');
    para('Person(s) responsible: ' + (val(f, 'accused') || 'Not known at present.'));
    para('Witnesses: ' + (val(f, 'witnesses') || 'None known at present.'));
    var prop = val(f, 'property');
    if (prop) {
      var items = prop.split(/\n+/).map(function (s) { return s.trim(); }).filter(Boolean);
      para('Property lost or damaged:\n' + items.map(function (s, i) { return '   (' + String.fromCharCode(97 + i) + ') ' + s; }).join('\n'));
    }
    para('Evidence available with me: ' + (val(f, 'evidence') || 'I will provide any information or documents required.') + ' I will produce it when asked.');
    if (val(f, 'delay')) para('Reason for delay in reporting: ' + val(f, 'delay') + '.');
    para('The above facts are true to the best of my knowledge. I request that an FIR be registered under the appropriate sections of law and investigated, and that a copy of the FIR be given to me free of cost under Section 173(2) of the BNSS, 2023. If the offence took place outside the jurisdiction of this police station, I request that it be registered as a Zero FIR and transferred to the police station concerned.');
    L.push('Yours faithfully,', '', '', '(Signature)', val(f, 'name'), val(f, 'phone'), '', 'Enclosures: copies of the documents mentioned above.', '', '------------------------------------------------------------', 'Acknowledgement (for the police station)', 'Received on ____/____/________ at ______ hrs', 'Name and rank: ______________________   Signature and seal: ______________');
    return L.join('\n');
  }

  /* ================= Route finder ================= */
  var ROUTES = {
    cyber: { urgent: true, title: 'Call 1930 now, then report online', steps: ['Call 1930 immediately with your transaction IDs (UTR), amounts and times.', 'Call your bank’s official number to block the card, UPI or account.', 'Complete the complaint on cybercrime.gov.in.', 'Save screenshots, chats and bank SMS. Do not delete anything.', 'Ask the cyber police station about an FIR or e-Zero FIR.'], links: [['Call 1930', 'tel:1930'], ['cybercrime.gov.in', 'https://cybercrime.gov.in/']], guide: ['guides/cyber-fraud-what-to-do/', 'Cyber fraud: the first hour'], tool: ['tools/cyber-fraud-checklist/', 'Open the cyber fraud checklist'], need: 'cyber' },
    phone: { title: 'FIR or lost report, then block the IMEI', steps: ['Stolen or snatched: file an FIR for theft (often possible as an e-FIR). Lost: file a lost report.', 'Get a duplicate SIM from your operator.', 'Block the IMEI on Sanchar Saathi with the police report copy, duplicate SIM and ID.', 'Change passwords for email, banking and social apps.'], links: [['Sanchar Saathi', 'https://www.sancharsaathi.gov.in/'], ['Your state police portal', ROOT + 'states/']], guide: ['guides/lost-phone-or-documents/', 'Lost or stolen phone and documents'], tool: ['tools/fir-draft-builder/', 'Draft your complaint'], need: 'documents' },
    theft: { title: 'File an FIR for theft', steps: ['Theft is cognizable: police must register an FIR.', 'Vehicle or property theft with unknown accused can often be filed online as an e-FIR; sign within 3 days.', 'List every identifying number: chassis, engine, IMEI, serials.', 'Ask nearby shops and societies to preserve CCTV the same day.', 'Inform your insurer and share the FIR.'], links: [['Your state e-FIR portal', ROOT + 'states/']], guide: ['guides/how-to-file-an-fir/', 'How to file an FIR'], tool: ['tools/fir-draft-builder/', 'Draft your complaint'], need: 'theft' },
    violence: { title: 'Report at the police station; get medical help first', steps: ['If hurt, get treated and ask the hospital for the medico-legal certificate (MLC).', 'Grievous hurt, weapons, or threats to kill are cognizable: insist on an FIR.', 'Simple hurt or intimidation may be recorded as an NCR; you can then approach a magistrate.', 'Note witnesses and photograph injuries.'], links: [['Emergency 112', 'tel:112']], guide: ['guides/ncr-non-cognizable-offence/', 'FIR or NCR?'], tool: ['tools/fir-draft-builder/', 'Draft your complaint'], need: 'draft' },
    women: { title: 'Report with the protections the law gives women', steps: ['In danger: 112. Women helpline: 181. NCW WhatsApp: 7827170170.', 'Report at any police station (Zero FIR). For sexual offences a woman officer records it.', 'Disabled survivors can have the statement recorded at home, videographed.', 'Your identity is protected by law.', 'Domestic violence: you can also seek protection orders under the DV Act.'], links: [['Call 181', 'tel:181'], ['National Commission for Women', 'https://ncw.nic.in/']], guide: ['guides/complaints-by-women/', 'FIRs for women: protections'], tool: ['tools/incident-timeline/', 'Keep a private incident timeline'], need: 'women' },
    child: { urgent: true, title: 'Call 1098 or 112 now', steps: ['Child in danger: call 112. Child helpline: 1098.', 'A missing child is reported by FIR immediately; there is no waiting period.', 'Sexual offences against children are reported under the POCSO Act; reporting is mandatory.', 'Share recent photos and details of clothes and last location.'], links: [['Call 1098', 'tel:1098'], ['Call 112', 'tel:112']], guide: ['guides/how-to-file-an-fir/', 'How to file an FIR'], tool: ['tools/fir-draft-builder/', 'Draft your complaint'], need: 'women' },
    online: { title: 'Report on the cyber crime portal and the platform', steps: ['Report on cybercrime.gov.in; women and child related crimes have a dedicated section.', 'Report the profile or content on the platform; ask for takedown.', 'Screenshot with URL, date and time before it is removed.', 'If threats or extortion are involved, file an FIR at the cyber police station.'], links: [['cybercrime.gov.in', 'https://cybercrime.gov.in/']], guide: ['guides/evidence-checklist/', 'Evidence checklist'], tool: ['tools/incident-timeline/', 'Keep a private incident timeline'], need: 'cyber' },
    documents: { title: 'Get a lost article report', steps: ['If items were lost (not stolen), a lost report is usually enough.', 'Many states issue lost reports online in minutes.', 'Use the report to reissue Aadhaar, PAN, passport, licence or SIM.'], links: [['Your state police portal', ROOT + 'states/']], guide: ['guides/lost-phone-or-documents/', 'Lost phone or documents'], tool: ['tools/fir-draft-builder/', 'Draft a complaint if stolen'], need: 'documents' },
    refused: { title: 'Use the refusal ladder', steps: ['Ask for the refusal and reason in writing; keep a received copy of your complaint.', 'Write to the SP or DCP under Section 173(4) BNSS by registered post and email.', 'If no action, apply to the Judicial Magistrate under Section 175(3), with an affidavit.', 'You can also complain about the officer to the SP or a human rights commission.'], links: [], guide: ['guides/police-refuse-to-register-fir/', 'Police refused your FIR?'], tool: ['tools/refusal-letter/', 'Generate the letter to the SP'], need: 'refused' },
    against: { title: 'Get the FIR copy and legal advice early', steps: ['Download the FIR from the state portal or get it through a lawyer.', 'Do not contact the complainant; preserve your own evidence.', 'Respond to every police notice; for offences up to 7 years a notice often replaces arrest.', 'Ask a lawyer about anticipatory bail (Section 482 BNSS) or quashing (Section 528).', 'Free legal aid: call 15100.'], links: [['NALSA 15100', 'tel:15100']], guide: ['guides/fir-filed-against-you/', 'An FIR has been filed against you'], tool: ['tools/deadline-calculator/', 'Check arrest and court deadlines'], need: 'against' },
    consumer: { title: 'Consumer helpline, not an FIR (usually)', steps: ['Defective goods, poor service or refunds: National Consumer Helpline 1915 or WhatsApp 8800001915.', 'If there was deliberate cheating with a loss of money, that can also be a crime: you may file an FIR.', 'Keep invoices, chats and payment proof.'], links: [['consumerhelpline.gov.in', 'https://consumerhelpline.gov.in/'], ['Call 1915', 'tel:1915']], guide: ['guides/what-is-an-fir/', 'What is an FIR?'], tool: ['tools/fir-draft-builder/', 'Draft a complaint'], need: 'draft' },
    official: { title: 'Grievance, human rights or anti-corruption route', steps: ['Denial of a government service: lodge a grievance on CPGRAMS.', 'Custodial abuse or rights violations by officials: NHRC (14433) or your State Human Rights Commission.', 'Bribe demands: your state Anti-Corruption Bureau or vigilance; a cognizable offence can also go to police.'], links: [['CPGRAMS', 'https://pgportal.gov.in/'], ['NHRC', 'https://nhrc.nic.in/']], guide: ['guides/police-refuse-to-register-fir/', 'Your remedies'], tool: ['tools/incident-timeline/', 'Keep a dated record'], need: 'refused' }
  };
  var route = $('form[data-tool="route"]');
  if (route) {
    var rout = $('#route-out');
    var showRoute = function () {
      var q = route.querySelector('input[name="q"]:checked'), danger = route.querySelector('input[name="danger"]:checked');
      var html = '';
      if (danger && danger.value === 'yes') html += '<div class="result-card is-urgent"><h3>Call 112 now</h3><p>Someone is in danger. Call the emergency number first. Come back to the next steps when everyone is safe.</p><a class="btn btn--stamp" href="tel:112">Call 112</a></div>';
      if (q) {
        var r = ROUTES[q.value];
        html += '<div class="result-card' + (r.urgent ? ' is-urgent' : '') + '"><h3>' + esc(r.title) + '</h3><ol class="steps">' + r.steps.map(function (s) { return '<li>' + esc(s) + '</li>'; }).join('') + '</ol>' +
          (r.links.length ? '<p class="tool-actions" style="margin-top:0">' + r.links.map(function (l) { var ext = /^https?:/.test(l[1]) && l[1].indexOf(location.host) === -1; return '<a class="btn btn--small' + (l[1].indexOf('tel:') === 0 && r.urgent ? ' btn--stamp' : ' btn--ghost') + '" href="' + l[1] + '"' + (ext ? ' rel="noopener" target="_blank"' : '') + '>' + esc(l[0]) + '</a>'; }).join('') + '</p>' : '') +
          '<p>Read: <a href="' + ROOT + r.guide[0] + '">' + esc(r.guide[1]) + '</a><br>Tool: <a href="' + ROOT + r.tool[0] + '">' + esc(r.tool[1]) + '</a></p>' +
          '<p><a class="btn" href="' + ROOT + 'get-help/?need=' + r.need + '">Get a free callback about this</a></p></div>';
      }
      rout.innerHTML = html;
    };
    route.addEventListener('change', showRoute);
    var pre = params.get('q');
    if (pre) { var el = route.querySelector('input[name="q"][value="' + pre + '"]'); if (el) { el.checked = true; showRoute(); } }
  }

  /* ================= Section finder ================= */
  var secData = $('#sections-data');
  if (secData) {
    var rows = JSON.parse(secData.textContent), body = $('#sf-body'), qi = $('#sf-q'), ci = $('#sf-cog'), bi = $('#sf-bail'), cnt = $('#sf-count');
    var draw = function () {
      var q = qi.value.trim().toLowerCase(), c = ci.value, b = bi.value;
      var hits = rows.filter(function (r) {
        if (c && r.cog !== c) return false;
        if (b && r.bail.indexOf(b) !== 0) return false;
        if (!q) return true;
        return (r.o + ' ' + r.ipc + ' ' + r.bns).toLowerCase().indexOf(q) > -1;
      });
      body.innerHTML = hits.map(function (r) {
        return '<tr><td>' + esc(r.o) + '</td><td>' + esc(r.ipc) + '</td><td><strong>' + esc(r.bns) + '</strong></td><td>' + esc(r.cog) + '</td><td>' + esc(r.bail) + '</td></tr>';
      }).join('') || '<tr><td colspan="5">No match. Try a word such as theft, hurt or cheating.</td></tr>';
      cnt.textContent = hits.length + ' of ' + rows.length + ' offences';
    };
    [qi, ci, bi].forEach(function (el) { el.addEventListener('input', draw); el.addEventListener('change', draw); });
    if (params.get('q')) qi.value = params.get('q');
    draw();
  }

  /* ================= Deadline calculator ================= */
  var dl = $('form[data-tool="deadline"]');
  if (dl) {
    var kind = $('#dl-kind'), tw = $('#dl-time-wrap'), pw = $('#dl-pun-wrap'), lab = $('#dl-date-label'), dout = $('#dl-out');
    var LABELS = { efir: 'Date you submitted the e-FIR', enquiry: 'Date the enquiry began', progress: 'Date the FIR was registered', bank: 'Date the bank told you of the transaction (SMS or email)', limit: 'Date of the offence (or the date you came to know of it)', arrest: 'Date of arrest' };
    var sync = function () { var k = kind.value; lab.textContent = LABELS[k]; tw.hidden = k !== 'arrest'; pw.hidden = k !== 'limit'; dout.innerHTML = ''; };
    kind.addEventListener('change', sync); sync();
    var addDays = function (d, n) { var x = new Date(d); x.setDate(x.getDate() + n); return x; };
    var addWorking = function (d, n) { var x = new Date(d), c = 0; while (c < n) { x.setDate(x.getDate() + 1); if (x.getDay() !== 0) c++; } return x; };
    var card = function (title, big, note, urgent) { return '<div class="result-card' + (urgent ? ' is-urgent' : '') + '"><h3>' + esc(title) + '</h3><p class="deadline">' + esc(big) + '</p><p>' + note + '</p></div>'; };
    dl.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = $('#dl-date').value; if (!v) { $('#dl-date').focus(); return; }
      var d = new Date(v + 'T00:00:00'), k = kind.value, now = new Date(), h = '';
      if (k === 'efir') { var x = addDays(d, 3); h = card('Sign your e-FIR by', longDate(x), 'Section 173(1)(ii) BNSS: information given electronically is taken on record once you sign it within three days. Follow your state portal’s instructions on how to sign.', x < now); }
      if (k === 'enquiry') { var y = addDays(d, 14); h = card('The preliminary enquiry should be complete by', longDate(y), 'Section 173(3) BNSS allows it only for offences punishable with 3 to under 7 years, with a DSP’s permission. If nothing happens after this date, write to the SP under Section 173(4).', y < now); }
      if (k === 'progress') { var z = addDays(d, 90); h = card('Progress update due by', longDate(z), 'Section 193(3)(ii) BNSS: police must inform the informant or victim of the progress of investigation within 90 days, including by electronic means.', z < now); }
      if (k === 'bank') { var a3 = addWorking(d, 3), a7 = addWorking(d, 7); h = card('Report to your bank by', longDate(a3), 'Under RBI rules on unauthorised electronic transactions, where the fraud is due to a third-party breach and not your negligence, reporting within <strong>three working days</strong> generally means zero liability. Reporting in four to seven working days (by <strong>' + esc(longDate(a7)) + '</strong>) means limited liability. After that, liability follows your bank’s policy. Working days here exclude Sundays only; bank holidays may add days. Also call 1930.', a3 < now); }
      if (k === 'limit') {
        var p = $('#dl-pun').value;
        if (p === 'more') h = card('Time limit for cognizance', 'None', 'Section 514 BNSS sets no limitation for offences punishable with more than three years. Report and act promptly anyway: delay weakens evidence.');
        else { var m = p === 'fine' ? 6 : (p === '1' ? 12 : 36); var lim = new Date(d); lim.setMonth(lim.getMonth() + m); h = card('A court must take cognizance by', longDate(lim), 'Section 514 BNSS: six months for fine-only offences, one year for offences punishable up to one year, three years for those punishable over one and up to three years. The period runs from the offence date, or from when the victim learned of it or of the offender’s identity (Section 515). Courts can condone delay in some cases.', lim < now); }
      }
      if (k === 'arrest') { var t = $('#dl-time').value || '00:00'; var ad = new Date(v + 'T' + t); var dd = new Date(ad.getTime() + 24 * 3600 * 1000); h = card('Must be produced before a magistrate by', dd.toLocaleString('en-IN', { weekday: 'short', day: 'numeric', month: 'long', hour: 'numeric', minute: '2-digit' }), 'Section 58 BNSS: within 24 hours of arrest, excluding the time needed for the journey to the magistrate’s court. Rights at arrest: <a href="' + ROOT + 'guides/your-rights-if-arrested/">read the guide</a>.', dd < now); }
      dout.innerHTML = h;
    });
  }

  /* ================= Refusal letters ================= */
  var rf = $('form[data-tool="refusal"]');
  if (rf) {
    persist(rf, 'fir.refusal');
    var rout2 = $('#ref-out');
    rf.addEventListener('click', function (e) { if (e.target.closest('[data-clear]')) { rf.reset(); store.del('fir.refusal'); } });
    rf.addEventListener('submit', function (e) {
      e.preventDefault();
      var bad = window.FIRvalidate ? window.FIRvalidate(rf) : null; if (bad) { bad.focus(); return; }
      var off = val(rf, 'to') === 'dcp' ? 'The Deputy Commissioner of Police' : 'The Superintendent of Police';
      var area = [val(rf, 'district'), val(rf, 'state')].filter(Boolean).join(', ');
      var dte = val(rf, 'date') ? new Date(val(rf, 'date') + 'T00:00:00').toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric' }) : '____';
      var said = val(rf, 'said') ? ' ' + val(rf, 'said').replace(/\s*\n\s*/g, ' ') : '';
      var sp = ['To,', off + ',', area + '.', '', 'Date: ' + today(), '',
        'Subject: Refusal to register FIR at ' + val(rf, 'ps') + ' Police Station: information under Section 173(4) of the Bharatiya Nagarik Suraksha Sanhita, 2023', '',
        'Respected Sir/Madam,', '',
        '1. I, ' + val(rf, 'name') + (val(rf, 'address') ? ', residing at ' + val(rf, 'address').replace(/\s*\n\s*/g, ', ') : '') + (val(rf, 'phone') ? ', mobile ' + val(rf, 'phone') : '') + ', submit this information under Section 173(4) of the BNSS, 2023.', '',
        '2. On ' + dte + ', I approached ' + val(rf, 'ps') + ' Police Station to give information about the commission of a cognizable offence. In brief:', '', val(rf, 'incident'), '',
        '3. The officer in charge' + (val(rf, 'officer') ? ' (' + val(rf, 'officer') + ')' : '') + ' did not record the information.' + said, '',
        '4. The information discloses a cognizable offence. Section 173(1) of the BNSS requires it to be recorded, and the Supreme Court has held registration of an FIR mandatory in such cases (Lalita Kumari v. Government of Uttar Pradesh, 2013).', '',
        '5. I request that you investigate the case yourself or direct an officer subordinate to you to investigate, as provided in Section 173(4) of the BNSS, and that a copy of the FIR be given to me free of cost under Section 173(2).', '',
        'Enclosures: copy of my written complaint and supporting documents.', '', 'Yours faithfully,', '', '', '(Signature)', val(rf, 'name'), val(rf, 'phone')].join('\n');
      var mag = ['IN THE COURT OF THE CHIEF JUDICIAL MAGISTRATE / JUDICIAL MAGISTRATE FIRST CLASS, ' + (val(rf, 'district') || '____').toUpperCase(), '',
        'Application under Section 175(3) of the Bharatiya Nagarik Suraksha Sanhita, 2023', '',
        val(rf, 'name') + ' .......... Applicant', 'versus', 'State, through the Station House Officer, ' + val(rf, 'ps') + ' Police Station .......... Respondent', '',
        '1. Facts constituting the offence: ' + val(rf, 'incident').replace(/\s*\n\s*/g, ' '), '',
        '2. On ' + dte + ', the applicant gave this information at ' + val(rf, 'ps') + ' Police Station. It was not recorded.' + said, '',
        '3. The applicant then sent the substance of the information to ' + off.replace('The ', 'the ') + ' under Section 173(4) BNSS on [date], by registered post (receipt enclosed). No action has been taken.', '',
        '4. The facts disclose a cognizable offence requiring investigation by the police.', '',
        'PRAYER: The applicant prays that this Court direct the Station House Officer, ' + val(rf, 'ps') + ' Police Station, to register an FIR and investigate the matter in accordance with law.', '',
        'Supported by the affidavit of the applicant (to be attached).', '',
        'Place: ' + (val(rf, 'district') || '____'), 'Date: ____', '', 'Applicant', '',
        '------------------------------------------------------------', 'Note: This is an outline. An advocate or your District Legal Services Authority (free legal aid, call 15100) should finalise it and the affidavit before filing.'].join('\n');
      $('#ref-sp').textContent = sp; $('#ref-mag').textContent = mag;
      rout2.hidden = false; rout2.focus();
      window.scrollTo({ top: rout2.getBoundingClientRect().top + window.scrollY - 90, behavior: 'smooth' });
    });
    rout2.addEventListener('click', function (e) {
      var c = e.target.closest('[data-copy]'), d = e.target.closest('[data-dl]'), p = e.target.closest('[data-act="print"]');
      if (c) copy($('#' + c.getAttribute('data-copy')).textContent, rout2);
      if (d) download($('#' + d.getAttribute('data-dl')).textContent, d.getAttribute('data-dl') === 'ref-sp' ? 'letter-to-sp.txt' : 'magistrate-application-outline.txt');
      if (p) printText($('#ref-sp').textContent, 'Letter to SP');
    });
  }

  /* ================= Cyber fraud checklist ================= */
  var cy = $('[data-tool="cyber"]');
  if (cy) {
    var st = store.get('fir.cyber', { when: '', steps: {}, tx: [] });
    var when = $('#cf-when'), clock = $('#cf-clock'), prog = $('#cf-progress'), cbody = $('#cf-body'), total = $('#cf-total');
    var save = function () { store.set('fir.cyber', st); };
    var tickClock = function () {
      if (!st.when) { clock.hidden = true; return; }
      var mins = Math.floor((Date.now() - new Date(st.when).getTime()) / 60000);
      if (isNaN(mins) || mins < 0) { clock.hidden = true; return; }
      clock.hidden = false;
      if (mins < 60) { clock.className = 'result-card is-urgent'; clock.innerHTML = '<h3>Inside the golden hour</h3><p class="deadline">' + mins + ' min since the fraud</p><p>Call 1930 now if you have not. Banks can still freeze money in the first accounts.</p><a class="btn btn--stamp" href="tel:1930">Call 1930</a>'; }
      else { var hrs = Math.floor(mins / 60); clock.className = 'result-card'; clock.innerHTML = '<h3>Report now, even if time has passed</h3><p class="deadline">' + (hrs < 48 ? hrs + ' hours' : Math.floor(hrs / 24) + ' days') + ' since the fraud</p><p>Money not yet withdrawn can still be frozen. Call 1930 and file on cybercrime.gov.in today.</p>'; }
    };
    var drawSteps = function () {
      var boxes = $$('#cf-steps input[data-step]'), done = 0;
      boxes.forEach(function (b) { b.checked = !!st.steps[b.getAttribute('data-step')]; if (b.checked) done++; });
      prog.textContent = done + ' of ' + boxes.length + ' steps done';
    };
    var drawTx = function () {
      var sum = 0;
      st.tx.sort(function (a, b) { return a.dt < b.dt ? -1 : 1; });
      cbody.innerHTML = st.tx.map(function (t, i) { sum += +t.amt || 0; return '<tr><td>' + esc(dt(t.dt)) + '</td><td>₹' + esc((+t.amt).toLocaleString('en-IN')) + '</td><td>' + esc(t.mode) + '</td><td>' + esc(t.utr) + '</td><td>' + esc(t.to) + '</td><td><button type="button" class="linkbtn" data-rm="' + i + '">Remove</button></td></tr>'; }).join('') || '<tr><td colspan="6" class="empty">No transactions added yet.</td></tr>';
      total.textContent = st.tx.length ? 'Total: ₹' + sum.toLocaleString('en-IN') + ' across ' + st.tx.length + ' transaction' + (st.tx.length > 1 ? 's' : '') : '';
    };
    var summary = function () {
      var lines = ['CYBER FRAUD SUMMARY (prepared on ' + today() + ')', '', 'Fraud started: ' + (st.when ? dt(st.when) : 'not recorded'), '', 'Transactions:'];
      st.tx.forEach(function (t, i) { lines.push((i + 1) + '. ' + dt(t.dt) + ' | Rs ' + t.amt + ' | ' + t.mode + ' | UTR/Ref: ' + (t.utr || '-') + ' | From: ' + (t.from || '-') + ' | To: ' + (t.to || '-')); });
      lines.push('', 'Steps completed:');
      $$('#cf-steps input[data-step]').forEach(function (b) { lines.push((b.checked ? '[x] ' : '[ ] ') + b.parentNode.textContent.trim()); });
      return lines.join('\n');
    };
    when.value = st.when || '';
    when.addEventListener('change', function () { st.when = when.value; save(); tickClock(); });
    $('#cf-steps').addEventListener('change', function (e) { var b = e.target; if (b.dataset.step) { st.steps[b.dataset.step] = b.checked; save(); drawSteps(); } });
    $('#cf-form').addEventListener('submit', function (e) {
      e.preventDefault(); var f = e.target;
      var bad = window.FIRvalidate ? window.FIRvalidate(f) : null; if (bad) { bad.focus(); return; }
      st.tx.push({ dt: f.dt.value, amt: f.amt.value, utr: f.utr.value.trim(), mode: f.mode.value, from: f.from.value.trim(), to: f.to.value.trim() });
      save(); drawTx(); f.reset();
    });
    cbody.addEventListener('click', function (e) { var b = e.target.closest('[data-rm]'); if (b) { st.tx.splice(+b.dataset.rm, 1); save(); drawTx(); } });
    cy.addEventListener('click', function (e) {
      var b = e.target.closest('[data-act]'); if (!b) return; var a = b.dataset.act;
      if (a === 'export') copy(summary(), cy);
      if (a === 'download') download(summary(), 'cyber-fraud-summary.txt');
      if (a === 'clear') { st = { when: '', steps: {}, tx: [] }; store.del('fir.cyber'); when.value = ''; drawSteps(); drawTx(); tickClock(); msg(cy, 'Cleared.'); }
    });
    drawSteps(); drawTx(); tickClock(); setInterval(tickClock, 30000);
  }

  /* ================= Incident timeline ================= */
  var tl = $('[data-tool="timeline"]');
  if (tl) {
    var items = store.get('fir.timeline', []), list = $('#tl-list'), empty = $('#tl-empty');
    var drawTl = function () {
      items.sort(function (a, b) { return a.dt < b.dt ? -1 : 1; });
      list.innerHTML = items.map(function (it, i) {
        var extra = [it.where && 'Where: ' + it.where, it.who && 'Who: ' + it.who, it.wit && 'Witnesses: ' + it.wit, it.evi && 'Evidence: ' + it.evi].filter(Boolean);
        return '<li><time>' + esc(dt(it.dt)) + '</time><p style="margin:.2rem 0">' + esc(it.what) + '</p>' + (extra.length ? '<p class="small muted" style="margin:0 0 .3rem">' + esc(extra.join(' | ')) + '</p>' : '') + '<button type="button" class="linkbtn" data-rm="' + i + '">Remove</button></li>';
      }).join('');
      empty.hidden = items.length > 0;
    };
    var asText = function () {
      return ['INCIDENT TIMELINE (prepared on ' + today() + ')', ''].concat(items.map(function (it, i) {
        return (i + 1) + '. ' + dt(it.dt) + '\n   ' + it.what.replace(/\n/g, '\n   ') + (it.where ? '\n   Where: ' + it.where : '') + (it.who ? '\n   Who: ' + it.who : '') + (it.wit ? '\n   Witnesses: ' + it.wit : '') + (it.evi ? '\n   Evidence: ' + it.evi : '');
      })).join('\n\n');
    };
    $('#tl-form').addEventListener('submit', function (e) {
      e.preventDefault(); var f = e.target;
      var bad = window.FIRvalidate ? window.FIRvalidate(f) : null; if (bad) { bad.focus(); return; }
      items.push({ dt: f.dt.value, what: f.what.value.trim(), where: f.where.value.trim(), who: f.who.value.trim(), wit: f.wit.value.trim(), evi: f.evi.value.trim() });
      store.set('fir.timeline', items); drawTl(); f.reset();
    });
    list.addEventListener('click', function (e) { var b = e.target.closest('[data-rm]'); if (b) { items.splice(+b.dataset.rm, 1); store.set('fir.timeline', items); drawTl(); } });
    tl.addEventListener('click', function (e) {
      var b = e.target.closest('[data-act]'); if (!b) return; var a = b.dataset.act;
      if (a === 'export') copy(asText(), tl);
      if (a === 'download') download(asText(), 'incident-timeline.txt');
      if (a === 'print') printText(asText(), 'Incident timeline');
      if (a === 'clear') { items = []; store.del('fir.timeline'); drawTl(); msg(tl, 'Cleared.'); }
    });
    drawTl();
  }

  /* ================= Donate tiers ================= */
  var tiers = $$('[data-tier]');
  if (tiers.length) {
    tiers.forEach(function (b) {
      b.addEventListener('click', function () {
        var amt = $('#d-amt'); if (amt) amt.value = b.getAttribute('data-tier');
        var box = $('#pay-box'); if (box) { window.scrollTo({ top: box.getBoundingClientRect().top + window.scrollY - 90, behavior: 'smooth' }); setTimeout(function () { $('#d-name') && $('#d-name').focus(); }, 400); }
      });
    });
    var pl = $('#pay-links'), btns = [];
    if (PAY.upi) btns.push('<a class="btn" href="upi://pay?pa=' + encodeURIComponent(PAY.upi) + '&pn=FiR.in&cu=INR">Pay by UPI</a>');
    if (PAY.razorpay) btns.push('<a class="btn" href="' + PAY.razorpay + '" rel="noopener" target="_blank">Pay by card or UPI</a>');
    if (PAY.paypal) btns.push('<a class="btn btn--ghost" href="' + PAY.paypal + '" rel="noopener" target="_blank">PayPal (international)</a>');
    if (PAY.bmc) btns.push('<a class="btn btn--ghost" href="' + PAY.bmc + '" rel="noopener" target="_blank">Buy us a coffee</a>');
    if (pl && btns.length) pl.innerHTML = '<p class="tool-actions" style="margin-top:0">' + btns.join('') + '</p>';
  }

  /* ================= Practice quiz ================= */
  var quiz = $('#quiz');
  if (quiz) {
    $('[data-quiz-check]', quiz).addEventListener('click', function () {
      var qs = $$('.quiz-q', quiz), right = 0;
      qs.forEach(function (q) {
        var pick = q.querySelector('input:checked'), ok = pick && +pick.value === +q.getAttribute('data-ans');
        if (ok) right++;
        q.classList.toggle('is-right', !!ok); q.classList.toggle('is-wrong', !ok);
        var ex = $('.exp', q); ex.hidden = false; ex.textContent = (ok ? 'Correct. ' : (pick ? 'Not quite. ' : 'Not answered. ')) + ex.textContent.replace(/^(Correct\. |Not quite\. |Not answered\. )/, '');
      });
      $('[data-quiz-score]', quiz).textContent = right + ' / ' + qs.length;
    });
  }
})();
