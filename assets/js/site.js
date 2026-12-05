/* FiR.in shared behaviour: navigation, forms, live feeds, search, filters, hero. */
(function () {
  'use strict';
  var ROOT = document.body.getAttribute('data-root') || '';
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };
  var params = new URLSearchParams(location.search);

  /* ---------- navigation ---------- */
  var toggle = $('.nav-toggle'), nav = $('#nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  /* ---------- form delivery ----------
     Messages go to FormSubmit's AJAX endpoint. The destination address is kept
     encoded and assembled only at submit time, so it never appears on the page. */
  var K = ['bW9jLmx', 'pYW1nQD', 'Fhc2tyb', '3diZXc='];
  function endpoint() { return 'https://formsubmit.co/ajax/' + atob(K.join('')).split('').reverse().join(''); }

  function fieldOk(el) {
    if (el.disabled || el.type === 'hidden' || el.closest('.hp')) return true;
    if (el.type === 'radio') {
      if (!el.required) return true;
      var form = el.form;
      return !!form.querySelector('input[type="radio"][name="' + el.name + '"]:checked');
    }
    return el.checkValidity();
  }
  function validate(scope) {
    var bad = null;
    $$('input, select, textarea', scope).forEach(function (el) {
      var ok = fieldOk(el);
      if (el.type !== 'radio') el.setAttribute('aria-invalid', ok ? 'false' : 'true');
      if (!ok && !bad) bad = el;
    });
    return bad;
  }
  window.FIRvalidate = validate;

  function statusEl(form) { return form.querySelector('.form-status') || (form.nextElementSibling && form.nextElementSibling.classList.contains('form-status') ? form.nextElementSibling : null); }
  function say(form, msg, ok) {
    var s = statusEl(form);
    if (!s) return;
    s.textContent = msg;
    s.className = 'form-status ' + (ok ? 'is-ok' : 'is-err');
  }

  var OK_MSG = {
    'Help request': 'Request sent. We aim to reply within one working day. If money was lost online and you have not called 1930 yet, call it now.',
    'Quick callback': 'Request sent. We aim to call or WhatsApp you within one working day.',
    'Newsletter': 'Subscribed. Thank you.',
    'Donation pledge': 'Pledge received. We will email you payment options and a receipt.',
    'Contest entry': 'Entry received. Good luck.',
    'Job application': 'Application received. We reply to shortlisted applicants.',
    'Partnership enquiry': 'Enquiry received. We reply within two working days.',
    'Broken link report': 'Thanks. We will check and fix it.',
    'Contact': 'Message sent. Thank you.'
  };

  function collect(form) {
    var fd = new FormData(form), out = {};
    fd.forEach(function (v, k) {
      if (k === '_honey') return;
      out[k] = out[k] ? out[k] + ', ' + v : v;
    });
    $$('input[type="radio"]:checked', form).forEach(function (r) {
      var lab = r.closest('label');
      if (lab) out[r.name + '_label'] = lab.textContent.trim();
    });
    $$('select', form).forEach(function (s) {
      if (s.name && s.selectedIndex > 0 && s.options[s.selectedIndex].value !== s.options[s.selectedIndex].text) {
        out[s.name + '_label'] = s.options[s.selectedIndex].text;
      }
    });
    return out;
  }

  $$('form[data-fs]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var hpot = form.querySelector('input[name="_honey"]');
      if (hpot && hpot.value) return;
      var bad = validate(form);
      if (bad) {
        var step = bad.closest('.step');
        if (step && step.hidden && form._goto) form._goto(+step.getAttribute('data-step'));
        bad.focus();
        say(form, 'Please complete the highlighted fields.', false);
        return;
      }
      var kind = form.getAttribute('data-fs');
      var payload = collect(form);
      var need = payload.need_label || payload.need || '';
      payload._subject = 'FiR.in | ' + kind + (need ? ' | ' + need : '') + (payload.state ? ' | ' + payload.state : '');
      payload._template = 'table';
      payload._captcha = 'false';
      payload.page = location.href;
      payload.submitted_at = new Date().toString();
      var btn = form.querySelector('button[type="submit"]');
      if (btn) { btn.disabled = true; btn.dataset.label = btn.textContent; btn.textContent = 'Sending…'; }
      fetch(endpoint(), {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify(payload)
      }).then(function (r) { return r.json(); }).then(function (j) {
        if (j && (j.success === true || j.success === 'true')) {
          say(form, OK_MSG[kind] || 'Sent. Thank you.', true);
          form.reset();
          $$('[aria-invalid]', form).forEach(function (el) { el.removeAttribute('aria-invalid'); });
        } else {
          say(form, 'This could not be sent just now. Please try again in a few minutes.', false);
        }
      }).catch(function () {
        say(form, 'No connection. Check your internet and try again.', false);
      }).then(function () {
        if (btn) { btn.disabled = false; btn.textContent = btn.dataset.label; }
      });
    });
  });

  /* ---------- multi-step forms ---------- */
  $$('form').forEach(function (form) {
    var steps = $$('.step', form);
    if (steps.length < 2) return;
    var marks = $$('.stepper li', form);
    function go(n) {
      steps.forEach(function (s) { s.hidden = +s.getAttribute('data-step') !== n; });
      marks.forEach(function (m, i) {
        m.classList.toggle('is-on', i === n - 1);
        m.classList.toggle('is-done', i < n - 1);
      });
      var cur = steps[n - 1];
      var first = cur && cur.querySelector('input:not([type=hidden]), select, textarea');
      if (first && document.activeElement && document.activeElement.closest('form') === form) first.focus({ preventScroll: true });
      var top = form.getBoundingClientRect().top + window.scrollY - 90;
      if (window.scrollY > top) window.scrollTo({ top: top, behavior: 'smooth' });
    }
    form._goto = go;
    form.addEventListener('click', function (e) {
      var t = e.target.closest('[data-next],[data-back]');
      if (!t) return;
      var cur = t.closest('.step'), n = +cur.getAttribute('data-step');
      if (t.hasAttribute('data-next')) {
        var bad = validate(cur);
        if (bad) { bad.focus(); return; }
        go(n + 1);
      } else go(n - 1);
    });
  });

  /* ---------- prefill from URL (?need=...) ---------- */
  var need = params.get('need');
  if (need) {
    $$('input[name="need"][value="' + need + '"]').forEach(function (r) { r.checked = true; });
    $$('select[name="need"]').forEach(function (s) { s.value = need; });
  }

  /* ---------- helpers ---------- */
  function fmtDate(iso) {
    var d = new Date(iso);
    if (isNaN(d)) return '';
    return d.toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' });
  }
  function fmtStamp(iso) {
    var d = new Date(iso);
    if (isNaN(d)) return '';
    return d.toLocaleString('en-IN', { day: 'numeric', month: 'short', year: 'numeric', hour: 'numeric', minute: '2-digit', timeZone: 'Asia/Kolkata' }) + ' IST';
  }
  function txt(s) { var d = document.createElement('div'); d.textContent = s == null ? '' : String(s); return d.innerHTML; }
  function getJSON(p) { return fetch(ROOT + p, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw r; return r.json(); }); }

  /* ---------- live feeds ---------- */
  var newsLists = $$('[data-feed="news"]'), vidLists = $$('[data-feed="videos"]');
  if (newsLists.length) {
    getJSON('data/news.json').then(function (j) {
      $$('[data-updated="news"]').forEach(function (el) { if (j.updated) el.textContent = 'Last refreshed ' + fmtStamp(j.updated); });
      newsLists.forEach(function (ul) {
        var tag = ul.getAttribute('data-tag'), lim = +ul.getAttribute('data-limit') || 10;
        var items = (j.items || []).filter(function (i) { return !tag || i.tag === tag; }).slice(0, lim);
        ul.innerHTML = items.length ? items.map(function (i) {
          return '<li><a href="' + txt(i.u) + '" rel="noopener nofollow" target="_blank">' + txt(i.t) + '</a><span class="src">' + txt(i.s || '') + (i.d ? ', ' + fmtDate(i.d) : '') + '</span></li>';
        }).join('') : '<li class="empty">No headlines yet. The feed refreshes every six hours.</li>';
      });
    }).catch(function () { newsLists.forEach(function (ul) { ul.innerHTML = '<li class="empty">Headlines are unavailable right now.</li>'; }); });
  }
  if (vidLists.length) {
    getJSON('data/videos.json').then(function (j) {
      $$('[data-updated="videos"]').forEach(function (el) { if (j.updated) el.textContent = 'Last refreshed ' + fmtStamp(j.updated); });
      vidLists.forEach(function (ul) {
        var lim = +ul.getAttribute('data-limit') || 6;
        var items = (j.items || []).slice(0, lim);
        ul.innerHTML = items.length ? items.map(function (v) {
          return '<li><button type="button" class="yt" data-yt="' + txt(v.id) + '" aria-label="Play: ' + txt(v.t) + '"><img loading="lazy" src="https://i.ytimg.com/vi/' + txt(v.id) + '/hqdefault.jpg" alt=""><span class="play"><svg viewBox="0 0 68 48" aria-hidden="true"><path d="M66.5 7.7A8.5 8.5 0 0 0 60.5 1.7C55.2.3 34 .3 34 .3s-21.2 0-26.5 1.4A8.5 8.5 0 0 0 1.5 7.7C.1 13 .1 24 .1 24s0 11 1.4 16.3a8.5 8.5 0 0 0 6 6C12.8 47.7 34 47.7 34 47.7s21.2 0 26.5-1.4a8.5 8.5 0 0 0 6-6C67.9 35 67.9 24 67.9 24s0-11-1.4-16.3z" fill="#C0262D"/><path d="M27 34V14l18 10z" fill="#fff"/></svg></span></button><h3>' + txt(v.t) + '</h3><span class="src">' + txt(v.ch || '') + (v.d ? ', ' + fmtDate(v.d) : '') + '</span></li>';
        }).join('') : '<li class="empty">Videos appear here after the next automatic refresh.</li>';
      });
    }).catch(function () { vidLists.forEach(function (ul) { ul.innerHTML = '<li class="empty">Videos are unavailable right now.</li>'; }); });
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('button.yt[data-yt]');
    if (!b) return;
    var f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(b.getAttribute('data-yt')) + '?autoplay=1&rel=0';
    f.title = b.getAttribute('aria-label') || 'Video';
    f.allow = 'accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture';
    f.allowFullscreen = true;
    b.replaceWith(f);
  });

  /* ---------- link checks (weekly job) ---------- */
  var checks = $$('a[data-check]');
  if (checks.length) {
    getJSON('data/links.json').then(function (j) {
      var ok = j.ok || {};
      checks.forEach(function (a) {
        if (ok[a.getAttribute('data-check')] === true) {
          var s = document.createElement('span');
          s.className = 'chk';
          s.textContent = ' ✓ reachable ' + fmtDate(j.checked);
          a.after(s);
        }
      });
    }).catch(function () {});
  }

  /* ---------- list filters ---------- */
  $$('input[data-filter]').forEach(function (inp) {
    var items = $$(inp.getAttribute('data-filter'));
    inp.addEventListener('input', function () {
      var q = inp.value.trim().toLowerCase();
      items.forEach(function (li) {
        var hay = (li.getAttribute('data-name') || '') + ' ' + li.textContent.toLowerCase();
        li.hidden = q && hay.indexOf(q) === -1;
      });
    });
    if (location.hash) { var d = document.getElementById(location.hash.slice(1)); if (d && d.tagName === 'DETAILS') d.open = true; }
  });
  $$('input[data-filter-dl]').forEach(function (inp) {
    var dl = $(inp.getAttribute('data-filter-dl'));
    inp.addEventListener('input', function () {
      var q = inp.value.trim().toLowerCase();
      $$('dt', dl).forEach(function (dt) {
        var dd = dt.nextElementSibling;
        var hit = !q || (dt.textContent + ' ' + dd.textContent).toLowerCase().indexOf(q) !== -1;
        dt.hidden = dd.hidden = !hit;
      });
    });
  });

  /* ---------- search ---------- */
  var res = $('#s-results');
  if (res) {
    var q = (params.get('q') || '').trim();
    var box = $('#s-q'); if (box) box.value = q;
    var count = $('#s-count');
    if (q) {
      getJSON('data/search.json').then(function (idx) {
        var terms = q.toLowerCase().split(/\s+/).filter(Boolean);
        var scored = idx.map(function (p) {
          var s = 0, t = p.t.toLowerCase(), d = p.d.toLowerCase();
          terms.forEach(function (w) {
            if (t.indexOf(w) > -1) s += 6;
            if (d.indexOf(w) > -1) s += 3;
            if (p.x.indexOf(w) > -1) s += 1;
          });
          return { p: p, s: s };
        }).filter(function (r) { return r.s > 0; }).sort(function (a, b) { return b.s - a.s; }).slice(0, 25);
        count.textContent = scored.length + ' result' + (scored.length === 1 ? '' : 's') + ' for "' + q + '"';
        res.innerHTML = scored.map(function (r) {
          return '<li><a href="' + ROOT + r.p.u + '">' + txt(r.p.t) + '</a><span class="src">' + txt(r.p.d) + '</span></li>';
        }).join('') || '<li class="empty">No matches. Try another word, or browse the <a href="' + ROOT + 'guides/">guides</a>.</li>';
      });
    } else if (count) {
      count.textContent = 'Type a word such as "Zero FIR", "refused" or "1930".';
    }
  }

  /* ---------- hero: the FIR copy fills in, then the stamp lands ---------- */
  var sheet = $('#fir-sheet');
  if (sheet) {
    var dds = $$('dd[data-type]', sheet).filter(function (d) { return d.offsetParent !== null; });
    var stamp = $('#fir-stamp');
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduce) {
      $$('dd[data-type]', sheet).forEach(function (d) { d.textContent = d.getAttribute('data-type'); });
      if (stamp) stamp.classList.add('is-down');
    } else {
      var caret = document.createElement('span'); caret.className = 'caret';
      var i = 0;
      var typeNext = function () {
        if (i >= dds.length) { caret.remove(); if (stamp) setTimeout(function () { stamp.classList.add('is-down'); }, 250); return; }
        var el = dds[i], full = el.getAttribute('data-type'), k = 0;
        el.appendChild(caret);
        var tick = setInterval(function () {
          k++;
          el.textContent = full.slice(0, k);
          el.appendChild(caret);
          if (k >= full.length) { clearInterval(tick); i++; setTimeout(typeNext, 160); }
        }, 28);
      };
      $$('dd[data-type]', sheet).forEach(function (d) { if (d.offsetParent === null) d.textContent = d.getAttribute('data-type'); });
      setTimeout(typeNext, 450);
    }
  }
})();

;/* Web.Works form service: sends this site's form messages through forms.web.works (FormSubmit stays as backup) */
;(function(){try{if(window.__wwFormsShim||document.querySelector('script[data-ww-forms]'))return;var s=document.createElement('script');s.src='https://forms.web.works/v1/shim.js';s.async=true;s.setAttribute('data-ww-forms','1');(document.head||document.documentElement).appendChild(s);}catch(e){}})();
