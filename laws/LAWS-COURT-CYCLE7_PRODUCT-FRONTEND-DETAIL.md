# Court cycle 7 product and frontend detail — provenance, evidence, tests, related laws

Detail for the product, panel, bot-UI, test/CI, graph and inspector
amendments in `LAWS-COURT-CYCLE7.md`. The rules themselves live in that
document; this file keeps how each amendment was approved, what the reviews
found on 2026-12-31, the test that proves it, and its related laws. Open it
when implementing or auditing a cycle-7 product or frontend amendment, or
when checking whether a finding has actually closed. Counts below are as
found at approval, not current state.

## LAW-PRODUCT-01 and LAW-GROWTH-01 — First-value definition per bot and experiment validity gate (amendment)

- Status: amendment approved 2026-12-31, court cycle 7 (C7-25 jury 23-1,
  C7-26 jury 21-3).
- Evidence: review 3 counted activation and onboarding at zero in the panel,
  14 store slugs against 17 graph bots with no named reason for the 3 absent,
  9 bots without graph capabilities, experiment at zero, analytics in 1 place
  and no measurement event, and no peeking or SRM rule.
- Test: complete fake journeys per group sample in a local browser; a report
  of all 17 bots with zero rows lacking a first-value definition and zero
  unexplained store absences; a PriceSet=false product shows no price;
  fake-data simulation proves stable control assignment, detects a planted
  SRM, rejects a winner before the required sample, and reports activation
  and renewal per group with confidence intervals.
- Related: LAW-CREATE-01, LAW-SUBSCRIPTION-01, LAW-FE-STATE-01,
  LAW-PRIVACY-01, LAW-SYNC-01, LAW-FRAUD-01, LAW-MONEY-01.

## LAW-FE-SUPPORT-01 and LAW-PRIVACY-01 — Real ticket attachments, consistent help, versioned consent receipts and per-bot legal evidence packs (amendment)

- Status: amendment approved 2026-12-31, court cycle 7 (C7-27 jury 23-1,
  C7-28 jury 23-1).
- Evidence: review 3 read demo ticket attachments that never upload, an SLA
  reminder button that only logs and toasts, CSAT and macro at zero, consent
  and paysupport at zero in the panel, and the consent concept missing from
  the graph in Persian.
- Test: a fake ticket with an allowed attachment passes and oversized and
  forbidden-type attachments and another customer's download attempt are
  rejected; help is reached from 5 sample pages in the fixed place; a report
  of all 17 bots with zero rows lacking legal status; sale of a bot with an
  incomplete or expired pack is rejected; a fake consent receipt carries
  version, time and surface; consent queries in Persian and English return
  the legal gate report and LAW-PRIVACY-01.
- Related: LAW-DAFTAR-01, LAW-FE-STATE-01, LAW-TENANT-01, LAW-PAY-01,
  LAW-MONEY-01, LAW-SUBSCRIPTION-01, LAW-BOTUI-01.

## LAW-PANEL-01 and LAW-FE-STATE-01 — One form mutation contract, component behaviour contracts, mobile return and offline, print and wide tables (amendment)

- Status: amendment approved 2026-12-31, court cycle 7 (C7-29 jury 23-1,
  C7-30 jury 22-2, C7-31 jury 22-2, C7-32 jury 22-2).
- Evidence: review 3 counted 55 forms and 68 onSubmit against 8 formKey calls
  and 23 aria-busy, no abort or timeout or idempotency key in the api call
  layer, 33 ui components with no recorded base, native confirm remaining,
  theme-color, manifest, serviceWorker, print styles and window.print all
  zero, and timers with no visibility contract.
- Test: a fake submission with a lost answer and a retry makes exactly one
  effect; timeout and abort give a clear message; a field error shows on its
  field and takes focus; a native-confirm scan is zero and all 33 components
  carry contracts with keyboard, RTL and 390px tests green for the 6 risky
  ones; 390px screenshots under slow and offline simulation, hide and show
  sleeping and waking timers, tokenless drafts and no truncated main label;
  print previews of 4 sample reports at 768, 1024 and 1440 with no cut
  number and no sidebar, and wide tables keyboard reachable with marked
  overflow.
- Related: LAW-API-01, LAW-PAY-01, LAW-TENANT-01, LAW-FE-CONFIRM-01,
  LAW-FE-A11Y-01, LAW-SOURCE-01, LAW-FE-CARD-01, LAW-PRIVACY-01,
  LAW-FE-ROUTE-01, LAW-DIGITS-01.

## LAW-FE-I18N-01, LAW-DIGITS-01 and LAW-FE-A11Y-01 — One number and date format path, closed digits gate, accessible forms and sign-in (amendment)

- Status: amendment approved 2026-12-31, court cycle 7 (C7-33 jury 23-1,
  C7-34 jury 23-1).
- Evidence: review 3 counted 14920 Persian characters outside i18n files, up
  101 from cycle 6, 22 Persian-digit lines passing the gate because the check
  only reads i18n files, number and date formatting rebuilt per page, label
  in 37 places and htmlFor in 5 against 55 forms and 125 required fields, h1
  in 5 places and no skip link in the main panel.
- Test: the digits check with printed scope shows the 22 lines fixed or
  named-excepted; sample numbers, amounts and dates match in fa and en with
  English digits; bidi screenshots with name, link, number and TON unit at
  390 and 1440; keyboard-only journeys in bot creation, ticket and sign-in at
  390, 768 and 1440 with screen-reader field errors and focus proven, and axe
  and ARIA snapshots gating only new errors against the baseline.
- Related: LAW-BOTUI-01, LAW-SYNC-01, LAW-PANEL-01, LAW-CREATE-01.

## LAW-FE-PERF-01 and LAW-BOTUI-01 — Local INP, LCP and CLS measurement before code splitting, web and bot deep-link contract (amendment)

- Status: amendment approved 2026-12-31, court cycle 7 (C7-35 jury 22-2,
  C7-36 jury 23-1).
- Evidence: review 3 counted 59 pages statically imported, 30 CSS files in
  the entry, lazy, Suspense, PerformanceObserver and requestIdleCallback all
  zero, a fixed output name, 14 store slugs against 17 graph bots, and no
  contractual return path between bot and panel.
- Test: size and INP, LCP and CLS reports before and after per group at 390px
  under simulated slow network with named device and network, no layout shift
  and no chunk error on route change; fake journeys for valid, expired and
  forged links and stale buttons and forged callbacks per group sample; a
  parity report for all 17 bots with zero unexplained differences; versioned
  /terms and /paysupport answers per bot.
- Related: LAW-PANEL-01, LAW-FE-STATE-01, LAW-RUN-01, LAW-PRIVACY-01,
  LAW-SYNC-01, LAW-PRODUCT-01, LAW-PAY-01, LAW-TENANT-01.

## LAW-WEBHOOK-01, LAW-BOTUI-01 and LAW-FE-CARD-01 — Bot API 10.5 compatibility contract, one text and button budget scan, motion budget (amendment)

- Status: amendment approved 2026-12-31, court cycle 7 (C7-37-1 jury 23-1,
  C7-38-1 jury 23-1, C7-39-1 jury 22-2).
- Evidence: review 4 counted BotFullInfo, setMySettings, getManagedBotToken,
  replaceManagedBotToken, secret_token and setWebhook at zero in all 4 bot
  trees against 75 getMe places and Bot API 10.5 current, native confirm in
  2 places, motion mostly CSS with 77 transitions against Motion imported in
  5 files and useReducedMotion and ViewTransition at zero.
- Test: a fake server with a BotFullInfo answer, a managed_bot event, a
  webhook without secret_token and incomplete allowed_updates, all handled or
  rejected correctly with zero undecided capabilities in the matrix; the
  budget scan over the panel and all 4 bot trees shows native confirm,
  truncated labels and over-budget buttons all zero and a planted native
  confirm red; the main journey at 390px with reduced motion on and off shows
  main text at once with zero motions lacking a calm equivalent.
- Related: LAW-CREATE-01, LAW-TEST-01, LAW-SYNC-01, LAW-SOURCE-01,
  LAW-FE-CONFIRM-01, LAW-FE-I18N-01, LAW-DIGITS-01, LAW-MONEY-01,
  LAW-PANEL-01, LAW-FE-A11Y-01, LAW-FE-PERF-01, LAW-FE-ROUTE-01.

## LAW-TEST-01 and LAW-CI-01 — Design critique of all 166 pages, panel test pyramid, integrated harness, staged load, one CI with release evidence (amendment)

- Status: amendment approved 2026-12-31, court cycle 7 (C7-40-1 jury 22-2,
  C7-41-1 jury 23-1, C7-42-1 jury 23-1, C7-43-1 jury 22-2, C7-44-1 jury
  23-1).
- Evidence: review 4 counted 166 panel pages with cycle 6 critique covering
  only group B internal panels, 411 panel source files with zero test files
  against 3972 Go test functions with Benchmark and t.Parallel zero in all 4
  trees, no request abort in the panel, no lazy loading and a fixed build
  name, and CI with floating actions and Go version, no permissions, race,
  govulncheck or Node step.
- Test: a list of all 166 pages with a verdict each and undecided pages and
  outline-none without replacement both zero, three-size baselines of the
  main journey green; the pyramid over one main panel journey and one Go
  module with per-layer time and zero unexplained skips and a planted error
  caught per layer; the main journey with a planted late answer and a
  cross-instance storage read both rejected with zero ownerless storage keys;
  one staged local run with p95, error rate, spike recovery time and lab INP
  where a broken threshold turns the run red; CI over a fake panel change and
  one Go module where a floating action, a second Go version, a red panel
  check and a mismatched digest each turn red.
- Related: LAW-PANEL-01, LAW-FE-CARD-01, LAW-FE-A11Y-01, LAW-FE-STATE-01,
  LAW-FE-I18N-01, LAW-DIGITS-01, LAW-SYNC-01, LAW-NOSKIP-01,
  LAW-FE-CACHE-01, LAW-FE-DEMO-01, LAW-TENANT-01, LAW-PRIVACY-01,
  LAW-FE-PERF-01, LAW-OBS-01, LAW-CACHE-01, LAW-RUN-01, LAW-SOURCE-01.

## LAW-GRAPH-01, LAW-DIGITS-01 and LAW-NOSKIP-01 — Generated document counts, written digits exception, machine diff review, graph synonyms (amendment)

- Status: amendment approved 2026-12-31, court cycle 7 (C7-45-1 jury 24-0,
  C7-46-1 jury 23-1, C7-48-1 jury 24-0).
- Evidence: review 4 found LAWS-WEB still stating 412 files against 428 in
  source with 166 pages correct, 112 Persian-digit characters in 25 guard and
  normalization lines with no written exception, 33 lint-disable places with
  no lint tool in package.json, and fresh false negatives for web panel and
  cycle 7 in both languages; reviews 2 and 3 found session and consent
  missing in Persian.
- Test: a document-count scan against source and user-text Persian digits
  before and after, with count mismatches and unwritten-exception digits both
  zero; machine review over 3 real freed diffs counting fresh and legacy debt
  separately, a planted reasonless lint-disable and native confirm red and a
  reasoned owned exception green; the 5 fixed concepts return the governing
  law or report first in Persian and English with graph build at zero errors.
- Related: LAW-SYNC-01, LAW-PANEL-01, LAW-MONEY-01, LAW-FE-A11Y-01,
  LAW-FE-CONFIRM-01, LAW-CI-01, LAW-RUN-01, LAW-TEST-01, LAW-SOURCE-01,
  LAW-FE-PERF-01.

## LAW-NOSKIP-01 and LAW-TEST-01 — Owner inspector law: independent inspection and approval gate after every applied part (amendment)

- Status: amendment approved 2026-12-31, owner inspector law 2026-12-31 03:19
  Asia/Tehran, recorded by court cycle 7 and binding on the central graph,
  every cycle, the cycles 1 to 7 rework and all other work.
- Evidence: owner order 2026-12-31 03:19 in
  OWNER-ORDER-cycles1-7-apply-fa.md.
- Test: every applied part carries an inspector approval record naming the
  inspector team size, whole-project checks run (tests, database, external
  connections, code optimality, standard and duplication), defects found and
  returned, re-inspection rounds and the final approval to the court; a part
  without that record does not advance. Graph queries for the inspector
  concept in Persian and English return this law.
- Related: LAW-GRAPH-01, LAW-SYNC-01, LAW-CI-01, LAW-OBS-01, LAW-TENANT-01,
  LAW-SOURCE-01.

