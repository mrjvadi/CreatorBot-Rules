> Superseded on identity: `SERVICE_HMAC_SECRET` is removed; per-service/per-instance Ed25519 identity applies (LAW-SECCLOSE-01 in laws/LAWS-SECURITY-CLOSE.md). Mentions below are historical.

# Court cycle 1 laws — approved by court 2026-12-31 (48 specialists, 24 jury, 3 judges)

The 32 laws below were approved in project-court-24h cycle 1 on 2026-12-31, from reviews
1 to 4 (51 proposals); the jury vote and judges' decision are in cycle-1-court-fa.md. Five
of them, marked "(amendment)" in their titles, amend earlier laws and state only what they
add. Provenance, the evidence as found that day, the proving test, rollback and related
laws for each law are in the detail files at the end.

Standing rules bind every law below. Work is local only, with fake/test data: no push, no
production, no real money. The owner sells subscriptions and is never a money intermediary,
with exactly two approved exceptions: the platform's own advertising, and commission on
limited NFT-like bot copies. There is one shared payment path, kit/payments and botpay on
TON, with card-to-card only inside botpay. Numbers always use English digits. Other bots'
sources are inspiration only, never reused. The news bot stays in the drawer. Owner
decisions — real prices, the legal choice on Telegram Stars vs TON, the Dragonfly licence,
the final reference panel tree, suppliers, market, retention periods, SLA numbers and load
targets — are recorded below as owner questions and are never invented. Where a law says
"every bot", it means every product bot, however many there are; the original evidence and
tests in the detail files were written when there were 17.

## Money, subscription and product

## LAW-SUBSCRIPTION-01 — One PriceSet, versioned price catalog, explicit subscription state machine

- Scope: backend, frontend/web, bot, panel — every sale path: web, Creator, every product bot.
- Rule: the price catalog is versioned and immutable in one place, and every sale path reads
  the same PriceSet. Until the owner's real prices exist, PriceSet=false and real sales stay
  closed in every path; no demo price is shown as real. A subscription has an explicit state
  machine: trialing, active, past_due, grace, canceled, expired. Entitlement is computed
  from state and time by one shared function; a billing event never rewrites access
  directly. Plan change and proration are explicit integer rows, and the debit message
  carries amount, reason and balance after. Real prices, grace length and proration policy
  are owner questions.

## LAW-LEDGER-01 — Double-entry integer ledger is the only money truth; unknown state stays pending

- Scope: backend, bot, frontend/web — wallet, botpay, ads settlement, every money movement.
- Rule: every amount is an integer in the smallest unit with explicit currency and unit;
  float never carries money outside display formatting. Every money movement writes at
  least 2 rows summing to zero in the same currency in one transaction. Balance is derived
  from the ledger and checked against the balance row in the same transaction. A provider
  or TON timeout leaves the operation pending and is followed up with the same idempotency
  key, never marked failed. The ledger is reconciled daily against botpay, TON and
  card-to-card inside botpay; a difference raises an alert. Card-to-card outside botpay is
  removed. Legacy float money migrates by expand-contract to integer nanoTON.

## LAW-IDEMP-01 — Idempotent money and build effects, one key, same result on repeat

- Scope: backend, bot — payments, bot creation, ads events, membership.
- Rule: every money or build operation carries a unique idempotency key recorded in the
  same transaction as its effect; a repeat returns the previous result and applies no
  second effect. Consumers of at-least-once delivery are idempotent by event-id inbox
  (LAW-QUEUE-01).

## LAW-GROWTH-01 — Subscription growth only; fake members and mass extraction are forbidden

- Scope: backend, frontend/web, bot, panel — all growth features.
- Rule: growth comes only from subscription-shaped paths: ready industry templates with a
  live demo, a free branded tool that converts to a subscription, free channel statistics
  as a hook. Referral, if the owner approves it, is subscription credit inside the
  platform only, never cash paid to an intermediary, with caps and anti-fraud. Fake
  members, SMM panels, mass channel extraction with personal accounts, CPA settlement
  networks, deposits and unsolicited bulk messages are forbidden and must not be proposed
  again. Referral amount and cap are an owner question.

## LAW-PRODUCT-01 — Activation is first real value; no mock product in normal mode

- Scope: backend, frontend/web, bot, panel — store, Creator bot, onboarding.
- Rule: in normal mode the store never fabricates a product or a demo plan for a product
  the server does not have; a product without a server plan shows "not sellable yet".
  Activation is one event: a live bot created and its first real answer seen. A persistent
  3 to 5 step checklist in panel and Creator leads there (create bot, connect channel or
  group, first setting, see the result), and time to first value is measured. Demo data
  stays labelled demo and only in demo mode (LAW-FE-DEMO-01).

## LAW-PRIVACY-01 — Per-bot data inventory, retention, deletion, privacy policy, scoped Nil

- Scope: backend, frontend/web, bot, panel — every bot, support, Nil.
- Rule: every bot lists in its own law section what personal data it stores, where it
  sends it, how long it keeps it, and the tenant/user deletion path. Logs and the registry
  carry ids and summaries only, never message text and never secrets. Nil and support see
  only the current page and ticket, and every read is recorded in the registry
  (LAW-WEBPROJ-07, LAW-DAFTAR-01).
  A restore must not resurrect deleted data. Each bot has a reachable fa/en privacy
  policy draft; publishing identity, jurisdiction, retention periods and deletion
  deadline are owner questions. The court makes no legal decision:
  whether in-Telegram subscription sales stay on TON, add Telegram Stars inside the same
  kit/payments and botpay path, or move outside Telegram is an owner and legal-adviser
  question, and real sales do not start before that answer.

## Tenancy, identity, secrets and ingress

## LAW-TENANT-01 — Instance isolation with database role guard and RLS matrix (amendment)

- Scope: backend, frontend/web, bot, nats.
- Rule added: a shared startup guard refuses to boot when the runtime database role is
  superuser, holds BYPASSRLS, is a member of such a role, or owns a tenant table. Every
  tenant table has ENABLE and FORCE row level security, a policy with both USING and WITH
  CHECK, fail-closed transactional tenant context, and an index starting with instance_id;
  the policy function is wrapped in a scalar subquery so it runs once per query. An
  automated RLS matrix test on real Postgres proves every tenant table; a table missing
  any part turns the build red, after a report-only first phase. Hot long lists use keyset
  pagination on (created_at, id) with composite index (instance_id, created_at, id);
  OFFSET stays only for shallow admin pages. Each service declares a connection budget:
  pool cap per instance times instance count, with statement_timeout and
  idle-in-transaction timeout; any pooler decision must prove tenant context
  compatibility, never assume it. baseprog data is either tenant-scoped with instance_id
  or explicitly declared tenant-free here.

## LAW-SIGN-01 — Signed commands and money events with per-instance keys; no shared secret

- Scope: backend, bot, nats — every service and every instance identity.
- Rule: each service and each instance holds its own NKey identity with an exact subject
  allow-list; money and ads events are signed with that instance's key; instance_id comes
  only from the credential, never from payload. The shared SERVICE_HMAC_SECRET survives
  only during migration with a removal date and a use counter, then is deleted from code
  and config. Legacy pay subjects have no publish or subscribe right for any role; every
  subject is either in the versioned allow-list or removed. Telegram callbacks and
  ads/membership events are accepted only with per-instance signature, nonce and expiry;
  replay is refused. Every escrow or refund path outside platform ads is inventoried and
  either removed or kept only by explicit owner exception (LAW-MONEY-01).

## LAW-TOKEN-01 — Sealed secrets with envelope encryption, key_version and rotation; never logged, never plain

- Scope: backend, bot, panel — bot tokens, guardian keys, customer keys.
- Rule: each secret is encrypted with its own DEK under AES-GCM with a fresh nonce; the
  KEK stays outside the database; every record carries key_version; writing plain is
  refused in the store layer; logs print secret fields only through an allow-list and
  token-shaped values are masked automatically; rotation runs with a two-version overlap.
  KEK backup is separate from database backup and restore is drilled; KEK provider or
  location is an owner question.

## LAW-WEBHOOK-01 — Authenticated Telegram ingress: secret_token, explicit allowed_updates, update dedupe

- Scope: backend, bot, edge — every bot webhook.
- Rule: every webhook is registered with a secret_token and every request is checked
  against it; allowed_updates is the explicit list that bot's laws need, never the default
  all-updates; update_id dedupe lives in the shared kit.

## LAW-EDGE-09 — One safe-fetcher for user URLs: SSRF, traversal and egress

- Scope: backend, bot, edge, panel — downloader, CDN, webhook, link preview, every
  user-supplied URL fetch and file path.
- Rule: one shared safe-fetcher in kit: https and allowed ports only, allow-list wherever
  the destination is known, every resolved IP validated with private, loopback, link-local,
  metadata and mapped IPv6 ranges refused, connection to the validated IP with original
  SNI and Host (DNS rebinding closed), redirects re-validated per hop, size and time caps.
  File paths stay under a fixed root; parent traversal and symlinks escaping the root are
  refused. Service egress leaves from an edge and never reaches the internal network
  (LAW-EDGE-01, LAW-EDGE-05).

## LAW-CACHE-01 — Dragonfly behind cache gateway with eviction classes (amendment)

- Scope: backend, bot, panel.
- Rule added: the cache gateway is the only path; identity and instance_id come from the
  credential, keys carry the tenant prefix, with TTL and value size caps. Two documented
  classes: evictable cache, and eviction-sensitive data such as locks, quota and
  entitlement, which either sits in a no-eviction Dragonfly class or is not cached at all
  and stays fail-closed. Commands actually used are checked against the Dragonfly
  compatibility table. Gateway failure falls back to the source of truth with short
  timeout and circuit breaker; rollback per bot is switching its cache off, never returning
  to direct connection. The Dragonfly licence for selling the platform is an owner question.

## LAW-DAFTAR-01 — Append-only registry with Head anchor, read identically by panel and Creator (amendment)

- Scope: backend, frontend/web, bot, panel, registry.
- Rule added: every important action of every bot and the platform writes one append-only
  hash-chained record with secrets refused; the Head is anchored periodically so deleting
  the tail is also detected; panel and Creator read the same registry as one truth;
  correction is a new reversing record only. The mandatory action list per bot is recorded
  with this law. Switching a bot writer off temporarily requires an alarm and a recorded
  gap, never silent loss.

## Delivery, data and runtime

## LAW-QUEUE-01 — Delivery class per subject: core for losable, JetStream plus outbox for must-not-lose

- Scope: backend, bot, nats — every NATS subject and every must-not-lose event: money,
  advertising, bot creation, membership.
- Rule: every subject is classified in its contract. Synchronous request/reply runs on
  core with a deadline and a private inbox (LAW-NATS-02). Every must-not-lose event runs
  on JetStream with a durable consumer, explicit ack, AckWait longer than processing time,
  MaxDeliver with backoff, and a stable Nats-Msg-Id taken from the event id. The dead
  letter queue is a real replayable stream built from the max-deliver advisory, never a
  core publish that can itself be lost. The event row is written in the same database
  transaction as the business change (transactional outbox), a relay publishes with
  FOR UPDATE SKIP LOCKED, and the receiver records an inbox row with the unique event id
  in the same transaction as its effect. Delivery stays at-least-once, so every consumer
  stays idempotent (LAW-IDEMP-01). No retry sleep inside a subscription goroutine.

## LAW-API-01 — One shared HTTP contract: timeouts, body caps, error shape, pagination

- Scope: backend, bot, frontend/web, panel — every http.Server and every list endpoint,
  in Creator, wallet, ads, every product bot, baseprog, panel.
- Rule: no server is built outside the shared kit constructor. It sets
  ReadHeaderTimeout, ReadTimeout, WriteTimeout, IdleTimeout, MaxHeaderBytes and a request
  body cap. Large upload/download and long-lived streams are explicit documented
  exceptions that take their own deadline through ResponseController. API errors have one
  shape: error code, message, trace id. List pagination follows one contract (keyset for
  hot lists; see the LAW-TENANT-01 amendment and TECH-keyset-pagination).

## LAW-MIGRATE-01 — One migration engine, expand-contract, lock timeouts, concurrent index

- Scope: backend, bot — Creator, baseprog and every product database.
- Rule: the kit migration engine is the only engine: numbered files, checksum in
  schema_migrations, advisory lock for a single run, expand-only lint, separate contract
  files, no-transaction marker for CREATE INDEX CONCURRENTLY. Every migration carries a
  short lock_timeout and statement_timeout so it fails fast instead of locking the app.
  New constraints are NOT VALID then VALIDATE. Indexes on large tables are concurrent
  only, with INVALID index cleanup after failure. Drop, rename and type change happen
  only in a contract file after one full release cycle. Baseline of an existing database
  is proven by checksum on a test copy before the engine is unified there.

## LAW-OBS-01 — Secret-free structured logs, RED metrics, trace id, real readiness

- Scope: backend, bot, agent, frontend/web, panel.
- Rule: one observability contract in kit: structured slog with trace id and instance_id
  and no secrets, RED metrics labelled by route template never raw path, latency
  histograms for NATS, database and Telegram, and queue metrics: outbox age, DLQ depth,
  delivery attempts, cache hit and miss. Money is never summed in float metrics. Liveness
  is process-only; readiness is the health of the dependencies that service needs, with
  short timeouts and no cascade. OpenTelemetry is the neutral export format on trial;
  provider choice and monthly cost cap are owner questions. Sampling and cardinality caps
  from the start; exporter can be switched off and local logs remain.

## LAW-RUN-01 — One reference tree and one Go version per section (amendment)

- Scope: backend, frontend/web, bot, panel, edge, nats, agent, registry.
- Rule added: every module builds on one pinned Go version (Go 1.25, TECH-go-1-25) with a
  pinned toolchain, upgraded module by module with tests; no manual GOMAXPROCS pinning in
  containers. Each section declares one reference tree; divergent copies are auto-synced
  or archived with a README. The shared kit is the single source for telegramapi, daftar,
  payments and cache gateway; other trees import, never copy. The final panel reference
  tree (bot-panels-frontend with sidebar-07, or moving it into panel-integration-src) is
  an owner question; until the answer, panel code changes stay queued so the wrong tree is
  not edited. Go 1.25 itself is on hold in the registry: end of support 2026-08-19, radar
  decision in court cycle 2.

## LAW-LEGACY-01 — Legacy removal has a date, a counter and a removal proof

- Scope: backend, bot, nats, frontend/web, panel.
- Rule: every legacy path (shared secret, legacy pay subjects, divergent tree copies, old
  migration engines, direct Redis) carries a removal date and a use counter; when the
  counter reaches 0 the path is deleted and the deletion is proven by scan and test. A
  divergent copy is either auto-synced from the reference tree or archived with a README
  and date, never silently kept. The reference tree per section is recorded under
  LAW-RUN-01; the final panel reference tree is an owner question.

## LAW-BOTUI-01 — Telegram text and buttons on Bot API 10.5, one truth web and Creator (amendment)

- Scope: bot, backend, panel.
- Rule added: one shared telegramapi package in kit speaks Bot API 10.5: BotFullInfo
  separate from User, setMySettings, getManagedBotToken, replaceManagedBotToken,
  DisabledButton, sendMessageDraft, and typed errors for 429 with retry_after and
  message-not-modified. No direct api.telegram.org call outside kit, proven by scan. Every
  bot migrates separately behind the old path; rollback is one revert per bot. Callback
  data is at most 64 bytes and never carries price, plan or sensitive data; every button
  is registered in the edit-or-new-message matrix; stale buttons have no effect and forged
  callbacks are refused. A one-truth table per customer capability (name, price, cap,
  status) binds web, Creator and each product bot: each row is implemented on both sides
  or its absence is written in the law with a reason.

## Quality gates

## LAW-TEST-01 — Two-tenant integration test on real Postgres, NATS and cache, per bot

- Scope: backend, bot, frontend/web, panel — every product bot and the platform services.
- Rule: each bot has one standard integration test behind a separate build tag: two
  instances with their own data, cross-tenant read and write must be refused, a DSN role
  with BYPASSRLS or superuser must be refused at startup, a forged signed event must be
  refused, and a repeated payment with the same idempotency key has exactly one effect.
  Fake/test data only, separate test database, never production.

## LAW-CI-01 — CI gates: race, govulncheck, static analysis, frontend checks, one Go version

- Scope: backend, bot, frontend/web, panel, registry — every module and the panel build.
- Rule: CI runs gofmt, vet and tests plus race on concurrent and money packages,
  govulncheck on every module, golangci-lint with staticcheck and gosec and errcheck on
  new debt first (baseline for old debt), and the frontend build with check-digits and
  check-i18n. Every module declares the same Go version (TECH-go-1-25) or its difference is
  written in the registry detail file with a reason. A gate starts report-only and becomes blocking
  after stable cycles; each gate is a separate job that can be switched off alone.

## Frontend and panel

## LAW-FE-A11Y-01 — WCAG 2.2 AA is the panel standard; mobile, tablet rail and motion budget

- Scope: frontend/web, panel.
- Rule: WCAG 2.2 AA is the measurable panel standard: touch target at least 24 by 24px
  and 44px for primary buttons, focused element never fully obscured (scroll-padding for
  sticky header and floating button), visible focus everywhere, drag alternatives,
  accessible login (one-time Telegram link already fits). Layout: below 768px mobile with
  bottom bar, 768 to 1099px a 72px rail with labels and a 264px overlay, from 1100px the
  full sidebar. Motion: MotionConfig reducedMotion=user at the root, spatial animation
  replaced by fade when the user asks for less motion, page transition at most 250
  milliseconds, no layout animation on long lists, no per-row animation, no scroll jump.

## LAW-FE-CARD-01 — Spacious cards, full single-line labels, truncation only for user data

- Scope: frontend/web, panel.
- Rule: large spacious dark cards with tidy label/value rows on phone, the owner's
  reference quality bar. Important labels are never truncated; truncation is allowed only
  for user data such as names and handles, with the full value on the detail page.
  Semantic colour tokens only, no hard-coded active-menu colour; light and dark themes
  both checked. Management dialogs become full pages or are named one by one as legal
  exceptions in the laws registry.

## LAW-FE-ROUTE-01 — No-refresh navigation with scroll and draft preserved

- Scope: frontend/web, panel.
- Rule: navigation never refreshes the page; scroll position and form drafts survive
  route changes and dialog-to-page moves; heavy pages load lazily at the route boundary
  without layout jump or state loss.

## LAW-FE-STATE-01 — Every page has honest loading, empty, error and stale states

- Scope: frontend/web, panel, bot.
- Rule: a page or bot screen never shows fabricated progress or silent stale data; build
  progress percent comes from the real backend saga stage, ready only after real health
  (LAW-CREATE-01). Loading, empty, error and retry states are designed per page, in fa
  and en.

## LAW-FE-DEMO-01 — Demo data is labelled demo and never enters normal mode

- Scope: frontend/web, panel, bot.
- Rule: demo and mock data carry a visible demo label, exist only in demo mode, and never
  merge into a real page in normal mode. Returning to labelled demo is the rollback for a
  half-connected real API; real ticket or order data is never touched by that rollback.

## LAW-FE-SUPPORT-01 — Real ticket API with SLA and CSAT, Nil scoped to page and ticket

- Scope: frontend/web, panel, backend, bot.
- Rule: the real ticket API connects under the same scoped-Nil contract that
  check-support-context already proves. Every ticket carries priority, first-response and
  resolution deadlines, and after resolution a 1-click satisfaction question. SLA numbers
  and support hours are owner questions; the court invents no number. The floating
  support button never overlaps content at 390 or 768px and respects the safe area.
  Customer console/support stays clearly different from platform management.

## LAW-FE-CONFIRM-01 — Amount-bearing confirmation for money and destructive actions

- Scope: frontend/web, panel, bot.
- Rule: money and destructive actions confirm with amount, reason and resulting balance
  where money moves, through the panel's own Confirm, never window.confirm. The same rule
  binds bot buttons (LAW-BOTUI-01).

## LAW-FE-I18N-01 — Language and RTL from i18n, logical CSS, English digits in docs too

- Scope: frontend/web, panel, bot.
- Rule: no hard-coded user text or hard-coded direction outside i18n; direction comes
  from language; layout uses logical CSS properties (start/end) and physical directionals
  are caught by an automatic check. Every fa key has an en key and the reverse, in panel
  and in every bot. English digits everywhere including active product documents and the
  Telegram UX standard document (LAW-DIGITS-01); user input and regex are the only scan
  exceptions. Incomplete en stays honestly labelled.

## LAW-FE-PERF-01 — Frontend performance budget measured before optimisation

- Scope: frontend/web, panel — customer pages first, then admin.
- Rule: a fixed budget for initial customer-page weight and interaction time is measured
  in prebuild after route and i18n code splitting (LAW-WEBPROJ-08); profile on a slow
  phone first, then optimise. Good Core Web Vitals at the 75th percentile: LCP at most
  2.5 seconds, INP at most 200 milliseconds, CLS at most 0.1. React Compiler is a trial
  technology entry only, adopted only with before/after measurement.

## LAW-FE-CACHE-01 — Browser storage holds no secret and no second truth

- Scope: frontend/web, panel.
- Rule: browser storage never holds tokens, secrets or money truth; cached panel data is
  labelled with its age and revalidated against the backend, which stays the one truth
  (LAW-SYNC-01). Server cache follows LAW-CACHE-01 only.

## Technology, idea and report registry

Cycle 1 also registered 26 technologies, 8 ideas and 18 report types, each with a status
(adopt = approved choice, trial = measured trial only, hold = waiting on an owner answer),
its governing laws and Persian/English keywords for the graph (LAW-GRAPH-01). The entries
themselves are in the registry detail file below, one line each in the form the graph
builder parses. Three are on hold: Go 1.25 (end of support 2026-08-19, radar decision in
court cycle 2), Dragonfly (licence question open) and the panel component base, Base UI or
Radix (owner confirms).

## Detail Files

- `~/workspace/custom-skills/platform_laws/LAWS-COURT-CYCLE1_BACKEND-DETAIL.md` — court
  provenance (proposal, jury vote), 2026-12-31 evidence snapshot, proving test, rollback
  and related laws for LAW-LEDGER-01, LAW-IDEMP-01, the tenancy/identity/secrets/ingress
  laws, the delivery/data/runtime laws and the quality gates. Open with `muse.read` when
  implementing or testing one of those laws.
- `~/workspace/custom-skills/platform_laws/LAWS-COURT-CYCLE1_PRODUCT-FRONTEND-DETAIL.md`
  — the same detail for LAW-SUBSCRIPTION-01, LAW-GROWTH-01, LAW-PRODUCT-01,
  LAW-PRIVACY-01 and the frontend/panel laws. Open with `muse.read` when implementing
  or testing one of those laws.
- `~/workspace/custom-skills/platform_laws/LAWS-COURT-CYCLE1_REGISTRY.md` — all 52
  technology, idea and report-type entries verbatim, one line each, with status, governing
  laws and keywords. Open with `muse.read` when choosing a technology, idea or report
  type, or checking an entry's status; keep the one-line form, the graph builder parses it.
