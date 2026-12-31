# Court cycle 7 registry, scope, owner decisions and healthy parts

Detail for `LAWS-COURT-CYCLE7.md`. Open it for the exact registry entries
approved in cycle 7, the review scope they came from, the full list of owner
decisions the court recorded as questions and never invented, and the healthy
parts that are not to be rebuilt.

## Scope of the cycle

Source: project-court-24h cycle-7 reviews 1 to 4 (48 proposals: panel web
backend and baseprog regression; security, tenancy and money; product,
frontend and bot UX; Bot API, quality, delivery and technology radar), jury
vote and judges' decision in cycle-7-court-fa.md.

Owner permission 2026-12-31 02:59 allows continuing on the baseprog-src tree
(read, local edit and test of its remaining P0s with fake data); reviews that
still called baseprog permission-blocked are corrected by this court.

## Owner decisions recorded as questions in the court report, never invented

Reference panel tree and archiving the twin; real prices; grace and
proration; Stars vs TON vs off-Telegram sale and its legal choice; Dragonfly
licence; observability provider and budget; recovery targets; inbox, outbox,
audit, note and draft retention and legal basis; load and memory targets;
session idle and step-up windows; operator money caps and second-approval
thresholds; KEK custody and signing-key rotation interval; referral amount,
cap and market; support SLA and CSAT sampling; final legal texts and
jurisdiction; bundle and INP budget and target device; ticket attachment
limits; Radix vs Base UI; signing provider and cost; Go, Vite and React
upgrade time and cost caps; local Bot API server cost; market; first industry
template.

## Healthy proven parts, not rebuilt

Honest fail-closed 501 responses in the panel hub; migration engine checksum;
123 schema indexes; existing slog and prometheus; demo price isolation in the
store catalog; operator route-permission table with coverage test; signed
60-second proxy identity; hashed customer API tokens; and Argon2id passwords.

## Registry entries approved in court cycle 7

- TECH-fetch-metadata — Browser Fetch Metadata and Sec-Fetch-Site origin defence | status: adopt | laws: LAW-WEBPROJ-02, LAW-API-01, LAW-EDGE-09 | keywords: فناوری, technology, fetch metadata, sec-fetch-site, csrf, origin, مرورگر, امنیت مرورگر
- IDEA-mutation-contract — One form mutation contract with stable idempotency key, abort, timeout and field-bound errors | status: adopt | laws: LAW-PANEL-01, LAW-FE-STATE-01, LAW-API-01, LAW-IDEMP-01 | keywords: ایده, idea, mutation contract, فرم, ارسال فرم, idempotency, abort, timeout
- REPORT-session-inventory — Panel session inventory with revocation, idle cap and step-up proof | status: adopt | laws: LAW-WEBPROJ-03, LAW-TOKEN-01, LAW-DAFTAR-01 | keywords: گزارش, report, نشست, session, ابطال نشست, session revocation, احراز تازه, step-up
- REPORT-first-value-definition — First-value definition and journey acceptance pack per bot | status: adopt | laws: LAW-PRODUCT-01, LAW-CREATE-01, LAW-SUBSCRIPTION-01 | keywords: گزارش, report, اولین ارزش, first value, فعال‌سازی, activation, سفر مشتری, customer journey
- REPORT-inspector-approval — Inspector approval gate after every applied part with 10 to 15 programmer, penetration and security specialists | status: adopt | laws: LAW-NOSKIP-01, LAW-TEST-01, LAW-GRAPH-01 | keywords: گزارش, report, بازرس, inspector, تأییدیه بازرس, inspector approval, تست نفوذ, penetration test, امنیت, security
