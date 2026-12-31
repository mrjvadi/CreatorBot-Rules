# Court cycle 8 product and frontend detail — provenance, evidence, tests, related laws

Detail for the product, frontend, bot-UX and quality amendments in
`LAWS-COURT-CYCLE8.md`. The rules live in that document; this file keeps how
each amendment was approved, what the reviews found on 2026-12-31, the test
that proves it, and its related laws. Open it when implementing or auditing
a cycle-8 product or frontend amendment, or checking whether a finding has
actually closed. Counts are as found at approval, not current state.

## LAW-PRODUCT-01, LAW-GROWTH-01, LAW-FE-SUPPORT-01 and LAW-PRIVACY-01 — Activation surface, anonymous events, honest demo support, consent surface (amendment)

- Status: amendment approved 2026-12-31, court cycle 8 (C8-25 jury 23-1,
  C8-26 jury 21-3, C8-27 jury 23-1, C8-28 jury 23-1).
- Evidence: review 3 scanned activation, onboarding, PriceSet, experiment,
  consent, paysupport, Stars, CSAT, macro and deflection all at zero in the
  panel with no event tracking, the support chat still demo with a demo
  attachment notice, and the consent receipt built in the backend with no
  surface where a customer sees or accepts the text; Telegram's own payments
  document requires Stars for digital goods sold inside Telegram, in direct
  tension with the TON path if sale happens inside the bot.
- Test: component tests with fake server responses for done, open and error
  states and a scan that no tick is read from browser storage; an event
  outside the closed list is rejected and no text field or raw id rides in
  the sent body; a scan shows no send-success text without a server response
  in the support chat; acceptance without a text version does not record and
  the receipt returns the same version; a scan shows no fresh payment path
  outside kit/payments and botpay.
- Related: LAW-FE-STATE-01, LAW-FE-DEMO-01, LAW-PANEL-01, LAW-DIGITS-01,
  LAW-FRAUD-01, LAW-MONEY-01, LAW-SUBSCRIPTION-01, LAW-TENANT-01,
  LAW-SOURCE-01, LAW-FE-CONFIRM-01, LAW-NOSKIP-01.

## LAW-PANEL-01 and LAW-FE-STATE-01 — Frontend contract adoption counters and baseline burn-down (amendment)

- Status: amendment approved 2026-12-31, court cycle 8 (C8-29 jury 24-0,
  C8-30 jury 22-2, C8-31 jury 22-2, C8-32 jury 23-1, C8-33 jury 23-1,
  C8-34 jury 23-1, C8-35 jury 22-2, C8-36 jury 23-1, C8-38-1 jury 23-1,
  C8-39-1 jury 22-2, C8-40-1 jury 22-2).
- Evidence: review 3 scanned the frontend contract with 13 exports and 0
  importing files, 55 forms and 66 submit handlers on the old path, abort
  only inside the contract file, 14819 Persian characters outside i18n in 61
  files, locale formatting still in 9 places, described-by and label linkage
  in 11 places against 55 forms, 5 top headings, the baseline frozen at
  native confirm 2, stray log 2, outline removal 12 and lint disable 33, 102
  storage calls with purge uncalled, print only inside the contract, no
  INP, LCP or CLS number from the real panel, and hand-built deep links.
  Review 4 found the baseline scan seeing only src while the whole tree holds
  more debt, reduced-motion and view-transition hooks at zero, and the
  166-page visual baseline still queued with no browser proof.
- Test: a repeated submit with the same key makes one effect and a timeout
  answers honestly while the prebuild counter shows unwired forms falling;
  the check shows native confirm reaching zero and the dialog passes keyboard
  tests; no periodic request leaves a hidden tab and registered keys are
  purged after logout; a sample print with fake data carries no Persian digit
  and no extra sensitive field and the three-width baseline is green; the
  digits check is green and the outside-i18n counter falls; keyboard and axe
  tests pass on wired forms and outline removal falls; a local INP, LCP and
  CLS report names device and network for the golden journeys and the bundle
  budget gates in CI; deep-link round trips pass for all 3 login paths, an
  old button has no sensitive effect, and no token or secret rides in a link;
  the golden journey at phone width with reduced motion on and off shows zero
  over-budget and zero calm-less motions; the page list shows zero
  verdictless pages and zero outline removals without replacement, the
  three-width golden baseline is green in CI and a planted missing baseline
  is red; text and button scans over the whole panel tree and every bot tree
  show zero native confirm, zero truncated label and zero over-budget button,
  and a planted confirm and baseline growth both turn red.
- Related: LAW-API-01, LAW-FE-CONFIRM-01, LAW-SYNC-01, LAW-FE-CARD-01,
  LAW-FE-A11Y-01, LAW-FE-CACHE-01, LAW-FE-ROUTE-01, LAW-PRIVACY-01,
  LAW-FE-DEMO-01, LAW-DIGITS-01, LAW-FE-I18N-01, LAW-FE-PERF-01, LAW-CI-01,
  LAW-BOTUI-01, LAW-CREATE-01, LAW-FE-STATE-01, LAW-TEST-01, LAW-NOSKIP-01,
  LAW-MONEY-01.

## LAW-BOTUI-01, LAW-WEBHOOK-01 and LAW-CREATE-01 — Bot API registry wired bot by bot (amendment)

- Status: amendment approved 2026-12-31, court cycle 8 (C8-37-1 jury 23-1).
- Evidence: review 4 scanned 6 trees and found the full-info shape in 1 place
  in the panel tree and zero elsewhere, settings, managed-bot token fetch and
  rotation, webhook registration, pending-update handling and the managed-bot
  event at zero in all 6 trees, allowed updates missing in group B and
  baseprog and commands missing in group A and B, while the registry and
  callback budget sit built and tested with no consumer.
- Test: the fake server answers full-info, managed-bot event, token rotation,
  webhook without secret, incomplete allowed updates and a disabled button;
  every bot takes or rejects each correctly and the counts of verdictless
  capabilities and bots without allowed updates both reach zero, recorded on
  the bot-api-capability-matrix.
- Related: LAW-TEST-01, LAW-SYNC-01, LAW-SOURCE-01, LAW-NOSKIP-01,
  LAW-BOTADMIN-01, LAW-DIGITS-01.

## LAW-TEST-01, LAW-CI-01 and LAW-GRAPH-01 — Behaviour tests, generated counts, machine review (amendment)

- Status: amendment approved 2026-12-31, court cycle 8 (C8-41-1 jury 23-1,
  C8-45-1 jury 24-0, C8-46-1 jury 23-1).
- Evidence: review 4 found the panel web with 0 test files standing on check
  scripts and typecheck, Go test counts from 609 to 3119 per tree with
  benchmarks near zero and parallel tests at zero everywhere, 80 skips across
  4 trees with a ledger printing only the web count, document counts still
  hand-written while the graph itself grew during the review, and 33 lint
  disables with no lint tool in the package manifest.
- Test: the pyramid runs on one panel golden journey and one Go module with
  per-layer timing, reasonless skips reach zero, and a planted fault and a
  money-boundary mutant are caught in each layer; a document-count scan
  against source, user-text Persian digits, broken links and executable
  examples all reach zero mismatch; machine review over 3 real freed diffs
  counts fresh and legacy debt separately, a planted reasonless disable,
  native confirm and intermediary word each turn red and a reasoned owned
  exception stays green.
- Related: LAW-PANEL-01, LAW-SYNC-01, LAW-NOSKIP-01, LAW-DIGITS-01,
  LAW-MONEY-01, LAW-FE-A11Y-01, LAW-FE-CONFIRM-01, LAW-SOURCE-01.
