# FiR.in

**File it right.** An independent, plain-language guide to the First Information Report (FIR) in India: how to file, Zero FIR, e-FIR, your free copy, what to do when police refuse, cyber fraud first steps, rights at arrest, and a directory of all 36 state and UT police portals. Free browser-only tools, a consented help-desk funnel, and Google AdSense.

Not a government or police website. It does not register FIRs.

## Structure

| Path | What it is |
|---|---|
| `scripts/build.py` | Static site generator: wraps every page in the shared layout (AdSense tag, top contact bar, SEO, JSON-LD) and writes HTML to the repo root |
| `src/guides.py` | 18 long-form guides |
| `src/data.py` | States, helplines, IPC-to-BNS sections, FAQ, glossary, quiz |
| `src/pages.py`, `src/tools.py` | Page and tool bodies |
| `assets/css/site.css` | Design system |
| `assets/js/site.js` | Navigation, forms (FormSubmit AJAX), multi-step forms, feeds, search, hero |
| `assets/js/tools.js` | Draft builder, route finder, section finder, deadline calculator, refusal letters, cyber checklist, timeline, donate, quiz |
| `scripts/refresh.py` | Refreshes `data/news.json`, `data/videos.json`, `data/links.json` and sitemap dates |
| `.github/workflows/refresh.yml` | Runs the refresh on push, every 6 hours and on demand; commits data; mirrors `main` to `gh-pages` |
| `RESEARCH.md` | The 38 sites read directly and what was taken from each |
| `PROMPT.md` | The idea, numbers, revenue model, flaws, and the phase-wise build prompt |

## Build

```bash
python3 scripts/build.py      # regenerate all HTML, search index, sitemap, robots, ads.txt
python3 scripts/refresh.py    # optional: refresh live data locally (needs internet)
```

Edit content in `src/`, run the build, commit. The workflow handles live data.

## Forms

All forms post to FormSubmit's AJAX endpoint. The owner address is assembled only at submit time and never appears in page text or markup. The first submission triggers FormSubmit's one-time activation email; click it once and forms deliver from then on.

## Payments

Donation buttons appear when links are added to the `PAY` object at the top of `assets/js/tools.js` (UPI ID, Razorpay link, PayPal link). Until then the page uses a pledge form.

## Hosting

GitHub Pages, free plan. The workflow mirrors `main` to `gh-pages` and tries to point Pages at `main`. To serve from `main` directly: Settings → Pages → Branch `main` / `(root)`.

Custom domain `fir.in`: add a `CNAME` file containing `fir.in` and point DNS to GitHub Pages (A records 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153), then apply to AdSense from fir.in.

## Trademark and copyright

"FIR" is the common abbreviation for First Information Report, used descriptively. No affiliation with any police force, government body, court, NCRB, I4C, CCTNS, any state e-FIR system, or any work titled "F.I.R.". See `/trademark/`. © 2026 FiR.in.
