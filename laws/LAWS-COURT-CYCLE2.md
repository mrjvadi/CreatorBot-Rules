# Court cycle 2 laws — approved by court 2026-12-31 (48 specialists, 24 jury, 3 judges)

Source: project-court-24h cycle-2 reviews 1 to 4 (50 proposals), jury vote and
judges' decision in cycle-2-court-fa.md. Local only, fake/test data, no push,
no production, no real money. Most cycle-2 proposals are execution specs under
laws approved in cycle 1; this file adds only what is genuinely new: one new
law, three amendments, and the registry entries the court approved. Owner
decisions (real prices, legal choice on Stars vs TON, Dragonfly licence,
reference panel tree, Radix vs Base UI confirmation, suppliers, market,
retention periods, SLA numbers, load targets, anti-fraud caps, referral
amount) are recorded as owner questions in the court report and are never
invented here. Standing rules bind every entry: subscription only, owner
never a money intermediary except the platform's own advertising, one shared
payment path kit/payments and botpay on TON with card-to-card only inside
botpay, English digits always, inspiration-only sources, news bot in drawer.

## LAW-FRAUD-01 — Anti-fraud caps and risk limits on money, ads and referral paths

- Status: approved 2026-12-31, court cycle 2 (review 2 proposal 11, jury 23-1).
- Scope: backend, bot, frontend/web, panel, nats. Every money, advertising
  and growth path: purchase, top-up, ads withdrawal and settlement, referral.
- Rule: per instance, per user and per IP rate caps and daily amount caps on
  purchase, top-up and ads withdrawal; the cap values are the owner's, the
  mechanism is law. An ad view or membership event counts only with a
  per-instance signature, nonce, time window and per-publisher cap; an
  unsigned event never settles (LAW-SIGN-01). An abnormal pattern is limited
  first and recorded in the registry, never silently allowed to move money.
  Referral, only if the owner sets amount and cap, is subscription credit
  inside the platform: self-referral, referral loops and fresh accounts
  without real activation earn nothing, credit only after real activation
  (LAW-PRODUCT-01), monthly cap per account. Every escrow or refund path
  outside the platform's own advertising is inventoried and classified: it
  is removed, or it carries an explicit owner exception; there is no third
  state (LAW-MONEY-01).
- Evidence: graph query for fraud returned 1 result and no independent law;
  rate limits exist in every tree but unevenly; escrow and refund appear in
  every product tree unclassified; unsigned ads events must not settle.
- Test: unsigned or replayed ads event is rejected and recorded; cap breach
  limits and records without moving money; self-referral and loop earn zero;
  intermediary-path inventory lists every escrow/refund path with a verdict.
- Rollback: caps are configuration; mechanism removal needs a court decision.
- Related: LAW-MONEY-01, LAW-PAY-01, LAW-SIGN-01, LAW-GROWTH-01,
  LAW-PRODUCT-01, LAW-DAFTAR-01.

## LAW-TENANT-01 — Platform-owned core tables are classified, never silently skipped (amendment)

- Status: amendment approved 2026-12-31, court cycle 2 (C2-04, jury 24-0).
- Rule added: every table in every service, core Creator, wallet and ads
  included, is classified in the RLS matrix as exactly one of tenant-owned
  (instance_id, ENABLE and FORCE row level security, USING and WITH CHECK
  policy, index starting with instance_id, runtime role guard) or
  platform-owned (owned by the platform service itself, not a customer
  container) with the reason written next to it. A platform-owned table is
  not exempt from isolation proof: service-level access checks and a
  two-tenant test still cover it. Money arithmetic is integer in the
  smallest unit everywhere, including ads settlement ratios: a quality
  factor is stored and applied as integer basis points, never float
  (LAW-LEDGER-01).
- Evidence: 56 core migration files had no ENABLE ROW LEVEL SECURITY at all
  and the distinction was written nowhere; ads publisher quality was double
  precision feeding settlement money rounding.
- Test: matrix covers every core table with a class and reason; settlement
  rounding test at boundary values is exact in integer arithmetic.
- Related: LAW-LEDGER-01, LAW-TEST-01, LAW-NOSKIP-01.

## LAW-GRAPH-01 — Persian search normalization and synonyms are part of the graph (amendment)

- Status: amendment approved 2026-12-31, court cycle 2 (C2-08, C2-33 and
  C2-48-2, jury 24-0, 23-1 and 24-0), applied in the same cycle.
- Rule added: a concept must be findable in Persian and English however it
  is written: with ZWNJ, with a plain space, joined, or with Arabic yeh and
  kaf. graph_build.py adds those variants to every keyword at build time.
  Core concepts carry bilingual synonyms on their governing law: outbox,
  refactor, motion, documentation, design, fraud. A false negative found by
  any specialist is fixed in graph_build.py in the same cycle and re-proven
  by Persian and English queries, never noted and passed over.
- Evidence: queries without ZWNJ returned 0 for accessibility, RTL and
  activation; refactor, motion and the Persian outbox synonym returned 0;
  documentation and design reached no governing law.
- Test: Persian and English query set in the cycle-2 court report, governing
  law in the results for every concept and every writing form.
- Related: LAW-NOSKIP-01, LAW-SYNC-01.

## LAW-RUN-01 — Technology radar expires: end-of-support leaves adopt automatically (amendment)

- Status: amendment approved 2026-12-31, court cycle 2 (C2-48-1, jury 22-2).
- Rule added: every technology registry entry carries a review date in its
  cycle report; a technology past end of support moves from adopt to hold
  automatically until the court decides its replacement. One live version
  per section stays the rule: module-by-module upgrade with build, vet,
  test, race and hot-path benchmark before and after; a new runtime default
  that arrives with an upgrade (for example a GC default) is measured with
  our benchmark, never assumed. Security patch pins are exact, never a
  floating range, on the reference tree once the owner names it.
- Evidence: Go 1.25 stayed adopt after its support ended 2026-08-19 while
  modules spread across versions and CI pinned the dead line; panel React
  floated on a caret range without the security patch pin.
- Test: radar report each cycle lists live status per technology; version
  matrix shows one version per section; benchmark report before and after.
- Related: LAW-CI-01, LAW-TEST-01, LAW-LEGACY-01, LAW-GRAPH-01.

## Registry entries approved in court cycle 2

- TECH-go-1-26 — Go 1.26 live line, module-by-module upgrade with benchmark | status: trial | laws: LAW-RUN-01, LAW-CI-01, LAW-TEST-01 | keywords: فناوری, technology, go, golang, ارتقا, upgrade
- TECH-tanstack-query — TanStack Query server state, one low-risk section trial only | status: trial | laws: LAW-FE-STATE-01, LAW-FE-PERF-01, LAW-API-01 | keywords: فناوری, technology, react, حالت سرور, server state
- TECH-telegram-stars — Telegram Stars for digital goods, owner legal decision open | status: hold | laws: LAW-PAY-01, LAW-PRIVACY-01, LAW-MONEY-01 | keywords: فناوری, technology, تلگرام, telegram, stars, پرداخت, payment
- TECH-react-19 — React 19 exact security patch pin on reference panel tree | status: trial | laws: LAW-RUN-01, LAW-FE-PERF-01, LAW-PANEL-01 | keywords: فناوری, technology, react, پنل, panel, امنیت, security
- IDEA-industry-template-demo — Industry template with labelled live demo instead of cash referral | status: adopt | laws: LAW-GROWTH-01, LAW-PRODUCT-01, LAW-FE-DEMO-01 | keywords: ایده, idea, رشد, growth, قالب صنفی, template, دمو, demo
- REPORT-activation-events — Activation funnel aggregate events, no message text | status: adopt | laws: LAW-PRODUCT-01, LAW-PRIVACY-01 | keywords: گزارش, report, فعال‌سازی, activation, سفر مشتری, journey
- REPORT-aria-snapshot — ARIA structural snapshot and axe report at 390, 768, 1440 | status: adopt | laws: LAW-FE-A11Y-01, LAW-PANEL-01, LAW-TEST-01 | keywords: گزارش, report, دسترس‌پذیری, accessibility, aria, طراحی, design
- REPORT-duplication-count — Duplicate file group count before and after refactor | status: adopt | laws: LAW-RUN-01, LAW-LEGACY-01, LAW-SYNC-01 | keywords: گزارش, report, بازسازی, refactor, درخت مرجع, reference tree
- REPORT-graph-query-proof — Persian and English graph query proof per cycle | status: adopt | laws: LAW-GRAPH-01, LAW-NOSKIP-01 | keywords: گزارش, report, گراف, graph, مستندات, documentation
- REPORT-fraud-caps — Anti-fraud cap breaches and unsigned event rejections | status: adopt | laws: LAW-FRAUD-01, LAW-SIGN-01, LAW-DAFTAR-01 | keywords: گزارش, report, تقلب, fraud, ضدتقلب, امنیت, security
