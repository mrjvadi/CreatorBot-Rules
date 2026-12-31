# Court cycle 5 laws — approved by court 2026-12-31 (48 specialists, 24 jury, 3 judges)

Source: project-court-24h cycle-5 reviews 1 to 4 (48 proposals: group A bots
channel-post, paid-subscription, giveaway, shop-support, anonymous-chat and
local kit, 118 Go files and 18023 lines; security, tenancy and money; product,
panel and bot UX on 410 panel src files; Bot API, quality, delivery and
technology radar on 6 trees), jury vote and judges' decision in
cycle-5-court-fa.md. Local only, fake/test data, no push, no production, no
real money or customer data. No genuinely new law was needed: cycle 5 adds
amendments to existing laws and the registry entries below. Owner decisions
stay the owner's and are recorded as questions in the court report, never
invented here: real prices, grace and proration, Stars vs TON vs
off-Telegram sale and its legal choice, card-to-card scope, reference panel
tree, Radix vs Base UI, Dragonfly licence, signing provider and cost,
observability provider and budget, market, referral amount and cap, support
SLA and working hours, load and bulk-send target per instance, anti-fraud and
quota caps, discount and capacity defaults, inventory reservation deadline,
retention periods (including the update inbox and raw body), privacy
jurisdiction and final terms and privacy text, KEK custody, recovery targets
(RPO and RTO), group A sale order, and permission to continue on the
baseprog-src tree. Standing rules bind every entry: subscription only, owner
never a money intermediary except the platform's own advertising, one shared
payment path kit/payments and botpay on TON with card-to-card only inside
botpay until the owner rules on the wording conflict, English digits always,
inspiration-only sources, news bot in drawer (LAW-DRAWER-01, untouched this
cycle). Real sale stays closed and PriceSet=false until the P0s below close
and the owner sets real prices.

## LAW-RUN-01 and LAW-SYNC-01 — One shared group A runtime on the real kit; kit version in the startup report (amendment)

- Status: amendment approved 2026-12-31, court cycle 5 (C5-01 jury 23-1,
  C5-18 jury 23-1, C5-47-1 jury 22-2).
- Rule added: group A bots run on one shared runtime built on the real
  platform kit, never on five divergent entry points and never on a copied
  or replace-local kit. The kit is versioned; the startup report of every
  bot names the kit version it actually runs, so a bot on an old kit is
  visible instead of silent. Wiring copied per bot is a defect: shared
  wiring lives once in the kit and every bot consumes it. Until the owner
  names the reference panel tree, the two duplicate panel trees carry a
  measured divergence budget (file and line counts per cycle); divergence
  growing past the budget is reported, never silently accepted, and no
  baseline is taken on a tree the owner has not chosen.
- Evidence: review 1 read 118 Go files of group A and found five unlike
  entry points, three bots with no update runtime at all coming up in demo,
  and a local kit beside the platform kit; review 2 found wiring alive only
  in tests and replace-based kit copies; review 4 measured the two panel
  trees still diverging with no budget.
- Test: every group A bot starts from the shared runtime on fake data and
  its startup report shows the same kit version; a bot pinned to an old kit
  version fails the check; divergence report shows both trees with counts
  and no baseline claimed before the owner decision.
- Related: LAW-CI-01, LAW-LEGACY-01, LAW-GRAPH-01, LAW-NOSKIP-01.

## LAW-NATSACL-01 and LAW-QUEUE-01 — Subject and ACL generated from one list; product closed list; durable delivery for group A (amendment)

- Status: amendment approved 2026-12-31, court cycle 5 (C5-03 jury 24-0,
  C5-08 jury 24-0, C5-13 jury 24-0, C5-20 jury 23-1).
- Rule added: the subject list and the ACL are generated from one source
  and proven equal in the subject-acl-equality report; a subject the code
  publishes that the ACL rejects, or an ACL entry no code uses, is a defect
  found by test, not in production. Legacy and unprefixed subjects are
  removed, including legacy pay subjects: channel-post no longer publishes
  pay.plan or pay.balance, which its own kit ACL already rejects. Product
  names come from a closed list only: a fabricated product such as wallet
  is rejected by CanPublish, and publishing a refund subject such as
  kit.payments.refund from a product bot is forbidden; money movement stays
  inside kit/payments and botpay (LAW-PAY-01). Must-not-lose events move on
  JetStream with dedupe; request and reply stay on core. The cycle-4 update
  delivery contract applies to group A unchanged: update stored in the
  durable inbox before offset advance or webhook success, webhook handler
  error never answered 200, outbox written in the same transaction as the
  data and relayed with dedupe on the consumer side. Inbox and outbox
  retention stays an owner and privacy decision.
- Evidence: review 1 found offset advanced before processing and held only
  in memory, webhook 200 on handler error, and outbox at zero across group
  A; review 2 proved wiring alive only in tests, real subjects unequal to
  the ACL, channel-post still publishing legacy pay subjects, and
  CanPublish accepting a fabricated wallet product and a refund publish.
- Test: generated subject list equals the ACL exactly; legacy pay publish
  rejected; fabricated product and refund publish rejected; kill mid-batch
  on fake updates loses none and applies each exactly once in effect;
  webhook handler error is not answered success; crash between commit and
  publish still delivers from the outbox and duplicate delivery has no
  second effect.
- Related: LAW-NATS-01, LAW-WEBHOOK-01, LAW-IDEMP-01, LAW-PAY-01,
  LAW-SIGN-01, LAW-TENANT-01.

## LAW-TENANT-01 — Postgres adapter and RLS for every group A bot; composite foreign keys and actor in the service layer (amendment)

- Status: amendment approved 2026-12-31, court cycle 5 (C5-04 jury 24-0,
  C5-05 jury 23-1, C5-06 jury 23-1, C5-14 jury 24-0).
- Rule added: every group A bot gets a real Postgres adapter with RLS;
  in-memory storage is a demo class only and never a production path, and a
  bot with no schema at all is unfinished, not exempt. Every foreign key
  between tenant tables is composite and carries instance_id, so a row can
  never point at another tenant's row; CHECK constraints guard the same
  invariants the service checks. The buyer=0 convention ends: the service
  layer takes an explicit actor on every call and isolation is never left
  to the caller to remember. Hot-path indexes are partial on active status
  and due time with instance_id first and are proven by EXPLAIN on large
  fake data; lists paginate by keyset cursor, never by reading the whole
  table; the shared pool builder takes a mandatory connection budget with
  statement timeout and application name carrying bot and instance, and the
  per-database connection sum is written in the adapter contract. All
  schemas run under the one shared migration engine with version and
  checksum and safe re-run. The rls-matrix report gains a composite
  foreign key column.
- Evidence: review 1 proved all 5 group A bots in-memory today and 2 of
  them without any schema, only 3 secondary indexes across 31 tables of the
  3 existing schemas, panel lists sorting whole slices in memory, and no
  connection budget; review 2 proved no composite foreign key in the 3
  migrations, the buyer=0 convention, and no actor in the service layer.
- Test: two-tenant test on every group A bot returns no foreign row and a
  cross-tenant foreign key insert is rejected by the database; actor-less
  service call does not compile or is rejected; EXPLAIN of every sweep and
  list shows no full scan on the hot path; deep keyset page under
  concurrent insert makes no duplicate row; several fake instances on one
  Postgres stay under the connection sum and name their bot in
  pg_stat_activity; migration re-run is a no-op and rollback witness is
  recorded.
- Related: LAW-TEST-01, LAW-MIGRATE-01, LAW-BACKUP-01, LAW-PRIVACY-01,
  LAW-API-01, LAW-NOSKIP-01.

## LAW-FE-DEMO-01 and LAW-BOTUI-01 — Demo never reaches production; signed shared callback template; command menu and callback budget (amendment)

- Status: amendment approved 2026-12-31, court cycle 5 (C5-15 jury 24-0,
  C5-38-1 jury 23-1, C5-37-1 jury 23-1).
- Rule added: demo mode is local, labelled and fail-closed in every layer,
  backend and bot included, not only in the panel: a non-demo run never
  silently uses a fake adapter or a demo plan, and a panel listener never
  opens with authentication that always returns true. Giveaway in non-demo
  mode on a fake adapter with a pro plan, and anonymous-chat opening its
  panel unauthenticated, are the named defects this amendment closes.
  Callbacks are signed through one shared kit callback template with a
  callback data budget; an unsigned callback is rejected, never trusted.
  Every bot registers its command menu with fa and en descriptions, and
  text escaping goes through the one shared contract. Sending goes through
  one send scheduler with flood caps per chat and per bot, deduped send
  intent, and fairness between instances so one noisy instance cannot eat
  another instance's money-receipt queue; bulk-send caps per instance stay
  an owner decision.
- Evidence: review 2 proved giveaway on a fake adapter and pro plan outside
  demo, anonymous-chat panel open with Auth always true, and unsigned
  callbacks in two bots; review 4 counted command menus, descriptions,
  callback budgets and escaping without one contract, and no send scheduler
  with flood fairness.
- Test: non-demo start with a fake adapter or demo plan fails closed;
  unauthenticated panel request is rejected; forged and unsigned callbacks
  are rejected on every bot; command menu shows fa and en descriptions;
  callback data over budget fails the build check; flood scenario on fake
  instances keeps the money-receipt class inside its delay cap.
- Related: LAW-TOKEN-01, LAW-SIGN-01, LAW-WEBHOOK-01, LAW-IDEMP-01,
  LAW-FRAUD-01, LAW-TEST-01.

## LAW-TOKEN-01 and LAW-NIL-01 — One panel token, versioned sealing, no plaintext secret in snapshots; Nil allowlist (amendment)

- Status: amendment approved 2026-12-31, court cycle 5 (C5-16 jury 23-1,
  C5-17 jury 23-1).
- Rule added: the panel has one token contract, not one per bot; secrets
  are sealed with a versioned envelope and a snapshot never holds a secret
  in plaintext. Nil reads only through an allowlist scoped to the same
  customer, page and ticket; extraction through Nil is forbidden and the
  negative test is part of the contract. Every bot and panel listener goes
  through the one hardened shared listener, and the destination a token is
  sent to is fixed by configuration, never taken from request data.
  KEK custody stays an owner decision.
- Evidence: review 2 found per-bot panel tokens, unversioned sealing,
  plaintext secret material in a snapshot, Nil scope without an allowlist
  proof, per-bot listeners of uneven hardness, and a token destination
  influenced by input.
- Test: one panel token contract passes on every bot; snapshot scan shows
  no plaintext secret; Nil request outside the allowlist is rejected and
  the extraction negative test passes; listener caps and timeouts are equal
  on every bot; token destination cannot be redirected by request data.
- Related: LAW-PRIVACY-01, LAW-EDGE-09, LAW-API-01, LAW-DAFTAR-01,
  LAW-BOT-ANONCHAT-02, LAW-BOT-ANONCHAT-04.

## LAW-API-01 and LAW-OBS-01 — One panel body and error contract for group A; observability and readiness from day one (amendment)

- Status: amendment approved 2026-12-31, court cycle 5 (C5-02 jury 23-1,
  C5-09 jury 23-1, C5-10 jury 22-2, C5-11 jury 22-2, C5-12 jury 23-1,
  C5-46-1 jury 23-1).
- Rule added: the shared HTTP contract binds group A panels unchanged: body
  cap on every endpoint (paid-subscription without a body cap is the named
  defect), one error shape with machine code and trace id, and an endpoint
  inventory report per bot. Periodic loops carry jitter, deadline and panic
  guard, and per-chat ordering is preserved under bounded workers. Hot
  paths carry benchmarks and fuzz before optimisation, and whole-data JSON
  snapshots on every change are removed. Structured logging, trace id and
  RED metrics are part of the shared runtime, not per-bot extras; readiness
  is separate from liveness, shutdown drains in order, and kill and restore
  drills run per bot on fake data. Panic, log.Fatal and raw printing in
  request paths are risk-reviewed under the error and exit contract.
  Observability provider and budget, load target per instance and recovery
  targets stay owner decisions; benchmarks report locally and never gate
  until the owner sets a load target.
- Evidence: review 1 found paid-subscription panel without a body cap,
  periodic loops without jitter or panic guard, benchmarks and fuzz at
  zero, whole-data snapshots on change, and slog, trace and metrics at zero
  in all 5 bots; review 4 found panic and log.Fatal and raw prints without
  a risk contract.
- Test: oversized body rejected with the shared code on every bot; error
  shape carries machine code and trace id; loop panic is contained and
  reported; per-chat order holds under parallel fake updates; benchmark and
  fuzz baselines recorded with machine label; readiness fails on a missing
  dependency while liveness stays up; kill and restore drill per bot loses
  no accepted update.
- Related: LAW-QUEUE-01, LAW-BACKUP-01, LAW-DAFTAR-01, LAW-TENANT-01,
  LAW-TEST-01, LAW-SYNC-01.

## LAW-CACHE-01 — Data classes and memory caps for in-process state (amendment)

- Status: amendment approved 2026-12-31, court cycle 5 (C5-07 jury 22-2).
- Rule added: in-process state is classified like cache data: every bucket
  and session store carries a data class, a memory cap and an eviction or
  fail-closed rule written beside it; an uncapped in-memory map on a
  request path is a defect. Keys and quota are never evictable cache.
  Dragonfly licence for selling the platform and any written exception for
  separate instances stay owner decisions; the technology stays on hold.
- Evidence: review 1 found bucket and session state without caps across
  group A while the cache law already classes Dragonfly data.
- Test: filling a fake bucket past its cap evicts or fails closed per its
  class and memory stays bounded; key and quota records survive eviction.
- Related: LAW-TENANT-01, LAW-FRAUD-01, LAW-OBS-01.

## LAW-PRIVACY-01 and LAW-DAFTAR-01 — Retention executed, not only written; audit on every product bot; per-bot legal risk list (amendment)

- Status: amendment approved 2026-12-31, court cycle 5 (C5-19 jury 23-1,
  C5-20 jury 23-1, C5-28 jury 23-1).
- Rule added: a retention rule that no job executes does not exist: every
  retention period has a running deletion job, a dry-run, and proof in the
  tenant-deletion report, including on restored backups. Audit covers every
  product bot, group A included, and must-not-lose audit events ride the
  outbox so none is silently dropped. The legal surface is a per-bot risk
  list generated from the graph for all 17 bots, never one identical row
  copied to every bot, and consent text is versioned so a customer is bound
  to the version they accepted. Retention periods, deletion deadlines,
  legal basis, privacy jurisdiction and final terms and privacy text stay
  owner and legal-counsel decisions.
- Evidence: review 2 found retention written but not executed and audit
  missing on group A bots; review 3 proved the cycle-4 legal list carries
  identical rows and no registered capability for 9 bots, and consent
  without versioning.
- Test: retention job dry-run lists exactly the expired fake rows and the
  deletion proof covers a restored backup; audit event survives a crash
  between commit and publish; generated legal list differs per bot where
  capabilities differ and names the missing capability instead of hiding
  it; accepted consent version is stored per customer.
- Related: LAW-BACKUP-01, LAW-NIL-01, LAW-QUEUE-01, LAW-PAY-01,
  LAW-MONEY-01, LAW-GRAPH-01.

## LAW-PAY-01 — Payment confirmation checks amount and reference; Stars gate on the real path (amendment)

- Status: amendment approved 2026-12-31, court cycle 5 (C5-21 jury 24-0).
- Rule added: confirming a payment checks the amount and the reference
  against the open intent; a confirmation with a wrong amount or unknown
  reference is rejected, never applied. Entitlement is never granted
  without the shared botpay path: paid-subscription skipping the entitlement
  check when Botpay is absent is the named defect. The Telegram Stars gate
  is called on the real sale path, not only defined: a digital good sold
  inside Telegram never silently bypasses the gate, and shop-support
  leaving digital goods open on TON without the gate call is the named
  defect. Whether digital sale inside Telegram runs on Stars, only outside
  Telegram, or both with a clear split stays an owner and legal decision;
  until decided the gate fails closed and real sale stays closed.
- Evidence: review 2 proved paid-subscription rejecting the entitlement
  check without Botpay, ConfirmKitPaid not checking amount or reference,
  and the Stars gate in shop-support never called on the real path.
- Test: wrong-amount and unknown-reference confirmations are rejected and
  change no balance; entitlement without botpay is denied; digital-good
  sale inside Telegram without the Stars decision fails closed; the
  money-path inventory shows the gate on the real path.
- Related: LAW-MONEY-01, LAW-IDEMP-01, LAW-LEDGER-01,
  LAW-BOT-PAIDSUB-01, LAW-BOT-PAIDSUB-04, LAW-BOT-SHOPSUPPORT-01,
  LAW-BOT-SHOPSUPPORT-06.

## LAW-SUBSCRIPTION-01 — Zero price means do not sell; unknown tier means free; discount and capacity reserved atomically (amendment)

- Status: amendment approved 2026-12-31, court cycle 5 (C5-22 jury 24-0,
  C5-24 jury 21-3).
- Rule added: a versioned PriceSet with currency and effective date is the
  only price truth; zero price or no PriceSet means do not sell, never
  free. A free plan must carry zero price and a paid plan a positive price;
  tier comes from a closed list only; currency comes from the payment-path
  allowlist only; capacity zero means unlimited only when declared
  explicitly. A discount has positive uses, a unique code per instance, and
  an atomic reservation at order creation released on expiry, so concurrent
  orders cannot spend one use several times; negative uses can never be
  created. Capacity is reserved as a seat with active-subscription counting
  per plan under lock or database constraint; an expired subscription takes
  a fresh seat instead of bypassing the capacity check as a renewal.
  PlanOrFree returns the free ceiling for an unknown tier and for a paid
  plan without expiry. Group A sale order follows the evidence gate in the
  sale-gate report, never code readiness alone. Real prices, grace,
  proration, discount and capacity defaults and the group A sale order stay
  owner decisions; PriceSet=false until then.
- Evidence: review 2 proved no PriceSet anywhere in group A, zero-price
  paid plans and priced free plans accepted, discount with negative uses
  meaning unlimited discount, duplicate discount codes, no reservation at
  order creation, capacity bypassed through expired-subscription renewal,
  and PlanOrFree returning an unknown active tier unchanged.
- Test: seed with zero-price paid plan, priced free plan and unknown tier
  is rejected; negative-uses discount cannot be created and concurrent
  spend never passes the use cap; expired subscription takes a fresh seat
  and a full capacity rejects; unknown tier and paid plan without expiry
  give the free ceiling.
- Related: LAW-MONEY-01, LAW-PAY-01, LAW-FRAUD-01, LAW-PRODUCT-01,
  LAW-GROWTH-01, LAW-BOT-PAIDSUB-06.

## LAW-FRAUD-01 — Bounded-memory rate caps and inventory reservation with deadline (amendment)

- Status: amendment approved 2026-12-31, court cycle 5 (C5-23 jury 23-1,
  C5-26 jury 22-2).
- Rule added: anti-fraud rate caps are bounded in memory by construction,
  so the cap store itself cannot be grown without limit by an attacker;
  inventory is reserved with a deadline and released on expiry, never held
  forever and never oversold under concurrency. The risk-score idea moves
  from trial to the shared contract, and a giveaway risk score must be able
  to reach the flag threshold on the real path. Referral reward is
  subscription credit only, designed dark with anti-fraud from day one and
  a state machine; the quarantined growth document body is cleaned and
  scanned so a forbidden idea and Persian digits cannot ride along.
  Anti-fraud caps, quota per plan, reservation deadline, referral amount,
  cap and expiry, and the main market stay owner decisions.
- Evidence: review 2 found rate-cap state without a memory bound, inventory
  without reservation deadline, and the giveaway risk score unable to reach
  its flag threshold on the real path; review 3 proved the quarantined
  growth document still carries 131 lines with Persian digits.
- Test: cap store memory stays bounded under fake key flood; concurrent
  orders never oversell reserved inventory and expired reservations
  release; risk score reaches the flag threshold on a seeded fake case;
  growth document scan shows zero Persian digits and no forbidden model.
- Related: LAW-ADS-01, LAW-GROWTH-01, LAW-MONEY-01, LAW-PAY-01,
  LAW-DIGITS-01, LAW-BOT-GIVEAWAY-07, LAW-BOT-SHOPSUPPORT-02,
  LAW-BOT-SHOPSUPPORT-03.

## LAW-PRODUCT-01 and LAW-FE-SUPPORT-01 — Activation event schema without text; support SLA clock with customer-wait pause (amendment)

- Status: amendment approved 2026-12-31, court cycle 5 (C5-25 jury 24-0,
  C5-27 jury 23-1, C5-36 jury 24-0).
- Rule added: the activation event schema carries no free text, so first
  value is measurable per bot without collecting customer content; a
  missing product stays not-for-sale without a price. The ticket contract
  carries an SLA clock that pauses while waiting on the customer, macros,
  and pre-ticket deflection, with CSAT and Nil answer provenance from the
  cycle-4 contract. The one-truth table between web, Creator and bots is
  generated, and browser storage keys are inventoried in the
  storage-key-inventory report holding no secret and no second truth. SLA
  numbers, working hours and queue priorities stay owner decisions.
- Evidence: review 3 measured activation, CSAT, ErrorBoundary, Suspense and
  AbortController each at 0 in the panel source, the ticket contract
  without SLA clock, wait pause or macros, and storage keys without an
  inventory.
- Test: activation event validates against the schema and rejects free
  text; SLA clock pauses on customer-wait and resumes on reply in a fake
  ticket; generated truth table matches the server catalog; storage-key
  inventory shows no secret.
- Related: LAW-FE-DEMO-01, LAW-SYNC-01, LAW-MONEY-01, LAW-PRIVACY-01,
  LAW-TENANT-01, LAW-DAFTAR-01, LAW-BOTUI-01, LAW-CREATE-01.

## LAW-PANEL-01 and LAW-FE-I18N-01 — Breakpoint inventory, motion inventory, direction isolation of user data (amendment)

- Status: amendment approved 2026-12-31, court cycle 5 (C5-29 jury 22-2,
  C5-30 jury 21-3, C5-31 jury 23-1, C5-32 jury 23-1, C5-33 jury 23-1,
  C5-34 jury 23-1, C5-35 jury 22-2, C5-39-1 jury 22-2, C5-40-1 jury 23-1).
- Rule added: panel breakpoints are inventoried generated, every value
  mapped to the shared constants 768 and 1100 or a named exception with a
  reason, consumed from one source by CSS and hook alike; the three 390
  checks run report-first with a baseline and gate only on new errors.
  Route error boundaries and a cancellable request layer land before any
  version upgrade; code splitting and a bundle budget are measured before
  and after, and the Vite 8 trial runs only after profiling on a separate
  branch. The Radix base stays locked in scripts until the owner decides
  Radix vs Base UI; window.confirm and hard-coded colours end. Text outside
  i18n moves in counted batches, and user data is direction-isolated so an
  embedded Latin, number or link never reorders Persian text. Axe and ARIA
  snapshots run report-first with a baseline, focus is never obscured, and
  overlay keyboard behaviour is proven. Motion is inventoried: transform
  and opacity only, with a calm reduced-motion equivalent and no stuck
  text; the real-phone frame carries safe-area, dvh, visible focus and
  forced contrast. Container query is a trial technology for cards in
  narrow columns, never a silent replacement of the breakpoint law.
- Evidence: review 3 measured 410 panel src files with 30 breakpoint values
  (599, 959 and 960 most frequent), 14920 Persian characters outside i18n,
  truncate in 5 places and safe-area in 24; review 4 found motion without
  an inventory and the phone frame unproven on a real device class.
- Test: breakpoint inventory before and after with counts per value;
  screenshots at 390, 768, 1024 and 1440 with zero horizontal overflow;
  overlay opens and closes by keyboard only with focus return and Escape;
  i18n batch baseline shrinks and direction-isolation golden cases pass;
  axe and ARIA baseline with only new errors gating; bundle budget measured
  before and after; motion inventory shows transform and opacity only with
  reduced-motion equivalents.
- Related: LAW-FE-CARD-01, LAW-FE-A11Y-01, LAW-FE-ROUTE-01,
  LAW-FE-CONFIRM-01, LAW-FE-PERF-01, LAW-DIGITS-01, LAW-SYNC-01,
  LAW-RUN-01.

## LAW-TEST-01 and LAW-CI-01 — Coverage by law and diff; skip ledger and shared fake harness; release evidence bound to digest (amendment)

- Status: amendment approved 2026-12-31, court cycle 5 (C5-41-1 jury 23-1,
  C5-42-1 jury 23-1, C5-43-1 jury 22-2, C5-44-1 jury 22-2,
  C5-45-1 jury 23-1, C5-48-1 jury 24-0).
- Rule added: coverage is measured by law and by diff, never by one global
  percentage and never chasing 100; the law-diff-coverage report names the
  governing law of every covered and uncovered changed path. Every skipped
  test sits in the skip ledger with owner and deadline, and the shared fake
  Telegram and fake TON harness is versioned once for all bots. Load and
  flood scenarios run locally and report-only with machine label, fairness
  between instances proven before any optimisation. Release evidence is
  bound to the binary digest: SBOM, provenance and govulncheck run on the
  binary that ships, and the known-limitations and release-notes report is
  generated per bot from the laws. The Bot API radar is machine-readable
  with an owner and review date per entry. Signing provider and cost and
  load target per instance stay owner decisions.
- Evidence: review 4 scanned 6 trees and found benchmarks and parallel
  tests at 0, skips without a ledger, fake harnesses copied per bot,
  release evidence not bound to digest, and no per-bot known-limitations
  ledger.
- Test: law-diff-coverage report maps changed paths to governing laws;
  skip without owner or deadline fails the check; one harness version runs
  the golden journey of two bots; flood run reports per-class p95 and
  per-instance share with fake 429 counts; release evidence digest equals
  the shipped binary digest; radar entries each carry owner and review
  date.
- Related: LAW-NOSKIP-01, LAW-PAY-01, LAW-TENANT-01, LAW-BOTUI-01,
  LAW-WEBHOOK-01, LAW-SYNC-01, LAW-GRAPH-01, LAW-SOURCE-01.

## LAW-GRAPH-01 — Cycle-5 synonyms: customer journey and test coverage (amendment)

- Status: amendment approved 2026-12-31, court cycle 5 (C5-25 jury 24-0,
  C5-27 jury 23-1, C5-41-1 jury 23-1, C5-48-1 jury 24-0), applied in the
  same cycle.
- Rule added: the bilingual synonym set grows by the cycle-5 false
  negatives, each on its governing law as a primary keyword: customer
  journey on LAW-PRODUCT-01 beside the Persian form that already worked,
  and test coverage in both languages on LAW-TEST-01. Support and ticket
  already rank LAW-FE-SUPPORT-01 first by primary keyword from cycle 4;
  that ranking is re-proven in the cycle-5 query proof instead of being
  re-added.
- Evidence: cycle-5 queries returned 0 for customer journey while the
  Persian form returned 3 with LAW-PRODUCT-01 first, and 0 for both test
  coverage forms while coverprofile exists in source and LAW-TEST-01 and
  LAW-CI-01 govern.
- Test: Persian and English query proof in the cycle-5 court report,
  governing law first for every concept, graph check with 0 errors and
  self-test green.
- Related: LAW-NOSKIP-01, LAW-PRODUCT-01, LAW-TEST-01, LAW-FE-SUPPORT-01.

## Registry entries approved in court cycle 5

- IDEA-shared-callback-template — Shared signed callback template in kit with callback data budget | status: adopt | laws: LAW-BOTUI-01, LAW-SIGN-01, LAW-TEST-01 | keywords: ایده, idea, دکمه, button, callback, امضا, signed, تلگرام, telegram
- REPORT-subject-acl-equality — Subject and ACL equality proof generated from one list with closed product names | status: adopt | laws: LAW-NATSACL-01, LAW-NATS-01, LAW-PAY-01 | keywords: گزارش, report, ناتس, nats, امنیت, security, هویت, identity
- REPORT-storage-key-inventory — Browser storage key inventory holding no secret and no second truth | status: adopt | laws: LAW-BOTUI-01, LAW-FE-CACHE-01, LAW-SYNC-01 | keywords: گزارش, report, ذخیره مرورگر, storage, کلید, key, پنل, panel
- REPORT-flood-queue-ledger — Flood and send queue ledger per bot with per-chat and per-instance fairness | status: adopt | laws: LAW-BOTUI-01, LAW-FRAUD-01, LAW-OBS-01 | keywords: گزارش, report, ارسال, send, صف, queue, تلگرام, telegram
- REPORT-panel-motion-inventory — Panel motion inventory transform and opacity only with reduced-motion equivalent | status: adopt | laws: LAW-PANEL-01, LAW-FE-A11Y-01, LAW-FE-PERF-01 | keywords: گزارش, report, حرکت, motion, موشن, انیمیشن, animation, پنل, panel
- REPORT-law-diff-coverage — Coverage by governing law and diff never one global percentage | status: adopt | laws: LAW-TEST-01, LAW-CI-01, LAW-NOSKIP-01 | keywords: گزارش, report, پوشش تست, coverage, تست, test, کیفیت تست, test quality
- REPORT-skip-ledger-fake-harness — Skip ledger with owner and deadline and shared versioned fake Telegram and TON harness | status: adopt | laws: LAW-TEST-01, LAW-BOTUI-01, LAW-PAY-01 | keywords: گزارش, report, تست, test, سفر طلایی, golden journey, تلگرام, telegram
- REPORT-known-limitations-release-notes — Known limitations ledger and release notes per bot generated from the laws | status: adopt | laws: LAW-GRAPH-01, LAW-SYNC-01, LAW-NOSKIP-01 | keywords: گزارش, report, انتشار, release, محدودیت, limitation, مستندات, documentation
- TECH-container-query — Container query trial for cards in narrow columns beside the breakpoint law | status: trial | laws: LAW-PANEL-01, LAW-FE-CARD-01, LAW-FE-A11Y-01 | keywords: فناوری, technology, موبایل, mobile, تبلت, tablet, پنل, panel, breakpoint
- TECH-sbom-provenance — SBOM and provenance bound to the shipped binary digest trial | status: trial | laws: LAW-CI-01, LAW-RUN-01, LAW-SOURCE-01 | keywords: فناوری, technology, انتشار, release, امنیت, security, زنجیره تأمین, supply chain
- TECH-bot-api-radar — Machine-readable Bot API radar with owner and review date per entry trial | status: trial | laws: LAW-GRAPH-01, LAW-CI-01, LAW-BOTUI-01 | keywords: فناوری, technology, تلگرام, telegram, رادار فناوری, technology radar, انتشار, release
