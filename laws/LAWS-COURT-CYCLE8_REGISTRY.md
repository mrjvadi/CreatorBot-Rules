# Court cycle 8 registry, scope, owner decisions and healthy parts

Detail for `LAWS-COURT-CYCLE8.md`. Open it for the exact registry entries
added in cycle 8, the review scope they came from, the full list of owner
decisions the court recorded as questions and never invented, and the healthy
parts that are not to be rebuilt.

## Scope of the cycle

Source: project-court-24h cycle-8 reviews 1 to 4 (49 proposals: specialists
1 to 12 backend and data rework of cycles 1 to 7 plus the owner-ordered
LAW-BOTADMIN-01 application, 13 to 24 security, tenancy and money, 25 to 36
product, frontend and bot UX, 37 to 48 Bot API, quality, delivery and
technology radar), jury vote and judges' decision in cycle-8-court-fa.md.
The two proposals both numbered C8-13 by parallel review batches are
renumbered by this court, with no gap and no silent drop: C8-13A is the
LAW-BOTADMIN-01 application to every bot (review 1) and C8-13B is the durable
revocable session wiring (review 2).

## Owner decisions recorded as questions in the court report, never invented

Reference panel tree and the two side webs; real prices, grace and
proration; Stars vs TON vs off-Telegram sale and its legal choice; Dragonfly
licence; observability provider and budget; recovery targets;
inbox/outbox/audit/note/draft/idempotency retention and legal basis; load,
memory, bundle and INP targets and target device; session idle and step-up
windows; operator money caps, second-approval and rate thresholds; KEK
custody and signing-key rotation interval; referral amount, cap, expiry and
market; support SLA, CSAT sampling and ticket attachment limits; final legal
texts and jurisdiction; Radix vs Base UI; signing provider and cost; Go, Vite
and React upgrade time and cost caps; local Bot API server cost; market and
first industry template.

## Healthy proven parts, not rebuilt

The 37 written RLS policies and 64-table classification; the migration
engine advisory lock and timeouts and its tests; honest fail-closed 501
responses; the 18-surface registry; hashed customer API tokens; the refund
audit-before pattern as the template; SkipLink in the shell; the
byte-identical twin panel trees until the owner names the reference tree; and
LAW-BOTADMIN-01 already wired in the graph to all 18 bots.

## Registry entries added in court cycle 8

- REPORT-rework-witness — Rework witness for cycles 1 to 8: built, wired, route-tested and inspector-approved columns per proposal | status: adopt | laws: LAW-NOSKIP-01, LAW-TEST-01, LAW-GRAPH-01 | keywords: گزارش, report, بازکاری, rework, چرخه 8, cycle 8, اعمال شد, applied, شاهد بازکاری
- REPORT-admin-panel-matrix — Admin panel matrix per bot against LAW-BOTADMIN-01 with inspector approval per bot | status: adopt | laws: LAW-BOTADMIN-01, LAW-BOTUI-01, LAW-PANEL-01, LAW-DAFTAR-01 | keywords: گزارش, report, پنل ادمین, admin panel, همگانی, broadcast, عضویت اجباری, mandatory join, ماتریس ادمین
- REPORT-frontend-contract-adoption — Frontend contract adoption counters: unwired forms, baseline burn-down, outside-i18n text per cycle | status: adopt | laws: LAW-PANEL-01, LAW-FE-STATE-01, LAW-TEST-01 | keywords: گزارش, report, پذیرش قرارداد فرانت, frontend contract adoption, شمارنده پذیرش, baseline, به‌کارگیری قرارداد
- IDEA-anonymous-product-events — Closed anonymous product event list with no user text and no raw Telegram id feeding the experiment gate | status: adopt | laws: LAW-GROWTH-01, LAW-PRIVACY-01, LAW-PRODUCT-01 | keywords: ایده, idea, رویداد محصول بی‌هویت, anonymous product events, رویداد سنجشی, رشد, growth
- TECH-web-vitals — web-vitals library trial for INP, LCP and CLS with BFCache and visibility edges | status: trial | laws: LAW-FE-PERF-01, LAW-PANEL-01, LAW-PRIVACY-01 | keywords: فناوری, technology, web-vitals, کارایی فرانت, frontend performance, inp, lcp, cls, سنجش عملکرد
