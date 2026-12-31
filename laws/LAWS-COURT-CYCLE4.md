# Court cycle 4 laws — approved by court 2026-12-31 (48 specialists, 24 jury, 3 judges)

Source: project-court-24h cycle-4 reviews 1 to 4 (51 proposals: existing bots
guardian, member, promo, uploader, vpn and shared kit; security, tenancy and
money; product, panel and bot UX; Bot API, quality, delivery and technology
radar), jury vote and judges' decision in cycle-4-court-fa.md. Local only,
fake/test data, no push, no production, no real money or customer data. No
genuinely new law was needed: cycle 4 adds amendments to existing laws and the
registry entries below. Owner decisions stay the owner's and are recorded as
questions in the court report, never invented here: real prices, grace and
proration, Stars vs TON vs off-Telegram sale and its legal choice, card-to-card
scope, whether baseprog is an internal service or a sold product, reference
panel tree, Radix vs Base UI, Dragonfly licence, signing provider and cost,
observability provider and budget, market, referral amount and cap, support
SLA, load target per instance, anti-fraud and quota caps, withdrawal and ads
settlement policy, retention periods (including the update inbox), privacy
jurisdiction, KEK custody, and recovery targets (RPO and RTO). Standing rules
bind every entry: subscription only, owner never a money intermediary except
the platform's own advertising, one shared payment path kit/payments and botpay
on TON with card-to-card only inside botpay until the owner rules on the
wording conflict, English digits always, inspiration-only sources, news bot in
drawer (LAW-DRAWER-01, untouched this cycle).

## LAW-WEBHOOK-01 and LAW-QUEUE-01 — Telegram update delivery: durable inbox before offset (amendment)

- Status: amendment approved 2026-12-31, court cycle 4 (C4-08 jury 24-0,
  C4-37-2 jury 24-0, C4-42-1 jury 23-1).
- Rule added: a Telegram update is never acknowledged before it is durable.
  In polling, the offset advances only after the update is stored in a durable
  inbox (or processed in the same transaction); offset state is not memory
  only. Every update carries a dedupe key (bot instance plus update id) so a
  redelivered update after a crash or panic is processed at most once in
  effect, including payment-bearing updates through kit/payments (LAW-PAY-01,
  LAW-IDEMP-01). Unknown update types are tolerated, counted and skipped with
  a metric, never a crash loop. Every callback is answered on every path,
  including error, panic-recovery and stale-callback paths, so no button spins
  forever; shutdown drains in-flight updates before exit. Inbox retention and
  raw-body deletion deadline are owner and privacy decisions (LAW-PRIVACY-01);
  until decided, the inbox stores the minimum needed for dedupe and replay on
  fake/test data locally.
- Evidence: review 1 read kit/updateloop and found the offset advances before
  processing and lives only in memory, so a crash or panic loses the update
  and any payment inside it; review 4 found answerCallback in 63, 166 and 19
  places across trees with no test proving the error and stale paths answer.
- Test: kill the process between fetch and process on fake updates; after
  restart the update is processed exactly once in effect; duplicate delivery
  changes no balance twice; unknown update type is counted and skipped;
  callback on error, panic and stale paths is answered; graceful shutdown
  loses no accepted update.
- Related: LAW-IDEMP-01, LAW-PAY-01, LAW-BOTUI-01, LAW-OBS-01, LAW-NOSKIP-01.

## LAW-TENANT-01 — Catalog-generated RLS matrix, system-table class, two-layer money queries (amendment)

- Status: amendment approved 2026-12-31, court cycle 4 (C4-04 jury 23-1,
  C4-14 jury 24-0).
- Rule added: RLS coverage is proven from the database catalog (pg_class and
  pg_policies), generated into the rls-matrix report, never from migration
  text alone. Every table is classified: tenant table (ENABLE and FORCE row
  level security, policy on instance_id), system table (written reason plus
  compensating checks, schema_migrations first), or a mistake to correct,
  never a silent gap (LAW-NOSKIP-01). Policy expressions are measured with
  query plans before any InitPlan-style rewrite; a rewrite without a measured
  plan is cargo cult and is rejected. Money and ledger queries never rely on
  RLS alone: the query itself also carries the instance predicate (two-layer
  defence), proven by a two-tenant test.
- Evidence: review 1 proved all 209 tables of guardian, member, promo,
  uploader, vpn and kit carry ENABLE and FORCE RLS with an instance_id policy,
  which stays the healthy pattern; review 2 found coverage still asserted from
  migration files and money queries relying on RLS as the only layer.
- Test: generated matrix lists every table with its class and policy; a new
  unclassified table fails the check; two-tenant test on a money query returns
  no foreign row even with RLS bypassed in the test role; query-plan report
  shows before and after for any policy rewrite.
- Related: LAW-LEDGER-01, LAW-MIGRATE-01, LAW-BASEPROG-01, LAW-NOSKIP-01.

## LAW-SIGN-01 — Identity on both ends of every connection, no derived shared secret (amendment)

- Status: amendment approved 2026-12-31, court cycle 4 (C4-13 jury 24-0).
- Rule added: every bus and service connection has an identity on both ends:
  the caller proves its per-instance or per-role key and the responder checks
  the sender against the subject allow-list; an admin client connecting
  without identity is a defect even when the server side is fail-closed. No
  secret is derived from a shared platform secret for per-instance use; the
  derived-shared-secret pattern still live in platform-sdk-go is removed, with
  key version and revocation per instance and a dual-key transition. Identity
  and key inventory is a report type, regenerated each cycle.
- Evidence: review 2 verified cycle-3 fixes (admin subjects gated, hashed
  customer keys, fail-closed lookup) and found the second half open: the
  baseprog admin side still connects without identity and a derived shared
  secret still lives in platform-sdk-go.
- Test: unauthenticated admin connection rejected; revoked instance key
  rejected after transition; code scan shows no shared-secret derivation;
  sender outside the allow-list cannot publish admin or money subjects.
- Related: LAW-NATS-01, LAW-NATS-04, LAW-TOKEN-01, LAW-TENANT-01,
  LAW-LEGACY-01.

## LAW-EDGE-09 — CDN owner, quota and revocation; egress; certificate pin process (amendment)

- Status: amendment approved 2026-12-31, court cycle 4 (C4-15 jury 24-0,
  C4-17 jury 23-1).
- Rule added: every CDN object has an owner instance, a quota charged to that
  owner, and a revocation path; a public link is short-lived and signed, and
  revoking it stops serving immediately. Admin listener bypass routes found by
  the defensive-hacker review are closed or explicitly allow-listed with a
  negative test. Outbound egress from services is allow-listed, not open. A
  customer VPN panel certificate may be pinned by fingerprint only through a
  written process with rotation and an owner-visible warning, never silently
  and never with verification disabled.
- Evidence: review 2 found cycle-3 traversal and SSRF fixes in place but the
  CDN still without owner or revocation, and InsecureSkipVerify in 3 VPN
  files; review 1 and 2 both recorded quota paths that can go unlimited.
- Test: second tenant cannot list, fetch or revoke the first tenant's object;
  revoked link returns gone; quota exhaustion fails closed with a clear
  message; egress to a non-allow-listed host is rejected; pinned fingerprint
  mismatch fails closed with the documented warning.
- Related: LAW-TENANT-01, LAW-TOKEN-01, LAW-FRAUD-01, LAW-PRIVACY-01,
  LAW-BOT-VPN-02.

## LAW-TOKEN-01 — Versioned envelope, masking by allow-list (amendment)

- Status: amendment approved 2026-12-31, court cycle 4 (C4-16 jury 23-1).
- Rule added: sealed secrets use a versioned envelope format with a key
  version field, so rotation is a re-wrap, not a flag day. Masking in logs,
  config responses and list responses is by allow-list of safe fields, never
  by denylist of sensitive names; a new field is hidden until allow-listed.
  KEK custody and its backup remain an owner decision.
- Evidence: review 2 found masking still denylist-shaped in places and sealed
  formats without a version, while cycle-3 hashed-key and leak fixes held.
- Test: fake secret in a new config field does not appear in any response or
  log; old envelope version still opens during transition and is re-wrapped;
  secret-leak scan report stays green.
- Related: LAW-SIGN-01, LAW-PRIVACY-01, LAW-BACKUP-01, LAW-LEGACY-01.

## LAW-PAY-01 — One provable money path, idempotency with fingerprint (amendment)

- Status: amendment approved 2026-12-31, court cycle 4 (C4-21 jury 24-0).
- Rule added: the single shared payment path (kit/payments and botpay on TON)
  is provable, not only declared: a money-path inventory report lists every
  code path that can move value and shows each one entering the shared module;
  a second path is a defect to correct, never a gap. An idempotency key is
  bound to a fingerprint of the request (amount, parties, purpose); replaying
  the same key with a different fingerprint is rejected, not silently treated
  as the same payment. Card-to-card scope stays an owner question; until
  ruled, it lives only inside botpay.
- Evidence: review 2 found idempotency keys accepted without binding to the
  request body, so a reused key with a different amount could alias two
  payments; PriceSet stayed false everywhere and real sale stayed closed.
- Test: same key plus same fingerprint returns the first result with one
  ledger effect; same key plus different amount is rejected; inventory report
  shows no value-moving path outside kit/payments and botpay.
- Related: LAW-MONEY-01, LAW-LEDGER-01, LAW-IDEMP-01, LAW-QUEUE-01,
  LAW-SUBSCRIPTION-01.

## LAW-SUBSCRIPTION-01 — Unknown plan is never unlimited; entitlement from PriceSet (amendment)

- Status: amendment approved 2026-12-31, court cycle 4 (C4-22 jury 24-0,
  C4-24 jury 22-2).
- Rule added: an unknown, missing or unpriced plan fails closed to the free
  or no-entitlement state with a clear message; it is never unlimited, in
  baseprog, in Redis-backed quota, or anywhere else. Entitlement (services,
  quota, end, grace) is computed from the versioned PriceSet catalog only and
  read identically by web, Creator bot and baseprog. The sale gate is staged:
  each bot shows its stage, evidence and open item, and no bot with
  PriceSet=false is ever declared ready to sell. Real prices, grace and
  proration stay owner decisions.
- Evidence: review 2 found an unknown plan and an empty Redis still resolving
  to unlimited quota, the open second half of the cycle-3 entitlement fix.
- Test: unknown plan name yields no entitlement and a clear error; empty or
  down quota store fails closed on paid paths and degrades bounded on free
  paths; sale-gate report shows no sellable bot while PriceSet=false.
- Related: LAW-MONEY-01, LAW-PAY-01, LAW-TENANT-01, LAW-FRAUD-01,
  LAW-PRODUCT-01, LAW-BASEPROG-01.

## LAW-PRIVACY-01 — Tenant export and deletion proven on backup; daftar detail (amendment)

- Status: amendment approved 2026-12-31, court cycle 4 (C4-19 jury 23-1).
- Rule added: tenant data export and deletion are mechanisms with a dry-run,
  operator confirmation and a proof run on a restored backup, per bot data
  inventory. Deletion covers backups by crypto-shredding the tenant key where
  row deletion cannot reach; the daftar keeps only the anonymised fact, never
  the deleted detail. Retention periods, deletion deadlines, legal basis and
  privacy-policy jurisdiction stay owner and legal-counsel decisions.
- Evidence: review 2 found deletion and export still unproven on backups and
  daftar detail able to outlive the data it describes.
- Test: fake tenant exported completely, deleted, and absent from a restored
  backup; daftar shows the anonymised entry only; dry-run changes nothing.
- Related: LAW-DAFTAR-01, LAW-BACKUP-01, LAW-TENANT-01, LAW-TOKEN-01,
  LAW-NIL-01.

## LAW-DAFTAR-01 and LAW-LEDGER-01 — External Head anchor and daily reconciliation (amendment)

- Status: amendment approved 2026-12-31, court cycle 4 (C4-20 jury 23-1).
- Rule added: the daftar Head is anchored outside the daftar itself on a
  schedule (signed anchor), so rewriting history is detectable. Money and
  ledger are reconciled daily into the daily-reconciliation report; a
  difference opens an operator item, never a silent correction entry.
  System accounts that may go negative are named in the ledger law entry, and
  no other account may.
- Evidence: review 2 found the Head anchor still internal and reconciliation
  not a daily proven report.
- Test: tampered fake history fails anchor verification; injected fake
  difference appears in the reconciliation report with an operator item;
  negative balance on a non-system account is rejected.
- Related: LAW-PAY-01, LAW-IDEMP-01, LAW-OBS-01, LAW-BOT-WALLET-01.

## LAW-BOTUI-01 — Persian text contract: UTF-16 entities, direction isolation, long-message split (amendment)

- Status: amendment approved 2026-12-31, court cycle 4 (C4-38-1 jury 23-1,
  C4-36 jury 24-0).
- Rule added: bot text with entities uses one shared contract: entity offsets
  in UTF-16 code units, direction isolation around embedded Latin, numbers
  (English digits, LAW-DIGITS-01) and links inside Persian text, and a shared
  long-message splitter that never cuts an entity. Web, Creator bot and panel
  capability truth is generated from the server catalog into one table, never
  hand-copied; browser storage keys are inventoried and hold no secret and no
  second truth (LAW-FE-CACHE-01).
- Evidence: review 4 counted entities in 289 places and utf16 in 66 places in
  existing bots, but 0 and 0 in group B and bidi 0 everywhere, so new bots
  write Persian text with emoji, links and English digits without one offset
  and direction contract.
- Test: golden fa and en messages with emoji, link and English digits render
  with correct entity spans; long message splits without breaking an entity;
  generated truth table matches the server catalog; storage-key inventory
  shows no secret.
- Related: LAW-DIGITS-01, LAW-FE-I18N-01, LAW-SYNC-01, LAW-CREATE-01,
  LAW-FE-CACHE-01.

## LAW-CACHE-01 — Per-instance Redis under the cache law (amendment)

- Status: amendment approved 2026-12-31, court cycle 4 (C4-07 jury 22-2).
- Rule added: a per-instance Redis is still under this law: data is
  classified (keys and quota are not evictable cache and fail closed; content
  is TTL cache behind the cache gateway or an identity-bearing quota
  contract), keys carry service plus instance prefix, and a direct unscoped
  connection is a defect. Dragonfly licence for selling the platform and any
  written exception for separate instances stay owner decisions; the
  technology stays on hold until answered.
- Evidence: review 1 found direct per-instance Redis use outside the cache
  classes while in-memory kit caches already had caps and TTLs.
- Test: quota path with the store down fails closed; content cache eviction
  loses no key or quota record; key scan shows service plus instance prefix.
- Related: LAW-TENANT-01, LAW-FRAUD-01, LAW-OBS-01, LAW-BASEPROG-01.

## LAW-API-01 and LAW-OBS-01 — Error contract completed; degraded bus is visible (amendment)

- Status: amendment approved 2026-12-31, court cycle 4 (C4-02 jury 23-1,
  C4-03 jury 23-1, C4-11 jury 22-2, C4-12 jury 23-1).
- Rule added: the shared panel boundary returns one error shape with a machine
  code, message and trace id; an oversized body is 413 with its own code, and
  trailing data after the first JSON value is rejected. Shared servers carry
  idle, write and header caps with documented exceptions for large upload and
  download endpoints. A bot running without its bus is degraded and says so:
  readiness is separate from liveness and reports the missing dependency, and
  must-not-lose events for the existing-bot class move to JetStream with
  dedupe (LAW-QUEUE-01). Trace id and RED metrics cover kit and the 5 existing
  bots; shutdown order is drain updates, then close bus, then close store.
  Observability provider and budget stay owner decisions.
- Evidence: review 1 read kit/panelapi and kit/run: oversized bodies collapse
  into a generic 400, a second JSON value is silently accepted, the error
  shape has no machine code or trace id, server caps are partial, OptionalNATS
  logs one line and the bot looks healthy without a bus, and trace and metrics
  counts are 0 in this class.
- Test: oversized body returns 413 with code; trailing JSON rejected; error
  shape carries machine code and trace id on all 5 bots; bus down makes
  readiness fail while liveness stays up; kill and restore drill on fake data
  loses no accepted update.
- Related: LAW-QUEUE-01, LAW-NATS-02, LAW-SYNC-01, LAW-BACKUP-01, LAW-RUN-01.

## LAW-GRAPH-01 — Cycle-4 synonyms and primary ranking (amendment)

- Status: amendment approved 2026-12-31, court cycle 4 (C4-01 jury 23-1,
  C4-18 jury 22-2, C4-25 jury 24-0, C4-27 jury 23-1, C4-40-1 jury 22-2,
  C4-48-2 jury 24-0), applied in the same cycle.
- Rule added: the bilingual synonym set grows by the cycle-4 false negatives,
  each on its governing law or bot as a primary keyword: the Persian spaced
  form of VPN on the vpn bot, the Persian form of NATS on LAW-NATS-01,
  onboarding in both languages on LAW-PRODUCT-01, support and ticket in both
  languages on LAW-FE-SUPPORT-01 so the governing law ranks before bot noise,
  design critique in both languages on LAW-PANEL-01, test quality and flaky
  on LAW-TEST-01, contract in both languages on LAW-API-01 and LAW-TEST-01,
  dead code in both languages on LAW-LEGACY-01, and update inbox in both
  languages on LAW-WEBHOOK-01. Tenant and price already rank their governing
  laws first; that ranking is now part of the query proof.
- Evidence: cycle-4 queries returned 0 for the Persian VPN form, onboarding in
  both languages, design critique in both languages, test quality in both
  languages, flaky, contract in Persian and dead code in both languages; the
  Persian NATS form reached only the section; support and ticket reached bots
  before the governing support law.
- Test: Persian and English query proof in the cycle-4 court report,
  governing law or bot first for every concept, graph check with 0 errors and
  self-test green.
- Related: LAW-NOSKIP-01, LAW-SYNC-01, LAW-PRODUCT-01, LAW-FE-SUPPORT-01.

## Registry entries approved in court cycle 4

- IDEA-update-inbox — Durable Telegram update inbox with dedupe before offset acknowledgement | status: adopt | laws: LAW-WEBHOOK-01, LAW-QUEUE-01, LAW-IDEMP-01 | keywords: ایده, idea, آپدیت, update, اینباکس, inbox, تلگرام, telegram, صف, queue
- IDEA-per-chat-ordering — Per-chat ordered parallel update processing with bounded workers | status: adopt | laws: LAW-OBS-01, LAW-TENANT-01, LAW-IDEMP-01 | keywords: ایده, idea, همزمانی, concurrency, ترتیب چت, chat ordering, آپدیت, update
- IDEA-signed-short-link — Short-lived signed revocable link for public CDN files | status: adopt | laws: LAW-EDGE-09, LAW-TENANT-01, LAW-TOKEN-01 | keywords: ایده, idea, لینک امضاشده, signed link, فایل, file, ابطال, revoke
- IDEA-cert-fingerprint-pin — Customer VPN panel certificate fingerprint pin with rotation process | status: trial | laws: LAW-EDGE-09, LAW-TOKEN-01, LAW-BOT-VPN-02 | keywords: ایده, idea, گواهی, certificate, اثر انگشت, fingerprint, پنل, panel
- REPORT-update-delivery-proof — Update delivery proof: kill restart dedupe and callback answer evidence | status: adopt | laws: LAW-WEBHOOK-01, LAW-QUEUE-01, LAW-TEST-01 | keywords: گزارش, report, آپدیت, update, تحویل, delivery, تلگرام, telegram, تست, test
- REPORT-identity-key-inventory — Identity and key inventory per instance role and subject allow-list | status: adopt | laws: LAW-SIGN-01, LAW-NATS-01, LAW-TOKEN-01 | keywords: گزارش, report, هویت, identity, کلید, key, امنیت, security
- REPORT-money-path-inventory — Money path inventory proving one shared kit payments and botpay path | status: adopt | laws: LAW-PAY-01, LAW-MONEY-01, LAW-LEDGER-01 | keywords: گزارش, report, پرداخت, payment, پول, money, مسیر پرداخت, money path
- REPORT-breakpoint-inventory — Generated breakpoint inventory for panel CSS hooks and tablet law | status: adopt | laws: LAW-PANEL-01, LAW-FE-A11Y-01, LAW-FE-ROUTE-01 | keywords: گزارش, report, موبایل, mobile, تبلت, tablet, breakpoint, پنل, panel
- REPORT-bot-api-capability-matrix — Bot API capability matrix per bot with unknown update tolerance | status: adopt | laws: LAW-BOTUI-01, LAW-WEBHOOK-01, LAW-CREATE-01 | keywords: گزارش, report, تلگرام, telegram, قابلیت, capability, ربات, bot
- REPORT-flaky-test-history — Test result history and flaky quarantine with owner and deadline | status: adopt | laws: LAW-TEST-01, LAW-CI-01 | keywords: گزارش, report, تست, test, کیفیت تست, test quality, flaky, ناپایدار
- REPORT-contract-replay — NATS and HTTP contract tests with anonymised recorded update replay | status: adopt | laws: LAW-TEST-01, LAW-API-01, LAW-NATS-01 | keywords: گزارش, report, قرارداد, contract, تست, test, بازپخش, replay, آپدیت, update
- REPORT-adr-runbook — Architecture decision record and runbook per section with compiling examples | status: adopt | laws: LAW-GRAPH-01, LAW-NOSKIP-01, LAW-RUN-01 | keywords: گزارش, report, مستندات, documentation, تصمیم معماری, adr, runbook
- REPORT-query-plan-measurement — Query plan measurement before RLS policy or index change | status: adopt | laws: LAW-TENANT-01, LAW-MIGRATE-01, LAW-OBS-01 | keywords: گزارش, report, پایگاه داده, database, کوئری, query, کارایی, performance
- REPORT-migration-witness — Migration witness with duration concurrent index and rollback evidence | status: adopt | laws: LAW-MIGRATE-01, LAW-BACKUP-01, LAW-RUN-01 | keywords: گزارش, report, مهاجرت, migration, ایندکس, index, پایگاه داده, database
- TECH-vite-8-rolldown — Vite 8 with Rolldown trial behind panel performance budget | status: trial | laws: LAW-FE-PERF-01, LAW-PANEL-01, LAW-CI-01 | keywords: فناوری, technology, vite, rolldown, عملکرد, performance, پنل, panel
- TECH-view-transition — View Transition trial for panel page change with motion budget | status: trial | laws: LAW-FE-PERF-01, LAW-FE-A11Y-01, LAW-PANEL-01 | keywords: فناوری, technology, حرکت, motion, گذار صفحه, view transition, پنل, panel
- TECH-vitest-browser-mode — Vitest browser mode trial for one component test path | status: trial | laws: LAW-TEST-01, LAW-PANEL-01, LAW-FE-A11Y-01 | keywords: فناوری, technology, تست, test, کامپوننت, component, vitest
- TECH-renovate — Renovate grouped dependency updates trial with digest pinning | status: trial | laws: LAW-CI-01, LAW-SERVER-05, LAW-RUN-01 | keywords: فناوری, technology, وابستگی, dependency, انتشار, release, renovate
- TECH-deadcode-u1000 — deadcode and U1000 unused code scan with import boundary rules | status: trial | laws: LAW-LEGACY-01, LAW-TEST-01, LAW-RUN-01 | keywords: فناوری, technology, کد مرده, dead code, بازسازی, refactor
- TECH-json-v2 — Go json v2 compatibility trial with benchmark and review date | status: trial | laws: LAW-RUN-01, LAW-TEST-01, LAW-API-01 | keywords: فناوری, technology, go, json, نسخه, version
- TECH-uuid-stdlib — Go standard library uuid trial with review date | status: trial | laws: LAW-RUN-01, LAW-TEST-01 | keywords: فناوری, technology, go, uuid, نسخه, version
