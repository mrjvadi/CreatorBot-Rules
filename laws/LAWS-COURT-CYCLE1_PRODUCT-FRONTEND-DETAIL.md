# Court cycle 1 detail — product and frontend laws

Detail for `LAWS-COURT-CYCLE1.md`: court provenance, the evidence as found on 2026-12-31 (a dated snapshot, not current state), the proving test, rollback and related laws for each product, growth, privacy, subscription and frontend/panel law. The rule itself lives in the main file; open this file when implementing or testing one of these laws.

**LAW-PRODUCT-01 — Activation is first real value; no mock product in normal mode**

- Status: approved 2026-12-31, court cycle 1 (proposal P-25, jury 22-2).

- Evidence: storeCatalog mergeCatalog built demoPlans and Store, NewBot
  and StoreProduct always called it, so mock data could enter the real
  page; no activation event was defined.

- Test: unit test of mergeCatalog with an empty server catalog in normal
  mode returns no demo plan; test journey creates a bot with fake data and
  records checklist and activation event.

- Related: LAW-WEBPROJ-04, LAW-SYNC-01, LAW-MONEY-01, LAW-CREATE-01,
  LAW-FE-DEMO-01.

**LAW-GROWTH-01 — Subscription growth only; fake members and mass extraction are forbidden**

- Status: approved 2026-12-31, court cycle 1 (proposal P-26, jury 21-3).

- Evidence: customer-growth-core.md recorded referral percent, CPA
  network, fake SMM members and extraction with their risks, and the
  owner's decision at its end: subscription sales only, no intermediary.

- Test: anti-fraud referral test with fake data (self-referral and referral
  loops earn nothing); scan proves no new payment path outside
  kit/payments and botpay.

- Related: LAW-MONEY-01, LAW-PAY-01, LAW-SOURCE-01, LAW-PRODUCT-01.

**LAW-PRIVACY-01 — Per-bot data inventory, retention, deletion, privacy policy, scoped Nil**

- Status: approved 2026-12-31, court cycle 1 (proposals P-28 and review-2 proposal 7, jury 23-1 and 22-2).

- Evidence: Telegram developer terms require Stars for digital goods
  inside bots, a privacy policy per bot, deletion on request, encryption
  at rest, and forbid mass scraping; no bot had a registered privacy
  policy in the laws; log lines next to token/secret were frequent.

- Test: compliance checklist for all 17 bots against the Telegram terms
  with evidence; delete a test tenant across services, cache and backup;
  Nil cannot read another ticket; test logs contain no message text or
  secret; /terms, /paysupport and /support checked with fake data.

- Related: LAW-PAY-01, LAW-MONEY-01, LAW-TENANT-01, LAW-CREATE-01,
  LAW-DAFTAR-01, LAW-BACKUP-01, LAW-WEBPROJ-07.

**LAW-SUBSCRIPTION-01 — One PriceSet, versioned price catalog, explicit subscription state machine**

- Status: approved 2026-12-31, court cycle 1 (review-2 proposal 10, jury 24-0).

- Evidence: PriceSet existed only in bot-wiring-existing (24 hits in 13
  files) and 0 in every other tree, so the no-real-price guard was not one
  truth across paths.

- Test: with PriceSet=false all 17 bots, web and Creator refuse a sale;
  illegal state transitions are refused; period end and grace change
  access exactly on time under a fake clock.

- Related: LAW-MONEY-01, LAW-PAY-01, LAW-SYNC-01, LAW-DIGITS-01,
  LAW-LEDGER-01, LAW-IDEMP-01.

**LAW-FE-PERF-01 — Frontend performance budget measured before optimisation**

- Status: approved 2026-12-31, court cycle 1 (proposal P-35, jury 22-2).

- Evidence: one bundle app.js 2.2 MB and index.css 388 KB, no React.lazy,
  more than 30 eager i18n files, recharts and motion as direct deps.

- Test: bundle size report and LCP/INP/CLS measured at 390px on throttled
  network, before and after, with numbers.

- Related: LAW-WEBPROJ-08, LAW-PANEL-01, LAW-FE-ROUTE-01.

**LAW-FE-I18N-01 — Language and RTL from i18n, logical CSS, English digits in docs too**

- Status: approved 2026-12-31, court cycle 1 (proposals P-33 and P38-1,
  jury 23-1 and 24-0); draft admitted.

- Evidence: Muse.tsx hard-coded Persian text and dir=rtl outside i18n;
  groups A and B had no fa.json/en.json; Creator en debt 513 keys and Ads
  318 keys; the UX standard document itself used Persian digits against
  LAW-DIGITS-01.

- Test: check-i18n and check-digits green; fa and en screenshot of one
  page at 390px; Persian-digit scan of active documents returns 0; text
  and button matrix per bot.

- Related: LAW-DIGITS-01, LAW-WEBPROJ-05, LAW-SYNC-01, LAW-BOTUI-01.

**LAW-FE-ROUTE-01 — No-refresh navigation with scroll and draft preserved**

- Status: approved 2026-12-31, court cycle 1 (proposals P-29 and P39-1);
  draft admitted.

- Test: navigation test with a window marker proving no refresh, as in
  the earlier audit; bundle report before and after splitting.

- Related: LAW-PANEL-01, LAW-WEBPROJ-01, LAW-WEBPROJ-08, LAW-FE-PERF-01.

**LAW-FE-CARD-01 — Spacious cards, full single-line labels, truncation only for user data**

- Status: approved 2026-12-31, court cycle 1 (proposals P-30, P-31, P40-1);
  draft admitted.

- Evidence: 75 truncate/ellipsis/line-clamp hits and 36 page files using
  Dialog against the full-page rule; sidebar colour hard-coded.

- Test: check-contrast and screenshots in light and dark at 390 and
  1440px; remaining Dialog list with its legal exception each; truncation
  and overlap count 0 on customer pages at 390px.

- Related: LAW-PANEL-01, LAW-WEBPROJ-05, LAW-FE-A11Y-01.

**LAW-FE-CONFIRM-01 — Amount-bearing confirmation for money and destructive actions**

- Status: approved 2026-12-31, court cycle 1 (proposal P-30); draft admitted.

- Evidence: window.confirm appeared 3 times in Muse.tsx.

- Test: scan finds no window.confirm; confirmation journey with fake data
  shows amount, reason and balance after.

- Related: LAW-PANEL-01, LAW-BOTUI-01, LAW-MONEY-01, LAW-DIGITS-01.

**LAW-FE-DEMO-01 — Demo data is labelled demo and never enters normal mode**

- Status: approved 2026-12-31, court cycle 1 (proposals P-25 and P-27);
  draft admitted.

- Evidence: mergeCatalog demo plans in normal mode; support and Nil still
  labelled local demo with no real ticket API.

- Test: normal-mode catalog test returns no demo plan; demo screens show
  the label in screenshots at 390px.

- Related: LAW-PRODUCT-01, LAW-WEBPROJ-04, LAW-SYNC-01.

**LAW-FE-SUPPORT-01 — Real ticket API with SLA and CSAT, Nil scoped to page and ticket**

- Status: approved 2026-12-31, court cycle 1 (proposal P-27, jury 22-2);
  draft admitted and completed.

- Evidence: ticket and Nil were labelled demo with SLA fields in UI but
  demo data; floating button sat on content cards at 390 and 768px.

- Test: check-support-context stays green; ticket journey with fake data
  (create, reply, resolve, CSAT); screenshots at 390 and 768px with no
  overlap.

- Related: LAW-WEBPROJ-07, LAW-WEBPROJ-04, LAW-PANEL-01, LAW-TENANT-01,
  LAW-PRIVACY-01.

**LAW-FE-STATE-01 — Every page has honest loading, empty, error and stale states**

- Status: approved 2026-12-31, court cycle 1 (proposals P-29, P-36);
  draft admitted.

- Test: fake-data journeys for purchase, renewal and bot creation in web
  and Creator; progress percent equals the real saga stage; stale-button
  press after a state change has no effect.

- Related: LAW-PANEL-01, LAW-BOTUI-01, LAW-CREATE-01, LAW-SYNC-01.

**LAW-FE-CACHE-01 — Browser storage holds no secret and no second truth**

- Status: approved 2026-12-31, court cycle 1; draft admitted.

- Test: storage scan in a test journey finds no token or secret; stale
  cached page shows its age and refreshes to backend truth.

- Related: LAW-CACHE-01, LAW-SYNC-01, LAW-TOKEN-01, LAW-PRIVACY-01.

**LAW-FE-A11Y-01 — WCAG 2.2 AA is the panel standard; mobile, tablet rail and motion budget**

- Status: approved 2026-12-31, court cycle 1 (proposals P-31, P-32, P-34,
  P39-1, jury 23-1, 22-2, 23-1, 22-2); draft admitted and completed.

- Evidence: breakpoint was 960 against the frontend court ruling; at
  768px no sidebar and at 1024px a full 304px sidebar; collapsed rail was
  48px without labels; useReducedMotion count 0 while CSS
  prefers-reduced-motion appeared 24 times; AnimatePresence 3 places.

- Test: keyboard walk of main pages with focus never obscured; touch
  target measurement; check-contrast green in both themes; screenshots at
  390, 768, 1024 and 1440px with rail width measured and overflow 0;
  Playwright with reduced motion on and off.

- Related: LAW-PANEL-01, LAW-WEBPROJ-03, LAW-WEBPROJ-05, LAW-FE-CARD-01.
