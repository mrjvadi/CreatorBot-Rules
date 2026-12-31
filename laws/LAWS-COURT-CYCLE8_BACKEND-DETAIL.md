# Court cycle 8 backend detail — provenance, evidence, tests, related laws

Detail for the backend, security, money and queued-cycle amendments in
`LAWS-COURT-CYCLE8.md`. The rules live in that document; this file keeps how
each amendment was approved or applied, what the reviews found on
2026-12-31, the test that proves it, and its related laws. Open it when
implementing or auditing a cycle-8 backend amendment, or checking whether a
finding has actually closed. Counts are as found at approval, not current
state.

## LAW-NOSKIP-01 and LAW-TEST-01 — What "applied" means: built, wired, route-tested, inspector-approved (amendment)

- Status: amendment approved 2026-12-31, court cycle 8 (C8-24 jury 23-1,
  C8-13A jury 24-0, C8-48-1 jury 24-0).
- Evidence: review 1 scanned panel/internal/court7 (704 lines, 44 functions,
  10 tests) imported in exactly 1 place outside itself; review 2 found only
  3 of its contracts wired into paneld and the rest uncalled, several as
  in-process memory maps; review 3 scanned src/court7.ts with 13 exports and
  0 importing files; review 4 found the Bot API registry, motion budget,
  visual baseline, harness and load contract all written and none executed
  on the real path, and fresh graph false negatives in both languages.
- Test: the four-column matrix exists for cycles 1 to 8 with evidence links
  and no green row without route test and inspector record; with a test
  PriceSet and any one sale gate open, buying is rejected in panel and bot;
  the fixed graph concepts return the governing law or report first in
  Persian and English with graph build at zero errors.
- Related: LAW-GRAPH-01, LAW-SYNC-01, LAW-RUN-01, LAW-MONEY-01,
  LAW-SUBSCRIPTION-01, LAW-PRODUCT-01, LAW-DIGITS-01, LAW-SOURCE-01.

## LAW-BOTADMIN-01, LAW-QUEUE-01 and LAW-DAFTAR-01 — Standard admin panel applied bot by bot (amendment)

- Status: amendment approved 2026-12-31, court cycle 8 (C8-13A jury 24-0).
- Evidence: review 1 found only pvme with a complete admin panel
  (LAW-BOT-PVME-04) and every other bot holding fragments or nothing; the
  owner skill telegram_bot_admin_panel and LAW-BOTADMIN-01 are already in the
  central graph governing all 18 bots with Persian and English queries
  proven.
- Test: per bot, dashboard counts equal the store; broadcast to a test
  segment shows count confirmation, progress, cancel and delivery report and
  pin/unpin/delete are verified; block/unblock and mandatory-join resume
  work; forged admin callback is rejected and every admin action has an
  audit row; the inspector approves each bot independently. The per-bot
  checklist is recorded in the admin-panel-matrix report.
- Related: LAW-BOTUI-01, LAW-PANEL-01, LAW-TENANT-01, LAW-PAY-01,
  LAW-MONEY-01, LAW-DIGITS-01, LAW-SYNC-01, LAW-GRAPH-01, LAW-BACKUP-01.

## LAW-CI-01, LAW-RUN-01 and LAW-LEGACY-01 — One supported Go line everywhere, one CI, twin panel endgame (amendment)

- Status: amendment approved 2026-12-31, court cycle 8 (C8-01 jury 22-2 as
  amended by the judges, C8-18 jury 23-1, C8-44-1 jury 23-1, C8-47-1 jury
  22-2, C8-48-1 jury 24-0).
- Evidence: review 1 counted 3 Go lines (panel 10 modules on 1.25.0, baseprog
  2 on 1.25.7, products 11 and wiring 21 on 1.24) and log-collector with 0
  tests; review 2 found both CI files on floating action tags and no proof
  the embedded dist came from the same source; review 4 found the applied
  cycle 7 CI itself floating (checkout@v4, setup-go@v5, setup-node@v4,
  ubuntu-latest, govulncheck@latest, a swallowed audit step, a release job
  that only echoes), the old CI alive beside it, the Go job testing only the
  court7 package, 414 byte-identical twin files, and the side webs on older
  react/vite/tailwind lines with no verdict.
- Test: a go.mod scan shows one supported Go version or a recorded exception
  and every module builds, vets and tests green with no zero-test module; a
  workflow scan shows no action without a full SHA, one workflow on the tree,
  and a planted floating action, second Go version, red panel check,
  mismatched digest and swallowed security step each turn red; twin-tree diff
  stays zero until the owner verdict and the golden journey and baselines
  stay green after any split; verdictless webs count zero.
- Related: LAW-SYNC-01, LAW-BASEPROG-01, LAW-TEST-01, LAW-GRAPH-01,
  LAW-NOSKIP-01, LAW-PANEL-01, LAW-FE-PERF-01, LAW-SOURCE-01, LAW-DIGITS-01,
  LAW-WEBPROJ-01, LAW-WEBPROJ-08, LAW-SERVER-05.

## LAW-API-01, LAW-SYNC-01 and LAW-WEBPROJ-02 — Shared contract wired to every handler, CSP enforced, closed proxy destination (amendment)

- Status: amendment approved 2026-12-31, court cycle 8 (C8-02 jury 24-0,
  C8-15 jury 23-1, C8-17 jury 23-1).
- Evidence: review 1 counted the shared decoder with no caller outside its
  own test, body caps in 10 places and unknown-field rejection in 4 against
  219 panel route registrations, apimanager serving with no timeouts and raw
  listeners in both trees; review 2 found CSP still report-only with no
  violation reports collected, the live paneld still an old stub because
  module replace paths are missing, the real proxy taking its destination
  from a directory record with no allow list, and direct Redis still present
  outside the gateway.
- Test: an oversized body gets 413 in all 3 services; unknown field, double
  JSON and broken JSON get distinct codes; a slow-header connection closes
  at the cap; code scans show zero raw body reads and raw listeners outside
  the exception list and every 501 in the capability catalog; the live paneld
  response carries all 6 headers, does not load in a foreign frame, rejects
  the 3 foreign POST shapes, and its binary hash equals the build of the
  same source; a public admin_url and a cross-host redirect are rejected in
  all 3 proxies; a fresh direct cache connection turns the CI scan red. The
  inspector proves this with real requests, not unit tests.
- Related: LAW-PANEL-01, LAW-OBS-01, LAW-NOSKIP-01, LAW-WEBPROJ-08,
  LAW-RUN-01, LAW-EDGE-09, LAW-CACHE-01, LAW-DAFTAR-01, LAW-TEST-01.

## LAW-NATSACL-01, LAW-QUEUE-01 and LAW-SIGN-01 — Generated subject list, durable outbox, shared-secret counter and kid rotation (amendment)

- Status: amendment approved 2026-12-31, court cycle 8 (C8-03 jury 24-0,
  C8-08 jury 24-0, C8-16 jury 23-1).
- Evidence: review 1 counted 21 shared-secret references in the panel tree,
  the kid key ring built but uncalled, subject classification only as a list
  inside the contract package, and an in-memory outbox with no table and no
  caller so a crash loses exactly the events that must not be lost; review 2
  found paneld still requiring the shared secret, the secret in 11 panel
  files and more in audit and wiring trees, one platform signing key for
  every instance identity, and API tokens with hash and one-time display but
  no scope or expiry.
- Test: a code scan shows no subject outside the generated list and the
  subject-acl-equality report is green for panel and baseprog; killing the
  process between commit and publish and restarting delivers the event from
  the outbox with exactly one effect, duplicate delivery makes no second
  effect, and a poison message lands in the DLQ and replays; an old-kid
  token passes during overlap and is rejected after, and expired and
  wrong-scope API tokens are rejected; the shared-secret counter decreases
  every cycle and reaches zero in the owner queue cycle. The inspector
  proves rejection with a forged message and an unknown kid.
- Related: LAW-NATS-01, LAW-NATS-02, LAW-IDEMP-01, LAW-DAFTAR-01,
  LAW-TENANT-01, LAW-WEBPROJ-02, LAW-LEGACY-01, LAW-GRAPH-01, LAW-TOKEN-01.

## LAW-TENANT-01, LAW-MIGRATE-01 and LAW-CACHE-01 — Tenant context in code, live RLS proof, policy shape, cache key inventory (amendment)

- Status: amendment approved 2026-12-31, court cycle 8 (C8-04 jury 24-0,
  C8-05 jury 22-2, C8-06 jury 23-1, C8-07 jury 23-1, C8-14 jury 24-0,
  C8-42-1 jury 23-1).
- Evidence: review 1 found 37 policies on the tenant setting across 11
  services and zero Go code setting it, so live execution blinds the service
  or invites switching policies off; policies cast the column to text per
  row with no once-per-query shape and no written connection budget; the
  migration engine is tested but live execution and the two-tenant test never
  ran; direct Redis remains in shared and 3 baseprog production points.
  Review 2 found the bypass-role startup check only in the uploader, FORCE
  unable to stop a bypass role, and the ownership matrix written but not a
  generated test. Review 4 found live RLS and the two-tenant harness still
  queued on the test stack.
- Test: on real Postgres, reading, writing and inserting another tenant's row
  are rejected, a connection without context sees zero rows, context never
  leaks across the pool, and the application role has no bypass; a service
  with a bypass DSN does not start; the second user gets the same not-found
  on every instance route; hot-path plans show the once-per-query shape and
  the tenant index, not a full scan with a row filter; deep paging with
  concurrent inserts makes no duplicate row; all 5 migration engine
  scenarios pass live and the previous binary passes the golden journey on
  the current schema; code scans show no fresh direct cache connection and
  every existing key has owner, class and TTL. The inspector repeats the
  empty-database run and the cross-tenant attempts independently.
- Related: LAW-TEST-01, LAW-NOSKIP-01, LAW-API-01, LAW-OBS-01, LAW-RUN-01,
  LAW-BACKUP-01, LAW-WEBPROJ-06, LAW-FE-CACHE-01, LAW-FE-STATE-01,
  LAW-PRIVACY-01, LAW-PANEL-01.

## LAW-WEBPROJ-03, LAW-DAFTAR-01, LAW-IDEMP-01, LAW-SUBSCRIPTION-01 and LAW-FRAUD-01 — Durable session, audit before money, durable idempotency, PriceSet wiring, durable caps (amendment)

- Status: amendment approved 2026-12-31, court cycle 8 (C8-13B jury 24-0,
  C8-20 jury 24-0, C8-21 jury 24-0, C8-22 jury 24-0, C8-23 jury 22-2).
- Evidence: review 2 found the real session still the old 12-hour cookie with
  no server state and no revocation, negative ids unrejected, the permission
  gate executing first and auditing after with a lost-line log, only refund
  auditing first, idempotency uncalled and in-memory with no fingerprint
  check, no in-progress state and no stored response, topup with no key and
  free asset, minor and method from the body, legacy pay subjects still in
  the tree, the catalog marking mock purchasable and answering mock with
  success when creator is down, sample prices shown while a mock purchase
  completes without money, web amounts as float numbers with 9 to 10 division
  sites, demo building a fake-admin page for any visitor, and the rate cap
  in-memory with no window and no expiry so wiring it as-is either blocks a
  real user forever or drops the cap on restart.
- Test: at route level, after logout, password change and close-all, the
  copied cookie gets 401 on customer and operator paths and still after a
  paneld restart; an idle session expires; withdrawal with a stale session
  demands fresh authentication; negative ids are rejected. With the audit
  store down, withdrawal, manual credit, settlement release, permission
  change and token swap none happen; statement and CSV reads write records;
  the lost-line counter stays zero under load. The same key with a different
  amount, plan or hash errors and moves no second money; two concurrent
  requests with one key make one effect; replay after restart returns the
  first response; repeated topup credits once; repeated settlement release
  pays once and without a reason is rejected; a legacy pay message is
  rejected. A seed without PriceSet shows no price in store or Creator and
  its purchase is rejected; creator down errors the catalog; demo without
  the flag builds no admin page; a large minor amount stays exact in display
  and summation and the web float-money scan is zero. Repeated bot creation,
  token swap, topup and CSV export hit the cap and still hit it after
  restart; manual credit above the threshold demands second approval.
- Related: LAW-TOKEN-01, LAW-TENANT-01, LAW-NOSKIP-01, LAW-LEDGER-01,
  LAW-OBS-01, LAW-WEBPROJ-06, LAW-PAY-01, LAW-MONEY-01, LAW-ADS-01,
  LAW-DEBIT-01, LAW-LEGACY-01, LAW-WEBPROJ-04, LAW-SYNC-01, LAW-DIGITS-01.

## LAW-OBS-01, LAW-BACKUP-01 and LAW-TEST-01 — Bounded concurrency, hot-path numbers, trace on the real path, readiness and restore drill (amendment)

- Status: amendment approved 2026-12-31, court cycle 8 (C8-09 jury 23-1,
  C8-10 jury 22-2, C8-11 jury 22-2, C8-12 jury 23-1, C8-43-1 jury 22-2).
- Evidence: review 1 counted background context in 250 panel and 564 baseprog
  references with recover at zero in baseprog, 1 benchmark and 2 fuzz targets
  in the whole panel tree both inside the contract package, no profile
  endpoint, fatal-exit logging in 34 baseprog and 16 panel places, no memory
  cap at any entry point, trace not carried through NATS headers, store logs,
  apimanager or baseprog, readiness at zero in both trees, the live paneld
  not rebuilt, and backup and restore unproven for most bots; review 4 found
  benchmarks at zero in 5 of 6 trees and the stepped load and lab INP never
  executed.
- Test: a slow request of one instance does not hold another and same-key
  order holds; an injected panic does not kill the process and the counter
  rises; retry spacing shows backoff and race tests pass on loop and handler;
  benchmark reports name data and machine and fuzz on broken input does not
  panic; process memory stays under its cap under test load and the
  fatal-exit scan outside entry points is zero; one test journey is found by
  one trace id from web to database row to NATS event, the log scan shows no
  secret, and the metrics listener is invisible from outside; cutting each
  dependency keeps liveness green and readiness red or degraded and recovers
  automatically, shutdown mid-request leaves no half effect, the restore
  drill records equal counts and sums, and the live paneld binary and health
  are proven. One stepped local run records p95, p99, error rate, spike
  recovery time and lab INP, and a broken threshold turns it red. The
  inspector repeats the benchmark and the kill and restore drill.
- Related: LAW-TENANT-01, LAW-IDEMP-01, LAW-QUEUE-01, LAW-RUN-01,
  LAW-DAFTAR-01, LAW-FE-PERF-01, LAW-PANEL-01, LAW-CACHE-01, LAW-NOSKIP-01.

## LAW-PRIVACY-01 and LAW-WEBPROJ-06 — Real tenant deletion and browser-storage purge on logout (amendment)

- Status: amendment approved 2026-12-31, court cycle 8 (C8-19 jury 23-1,
  C8-31 jury 22-2 in its purge part).
- Evidence: review 2 found session storage in 36 web files surviving logout
  on a shared device, no tenant-deletion path anywhere in the panel or wiring
  trees so a deletion request today has only a document, and sensitive
  downloads and views without audit; review 3 counted 102 browser-storage
  calls with the purge contract called zero times.
- Test: after logout no panel key remains in session or local storage;
  deleting a test tenant removes its rows in every table and leaves the other
  tenant intact; CSV download and statement viewing write audit records.
- Related: LAW-DAFTAR-01, LAW-BACKUP-01, LAW-TENANT-01, LAW-FE-CACHE-01,
  LAW-FE-STATE-01, LAW-PANEL-01, LAW-NOSKIP-01.

## LAW-CACHE-01 and LAW-TENANT-02 — Queued cycle part 1: regional Dragonfly gateway built (amendment)

- Status: amendment applied 2026-12-31, queued full cycle part 1
  (owner queue order, LAW-CACHE-01).
- Evidence: kit-cache-platform kit/cache built and race-tested locally
  with fake data, live-tested against local Dragonfly on 127.0.0.1:6399
  with a fake password; report queued-dragonfly-gateway-fa.md.
- Test: cross-region and unknown-product issuance refused, forged and
  class-downgraded keys refused, eviction pressure evicts only
  evictable while quota survives, store-down money/quota/entitlement/
  lock fail closed and lookup falls back, breaker opens and recovers,
  shard full/draining refuses new instances, concurrent quota never
  overshoots, adapter scan shows no direct Dragonfly marker.
- Related: LAW-TENANT-01, LAW-MONEY-01, LAW-OBS-01, LAW-TEST-01,
  LAW-NOSKIP-01, LAW-SUBSCRIPTION-01.

## LAW-ADS-REG-01 — Queued cycle part 3: per-instance ads key registry and signed settlement

- Status: applied locally 2026-12-31, queued full cycle part 3
  (owner queue order); registered in central graph by the integrator
  in the queued bring-up part, as the part report requested.
- Evidence: queued-ads-registry-src (registry.go, settle.go,
  migrations/0001_ads_registry.sql with forced RLS, unique public
  key, anti-replay PK, settlement uniqueness, from_account check),
  13 race tests green, inspector round 2 approved; report
  queued-ads-registry-fa.md.
- Test: signed view and membership settle; PriceSet=false holds
  everything pending; unsigned, tampered, other-instance signature
  claiming the victim, unknown instance and newline injection never
  settle; forgery does not burn the nonce and the legitimate event
  settles after the attack; replay and business repeat with a fresh
  nonce pay no second time; 50 concurrent copies settle exactly
  once; stale and future events refused; revoked key refused,
  rotation grace accepts both then refuses the old key; one key for
  two instances refused; unknown price does not burn the nonce; full
  replay store fail-closed.
- Related: LAW-ADS-01, LAW-BOT-ADS-02, LAW-SIGN-01, LAW-MONEY-01,
  LAW-FRAUD-01, LAW-TENANT-01, LAW-DAFTAR-01, LAW-TEST-01,
  LAW-NOSKIP-01.
