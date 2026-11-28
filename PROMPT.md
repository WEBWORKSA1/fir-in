# FiR.in: idea, numbers and phase-wise build prompt

## 1. The idea

**FiR.in = "File it right."** India's independent, plain-language guide to the First Information Report: how to file one, what police must do, what to do when they don't, and what happens next, with free tools that do the paperwork and a consented help desk that turns urgent visitors into revenue.

"FIR" in India means one thing to almost everyone: the police report. The .in extension matches the audience exactly. The fir-tree reading is irrelevant at Indian search volumes.

### Why this idea, in numbers

| Signal | Number | Source |
|---|---|---|
| Cognizable crimes registered in India, 2023 | 62.41 lakh (+7.2%) | NCRB, Crime in India 2023 |
| Theft cases, 2023 | 6.89 lakh | NCRB |
| Crimes against women, 2023 | 4.48 lakh | NCRB |
| Cyber crime portal complaints, 2025 | 24.02 lakh; ₹22,495 crore reported lost | MHA reply to Parliament |
| Money saved by the 1930 system since 2021 | ₹8,189 crore across 23.61 lakh complaints | MHA |
| Seniors and women reporting financial cyber fraud, 2025 | 1.03 lakh and 4.63 lakh | MHA, Rajya Sabha, Aug 2026 |
| New procedure law in force | BNSS from 1 July 2024 (FIR moved from S.154 CrPC to S.173 BNSS) | MHA |

Every FIR is a person who must act today, and most of them search first. The 2024 switch to BNS/BNSS made most existing FIR content online outdated, which is an SEO opening.

### Revenue model (assumptions labelled)

| Stream | Mechanism | Month-12 model (assumption) |
|---|---|---|
| Consented lead routing (main engine) | 3-step "Get help" funnel; requests routed to one partner: legal-services companies, insurers, CCTV/security installers, document and verification services. Free legal aid referrals earn nothing but build trust. | 150k sessions × 1.2% = 1,800 requests; ~1,000 monetisable × ₹150–400 = **₹2.5–3.5 lakh/mo** |
| Google AdSense (floor) | Auto ads on ~45 indexable content and tool pages | 330k pageviews × $1–2.5 RPM = **$330–825/mo** |
| Sponsorships | Labelled sponsored guides, homepage partner, contest title sponsor, newsletter | 3 sponsors × ₹15–30k = **₹45–90k/mo** |
| Training (B2B) | Cyber-safety and POSH sessions for RWAs, schools, companies | 2 × ₹25k = **₹50k/mo** |
| Donations | Supporter tiers; funds translations, contests, prizes | Small; credibility more than cash |

Conclusion: AdSense alone is a hobby income at Indian legal RPMs. Post-crime commerce (security, insurance, legal services) is the business.

### Flaws, named

1. **Bar Council Rule 36.** In July 2024 the Madras High Court directed action against lawyers soliciting work through online platforms, and the BCI sent cease-and-desist notices to Quikr, Sulekha, Justdial and Grotal. FiR.in therefore never lists, ranks, rates or prices advocates, and does not sell leads to individual advocates. Legal leads go to legal-services companies, which carry their own compliance risk; diversify away from them.
2. **YMYL scrutiny.** Legal content is reviewed hard by Google and AdSense. Every guide cites primary sources, shows a review date and carries a disclaimer. Aggregated news and video pages are `noindex` so the site is judged on original content.
3. **You cannot outrank police portals for navigational queries** ("UP police e-FIR"). Win the informational ones ("police refused FIR what to do", "zero FIR", "FIR format for mobile theft").
4. **Cyber-fraud victims are poor lead material and a scam magnet.** Monetise them only through ads and awareness sponsors; never route them to "recovery" services.
5. **Static hosting limits.** FormSubmit delivers by email only; no CRM or partner portal. Add a backend (Supabase or Firebase) once volume justifies it.
6. **Must never look official.** No emblems, no police insignia, a persistent "independent, not a government website" strip. Impersonation would kill AdSense and invite legal trouble.

### Safe path vs bold path

- **Safe (this build):** content + tools + AdSense + consented lead routing + sponsorships.
- **Bold:** two B2B products on the same traffic. (a) **Incident-to-claim** packs for insurers: theft or accident FIR guidance plus a document checklist, sold per claim or as a white-label widget. (b) **Cyber first-response subscriptions** for housing societies, colleges and companies (₹10–50k a year): training, a branded copy of the checklist, and a WhatsApp route-finder bot. Plus Hindi first, then Marathi, Tamil, Telugu and Bengali, to roughly triple reach.

---

## 2. Phase-wise build prompt

Use these prompts as-is with any capable coding agent to rebuild or extend the site.

### Phase 0: Research and positioning
> Open and read at least 38 world-class sites in this niche directly: Indian police and government portals (Digital Police, Delhi, UP, Kerala, Haryana police, NCRP, NALSA, NHRC, Sanchar Saathi, CPGRAMS, National Consumer Helpline, eCourts), Indian legal publishers and marketplaces (Nyaaya, Indian Kanoon, iPleaders, LiveLaw, Bar & Bench, Vakilsearch, LawRato, LegalKart, MyAdvo, Legal Service India), and global leaders (FindLaw, Justia, Avvo, LegalMatch, LawInfo, Nolo, Rocket Lawyer, LegalZoom, IC3, Action Fraud, police.uk, Crimestoppers, Victim Support, Citizens Advice, LawHelp, Scamwatch). Record what each actually does, its navigation, tools, forms, monetisation and design. Write RESEARCH.md with a table and a "gaps nobody fills" section. Position FiR.in as the independent guide to the whole FIR journey, never as a police service.

### Phase 1: Foundation
> Build a static multi-page site that runs on GitHub Pages (free plan) from the main branch root. Generate pages from one Python script (`scripts/build.py`) with a shared head, header, footer and page registry; use relative links everywhere so it works on `<user>.github.io/<repo>/` and on `fir.in`. On every page include: the AdSense script `<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6620975821265271" crossorigin="anonymous"></script>` in `<head>`; a top bar reading "Contact, if you are interested in this website/domain name/Sponsorship/Advertisement/Partnership" linked to https://web.works/contact (never show "web.works" as visible text); a persistent strip saying the site is independent and not a government website, with 112 and 1930. Add canonical, Open Graph and JSON-LD (Organization, WebSite with SearchAction, Article, FAQPage, BreadcrumbList, WebApplication), sitemap.xml, robots.txt, ads.txt (`google.com, pub-6620975821265271, DIRECT, f08c47fec0942fa0`), .nojekyll and a 404 page that works under a project path.

### Phase 2: Design system
> Ground the look in the FIR document itself: register paper, carbon-copy blue and a rubber stamp. Palette: paper #F2F4EF, sheet #FFFFFF, ink #1A2233, carbon #2D3FA0, stamp red #C0262D (urgent items only: 1930, deadlines), highlighter #F6DF5A for rights, rule #CCD6C8. Type: Archivo (variable width) for display, IBM Plex Sans with Plex Sans Devanagari for text (Hindi terms render properly), IBM Plex Mono only for typed form entries. One signature moment: a hero FIR sheet whose fields type in, then a "COPY GIVEN FREE, Section 173(2) BNSS" stamp lands; respect reduced motion. Left-aligned layouts, ruled lists instead of card grids, numbered markers only for true sequences, visible focus, 360 px mobile, a sticky mobile dock ("Get help" and "Call 1930"). Never use government emblems, police insignia or the tricolour as decoration.

### Phase 3: Core content (AdSense-grade, original)
> Write 18 original guides from primary sources (BNSS, BNS, BSA on India Code; Supreme Court rulings such as Lalita Kumari, Youth Bar Association, Arnesh Kumar, Priyanka Srivastava, D.K. Basu; official portals): what an FIR is, how to file, e-FIR, Zero FIR, police refusal remedies, FIR copy and status, cyber fraud first hour, digital arrest scam, lost phone or documents, NCR, FIR filed against you, protections for women, after the FIR, IPC-to-BNS sections, complaint to a magistrate, road accidents, evidence checklist, rights at arrest. Each guide: "In short" takeaways, steps for sequences, section references, a review date, sources, related guides, a help CTA and a disclaimer. Add a 30-question FAQ, a 40-term glossary, a national helplines page and a directory of all 36 state/UT police portals.

### Phase 4: Tools (traffic and conversion engine)
> Build browser-only tools that save to localStorage and never send data: an FIR draft builder (three steps, outputs a complete letter to the SHO citing Section 173 BNSS, requesting a free copy and a Zero FIR if outside jurisdiction, with an acknowledgement block; copy, print, download); a "Which route?" complaint finder (FIR, e-FIR, lost report, 1930, 181, 1098, consumer helpline, CPGRAMS, NHRC) with a danger check that surfaces 112; an IPC-to-BNS section finder with cognizable and bailable filters; a deadline calculator (e-FIR 3-day signature, 14-day preliminary enquiry, 90-day progress update, Section 514 limitation, RBI bank-reporting windows, 24-hour magistrate production); a refusal letter generator (Section 173(4) letter to SP/DCP plus a Section 175(3) magistrate outline); a cyber fraud checklist with a golden-hour timer and transaction log; and an incident timeline. Add site-wide search from a generated JSON index.

### Phase 5: Lead generation (the money section)
> A dedicated `/get-help/` page with a 3-step form: need (police won't register, online fraud, FIR against me, help drafting, case stuck, woman or child safety, theft with security and insurance, lost documents, road accident, business verification or POSH) → details (state, city, when, FIR status, money involved, language, short description with a warning not to share OTPs) → contact (name, WhatsApp, optional email, call time, explicit consent to share with one partner, optional alerts opt-in). Pre-select the need from page context (`?need=refused`). Add a quick callback form on the homepage and guide CTAs to the funnel, a sticky mobile CTA, and trust lines: free for victims, no lawyer rankings, no recovery agents, one partner at most.

### Phase 6: Monetisation and support
> Pages for Partner or advertise (rate card: sponsored guide, category lead partner from ₹150 per lead, homepage partner, contest sponsor, awareness campaigns, newsletter; rules: no advocate ads or ratings under BCI Rule 36, no recovery services, labelled placements), Donate (tiers ₹199/₹499/₹1,999/₹9,999 with $ equivalents for operations, promotion, hiring and prizes; pledge form plus configurable UPI, Razorpay and PayPal links in one JS object), Contests (monthly quiz championship, 60-second explainer video, poster and essay contests; free, skill-based, sponsor-funded prize pools; a working 10-question practice quiz), and Careers (legal writers, regional translators, video creators, help-desk coordinators, partnerships, campus ambassadors, trainers).

### Phase 7: Forms and privacy
> All forms post to FormSubmit's AJAX endpoint for the single owner email, webworksa1@gmail.com, assembled at submit time from an encoded value so it never appears in page text, markup or link targets. Add a honeypot, required consent, inline success and error states, disabled buttons while sending and a no-JavaScript notice. The privacy policy covers browser-only tools, FormSubmit processing, AdSense cookies and opt-out, YouTube privacy-enhanced embeds, retention and DPDP Act 2023 rights.

### Phase 8: Automation (self-updating)
> A GitHub Actions workflow on push, every six hours and on demand: fetch Google News RSS for FIR, police, BNSS and cyber-fraud queries (filtering distressing headlines), pull the latest uploads from verified YouTube channels (CyberDost, I4C) plus filtered topic searches from police and legal channels, run a weekly reachability check of every state portal link (green tick on the directory), bump sitemap dates, commit, mirror main to gh-pages, and try to point Pages at main. Pages render the data client-side with graceful empty states.

### Phase 9: Compliance and AdSense readiness
> About, contact, privacy, terms, disclaimer, editorial policy and a trademark and copyright disclosure: "FIR" is a generic legal term used descriptively; no affiliation with any police force, ministry, court, NCRB, I4C, CCTNS, any e-FIR app or any work titled "F.I.R."; third-party names belong to their owners; no emblems or insignia. Mark aggregated pages `noindex`. Connect the custom domain only once DNS is ready, then apply to AdSense from fir.in and enable Google's consent message for EEA/UK visitors.

### Phase 10: QA and growth
> Check every page for the AdSense tag, the top bar, working relative links, zero exposed email, valid JSON-LD, tool outputs against worked examples, 360 px layouts, keyboard navigation and contrast. Then grow: Hindi versions of the top 10 pages, state-specific "how to file an e-FIR in <state>" guides as each portal is verified, a WhatsApp route-finder bot, a partner portal with a database, and the insurer and housing-society B2B products.
