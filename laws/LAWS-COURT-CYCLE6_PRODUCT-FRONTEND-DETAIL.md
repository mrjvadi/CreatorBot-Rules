# Court cycle 6 product/frontend detail — provenance, evidence, tests, related laws

Detail for the product, panel, bot-UI, test/CI and graph amendments in
`LAWS-COURT-CYCLE6.md`. The rules themselves live
in that document; this file keeps how each amendment was approved, what the
reviews found on 2026-12-31, the test that proves it, and its related laws.
Open it when implementing or auditing a cycle-6 product, panel, bot-UI,
test/CI or graph amendment, or when checking whether a finding has closed.

## LAW-PRODUCT-01, LAW-GROWTH-01 and LAW-FE-SUPPORT-01 — journey state; experiment ledger; no fake support success

- Status: amendment approved 2026-12-31, court cycle 6 (C6-25 jury 23-1,
  C6-26 jury 21-3, C6-27 jury 24-0).
- Evidence: review 3 found activation, onboarding and PriceSet at zero in the
  panel, storeCatalog with 14 slugs against 17 bots in the graph, no
  next-step after bot creation, referral only as giveaway catalog text with
  the growth document quarantined, and the SLA reminder button in Chat.tsx
  making only a logEvent and toast with no server request while CSAT, macro
  and deflection are all zero and one slaDueAt carries both clocks.
- Test: a full fake journey in the local browser on test data: create, cut
  mid-way, resume, first value, expiry, and a PriceSet=false product showing
  no price; simulation with fake data shows stable control assignment, cost
  cap, self-referral and referral-loop rejection and per-group activation and
  renewal; a fake ticket runs create to waiting to response to resolution to
  CSAT and a reminder without a server answer shows no success.
- Related: LAW-CREATE-01, LAW-SUBSCRIPTION-01, LAW-FE-STATE-01,
  LAW-PRIVACY-01, LAW-FRAUD-01, LAW-MONEY-01, LAW-DAFTAR-01.

## LAW-PANEL-01 and LAW-FE-I18N-01 — route manifest, error reporting, abortable load, shell, typed catalog, bundle budget

- Status: amendment approved 2026-12-31, court cycle 6 (C6-29 jury 22-2,
  C6-30 jury 21-3, C6-31 jury 22-2, C6-32 jury 23-1, C6-33 jury 22-2,
  C6-34 jury 23-1, C6-35 jury 22-2, C6-39-1 jury 22-2, C6-40-1 jury 22-2).
- Evidence: review 3 counted panel-web at 428 files with 66 static imports
  and 59 page imports in App.tsx, lazy, Suspense and AbortController each
  zero, PageBoundary present but reporting nothing, 30 CSS files imported by
  main.tsx, a fixed assets/app.js output name, native confirm 3 times in
  Muse.tsx, 353 hex colours, container query, coarse pointer, forced-colors
  and prefers-contrast each zero, scroll-padding once against 20 sticky and
  15 fixed, 14819 Persian characters outside i18n in 61 files, 22
  Persian-digit lines in panel source, 31 browser storage keys, outline-none
  12 times and no panel test file; review 4 found dvh 29, safe-area 22 and
  prefers-reduced-motion 25 now present but useReducedMotion still zero, and
  3 group B bots with internal Go panels and music-bot with a separate web.
- Test: route and access lists identical before and after the manifest; a
  synthetic page error reports route and build while the rest of the panel
  works; rapid filter change shows only the last answer; native confirm scan
  is zero and the hardcoded-colour list shrinks against baseline; screenshots
  and overflow measurement at 390, 768, 1100 and 1440 with long Persian and
  English text and no main label cut; keyboard-only travel at 768, 1024 and
  1440 with overlay open and close, focus return and drafts kept between
  tabs; typecheck red on a synthetic missing key; axe, ARIA snapshot and
  geometry reports at 390, 768 and 1440 for store, bot creation and ticket
  with focus never fully hidden under a fixed bar; bundle size before and
  after per group with cold and warm load at 390 on a throttled network and
  no layout jump or chunk error on route change; the main journey with
  reduced-motion on and off both show text immediately; the internal-page
  inventory carries a verdict per page with zero unjudged pages and zero
  outline-none without replacement.
- Related: LAW-FE-ROUTE-01, LAW-FE-STATE-01, LAW-FE-CACHE-01, LAW-TENANT-01,
  LAW-FE-CONFIRM-01, LAW-FE-A11Y-01, LAW-SOURCE-01, LAW-FE-CARD-01,
  LAW-DIGITS-01, LAW-BOTUI-01, LAW-SYNC-01, LAW-FE-PERF-01, LAW-RUN-01,
  LAW-TEST-01.

## LAW-BOTUI-01 — file and audio delivery contract; one i18n core with golden snapshots; journey parity matrix

- Status: amendment approved 2026-12-31, court cycle 6 (C6-36 jury 23-1,
  C6-37-1 jury 23-1, C6-38-1 jury 23-1).
- Evidence: review 4 found sendAudio, sendDocument and getFile each zero in
  group B while file_id appears 18 times, callback_data and
  answerCallbackQuery only twice each, editMessageText zero and language_code
  once, with 4 unlike i18n copies and music-bot without an i18n test; review 3
  found storeCatalog at 14 slugs against 17 bots, paysupport zero in the
  panel and no generated journey matrix from the server catalog.
- Test: a fake Telegram server with an over-cap file, a disallowed format and
  a long caption rejects all three before any Telegram call with a clear
  message and a cached file_id delivers without a second upload; scans of all
  4 bots show zero Persian digits in user text, zero fa or en key without its
  pair and zero over-budget buttons, with golden snapshots green; the parity
  report for all 17 bots shows zero unexplained differences and fake stale
  button, forged callback and panel-return journeys pass per group sample
  with versioned terms and paysupport answers.
- Related: LAW-TENANT-01, LAW-CACHE-01, LAW-IDEMP-01, LAW-DIGITS-01,
  LAW-FE-I18N-01, LAW-SYNC-01, LAW-TEST-01, LAW-PRODUCT-01, LAW-PRIVACY-01,
  LAW-PAY-01.

## LAW-TEST-01 and LAW-CI-01 — fuzz and property targets; two-tenant integration; stepped load; real CI with SHA pins

- Status: amendment approved 2026-12-31, court cycle 6 (C6-41-1 jury 23-1,
  C6-42-1 jury 23-1, C6-43-1 jury 22-2, C6-44-1 jury 23-1).
- Evidence: review 4 counted 102 files, 92 Go files, 28 test files and 119
  Test functions in group B with Fuzz, Benchmark, Example, t.Parallel and
  t.Skip each zero, httptest 27 times, context.Background 63 times in tests,
  no CI file in group A or group B trees, and the only CI seen on floating
  action tags with no permissions block, no race and no govulncheck.
- Test: timed fuzz per target with a fixed seed and a crasher report, each
  property green in ordinary tests and a deliberate synthetic crasher caught;
  the golden journey of all 4 bots with two instances and a deliberate read
  of the other instance's data, all four rejected with their own journey
  green; one stepped local run per bot with p95, error rate and post-spike
  recovery time where a broken threshold turns the run red instead of being
  retuned; CI on a test change to all 4 bots where a floating action, a
  second Go version and a synthetic race each turn red.
- Related: LAW-TENANT-01, LAW-CACHE-01, LAW-PAY-01, LAW-SYNC-01, LAW-RUN-01,
  LAW-SOURCE-01, LAW-DIGITS-01, LAW-FRAUD-01, LAW-OBS-01.

## LAW-GRAPH-01 — cycle-6 synonyms: digital shop, refactoring, motion, group B

- Status: amendment approved 2026-12-31, court cycle 6 (C6-01 jury 23-1,
  C6-27 jury 24-0, C6-48-1 jury 24-0), applied in the same cycle.
- Evidence: cycle-6 queries returned 0 for the Persian digital-shop name
  while digital-shop returned 9, 0 for the Persian refactoring word against
  refactor 5, 0 for the Persian motion word against motion 6, and 0 for the
  group B tag in both languages.
- Test: Persian and English query proof in the cycle-6 court report,
  governing law or bot first for every concept, graph check with 0 errors and
  self-test green.
- Related: LAW-NOSKIP-01, LAW-LEGACY-01, LAW-FE-A11Y-01, LAW-FE-SUPPORT-01,
  LAW-DIGITS-01.
