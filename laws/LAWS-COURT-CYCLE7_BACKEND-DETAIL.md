# Court cycle 7 backend detail — provenance, evidence, tests, related laws

Detail for the backend, security and money amendments in
`LAWS-COURT-CYCLE7.md`, from the one-Go-line amendment through the PriceSet
sale-opening order. The rules themselves live in that document; this file
keeps how each amendment was approved, what the reviews found on 2026-12-31,
the test that proves it, and its related laws. Open it when implementing or
auditing a cycle-7 backend amendment, or when checking whether a finding has
actually closed. Counts below are as found at approval, not current state.

## LAW-CI-01, LAW-RUN-01 and LAW-LEGACY-01 — One supported Go line, module boundaries, twin panel trees, radar calendar (amendment)

- Status: amendment approved 2026-12-31, court cycle 7 (C7-01 jury 23-1,
  C7-18 jury 23-1, C7-44-1 jury 23-1, C7-47-1 jury 22-2, C7-48-1 jury 24-0).
- Evidence: reviews 1, 2 and 4 scanned three Go versions in one backend
  (1.24.0, 1.25.0, 1.25.7, both 1.24 and 1.25 lines out of support at the end
  of 2026), shared at 8593 lines with 5 test files, baseprog-admin and
  dbmigrate with zero tests, two byte-identical 428-file panel trees plus an
  older third tree, and panel on react 19.1 and vite 6.3.
- Test: a go.mod scan shows one Go version or a recorded exception; build,
  vet and tests of every module are green and no module has zero tests; the
  twin-tree diff stays zero until the owner decision; golden journey and
  baselines stay green after any file split.
- Related: LAW-SYNC-01, LAW-BASEPROG-01, LAW-TEST-01, LAW-GRAPH-01,
  LAW-NOSKIP-01, LAW-PANEL-01, LAW-FE-PERF-01, LAW-SOURCE-01, LAW-DIGITS-01.

## LAW-API-01 and LAW-SYNC-01 — One body and error contract, hardened listeners, capability catalog with honest 501 (amendment)

- Status: amendment approved 2026-12-31, court cycle 7 (C7-02 jury 24-0,
  C7-15 jury 23-1, C7-17 jury 23-1).
- Evidence: review 1 counted MaxBytesReader in 7 places and
  DisallowUnknownFields in 1 across the panel backend, four listener timeouts
  at zero, and 18 unregistered 501 responses; review 2 found no CSP, HSTS or
  frame protection on the panel app, Sec-Fetch-Site unread, and proxy targets
  taken from a directory record without an allow list.
- Test: oversized body gets 413 in all 3 services; unknown field, double JSON
  and broken JSON get distinct codes; slow-header connections close at the
  cap; every 501 appears in the capability catalog and a web scan shows no
  page without capability; the app response carries all 6 headers and does
  not load in a foreign frame; cross-site, same-site and foreign-Origin
  mutating requests are rejected; public admin_url and cross-host redirect
  are rejected; live panel health answers from the reference binary with its
  version recorded.
- Related: LAW-PANEL-01, LAW-OBS-01, LAW-WEBPROJ-02, LAW-WEBPROJ-08,
  LAW-EDGE-09, LAW-TOKEN-01, LAW-RUN-01, LAW-DAFTAR-01.

## LAW-NATSACL-01, LAW-QUEUE-01 and LAW-SIGN-01 — Generated subject and ACL list, mandatory outbox and inbox, end of the shared secret on the panel path (amendment)

- Status: amendment approved 2026-12-31, court cycle 7 (C7-03 jury 24-0,
  C7-08 jury 24-0, C7-16 jury 23-1).
- Evidence: review 1 counted outbox at zero in panel backend and baseprog,
  JetStream in 9 references, and the shared secret still in 52 Go files;
  review 2 found paneld deriving its service key from the shared secret and
  one platform signing key with no kid, key list or rotation overlap.
- Test: a code scan shows no subject outside the generated list and the
  subject-acl-equality report is green for panel and baseprog; killing the
  process between commit and publish and restarting delivers the event from
  the outbox exactly once; duplicate delivery makes no second effect; a
  poison message lands in the DLQ and replays; a paneld source scan shows no
  shared secret; identity tokens with the old kid pass during overlap and are
  rejected after; expired and wrong-scope API tokens are rejected.
- Related: LAW-NATS-01, LAW-NATS-02, LAW-IDEMP-01, LAW-DAFTAR-01,
  LAW-TOKEN-01, LAW-TENANT-01, LAW-WEBPROJ-02, LAW-LEGACY-01, LAW-GRAPH-01.

## LAW-TENANT-01 and LAW-WEBPROJ-06 — Complete RLS on platform tables and a customer-route ownership matrix (amendment)

- Status: amendment approved 2026-12-31, court cycle 7 (C7-04 jury 24-0,
  C7-14 jury 24-0).
- Evidence: review 1 counted 64 tables and 123 indexes in 19 SQL files with
  ENABLE ROW LEVEL, FORCE ROW LEVEL, CREATE POLICY and WITH CHECK all zero
  across the whole panel tree; review 2 found several customer guard shapes
  with no single test proving identity comes from the session and a uniform
  not-found answer, and methodless routes outside the 166 method routes.
- Test: two-tenant tests on real Postgres reject cross-tenant read, write and
  INSERT, a connection without instance_id sees zero rows, the application
  role has no BYPASSRLS, and a catalog test proves no tenant table lacks a
  policy; the second user gets the same not-found answer on every
  instance route of the first and sees no data; registering an unguarded
  route turns the test red; a customer API token is rejected on admin and
  console routes.
- Related: LAW-TEST-01, LAW-MIGRATE-01, LAW-BACKUP-01, LAW-WEBPROJ-02,
  LAW-DAFTAR-01, LAW-NOSKIP-01.

## LAW-MIGRATE-01, LAW-API-01 and LAW-CACHE-01 — Migration engine hardening, connection budget and keyset, end of direct Redis (amendment)

- Status: amendment approved 2026-12-31, court cycle 7 (C7-05 jury 22-2,
  C7-06 jury 23-1, C7-07 jury 23-1).
- Evidence: review 1 found dbmigrate at 660 lines with zero tests and no lock
  or timeouts, LIMIT in 1 place and ORDER BY in 2 across the panel backend,
  MaxConns in 2 places and statement_timeout zero, a direct Redis adapter in
  shared with 65 references and 301 Redis references in baseprog.
- Test: all 5 migration engine scenarios are green and lock time on a busy
  fake table is recorded; hot-path plans show no full scan and deep paging
  with concurrent inserts makes no duplicate row; several fake instances on
  one Postgres prove total connections under the cap; a code scan shows no
  new direct Redis or Dragonfly connection outside the gateway, another
  instance's key is unreadable, and cache loss keeps money, quota and
  entitlement fail-closed while deletable cache only slows down.
- Related: LAW-RUN-01, LAW-BACKUP-01, LAW-TENANT-01, LAW-OBS-01.

## LAW-OBS-01 and LAW-BACKUP-01 — Bounded concurrency, hot-path benchmarks, trace and RED metrics, readiness and restore drills; reliability synonyms (amendment)

- Status: amendment approved 2026-12-31, court cycle 7 (C7-09 jury 23-1,
  C7-10 jury 22-2, C7-11 jury 22-2, C7-12 jury 23-1).
- Evidence: review 1 counted context.Background 59 times in the panel
  backend, recover in 4 places and zero in baseprog, Benchmark and pprof zero
  in the panel backend, trace and opentelemetry zero, a raw metrics listener,
  readyz zero in both trees and log.Fatal in 34 production places in
  baseprog.
- Test: a slow request of one instance does not hold another and per-key
  order holds; one job panic does not kill the process and the counter rises;
  race tests on loop and handler patterns are green; benchmark reports name
  data and machine and fuzz on broken input never panics; one fake journey is
  found by one trace id from web to database row to NATS event and a log scan
  shows no secret; cutting each dependency keeps liveness green and
  readiness red or degraded with automatic recovery, shutdown mid-request
  leaves no half effect, and the restore drill records equal counts and sums.
- Related: LAW-TENANT-01, LAW-IDEMP-01, LAW-QUEUE-01, LAW-RUN-01,
  LAW-TEST-01, LAW-DAFTAR-01.

## LAW-WEBPROJ-03 and LAW-TOKEN-01 — Revocable panel sessions and step-up authentication for money actions (amendment)

- Status: amendment approved 2026-12-31, court cycle 7 (C7-13 jury 24-0).
- Evidence: review 2 read the stateless 12-hour HMAC session cookie that by
  its own document cannot be revoked before expiry, logout clearing only the
  browser cookie, no idle cap, no kid and no __Host- prefix, negative ids
  accepted, and no fresh authentication for withdrawal, refund, manual credit
  or token swap.
- Test: after logout, password change and close-all-sessions a copied cookie
  gets 401 on every customer and operator route; an idle session expires; a
  withdrawal with a stale session demands fresh authentication; negative ids
  are rejected; graph queries for the session concept in Persian and English
  return LAW-WEBPROJ-03 first.
- Related: LAW-TENANT-01, LAW-DAFTAR-01, LAW-GRAPH-01.

## LAW-SERVER-05, LAW-WEBPROJ-08 and LAW-PRIVACY-01 — Deterministic web install, embedded dist proof, panel data inventory and browser-storage cleanup (amendment)

- Status: amendment approved 2026-12-31, court cycle 7 (C7-18 jury 23-1,
  C7-19 jury 23-1).
- Evidence: review 2 counted 14 main and 7 development web dependencies with
  caret ranges, no CI, no deterministic install or audit, no packageManager
  pin, no dist or source hash in the startup report, sessionStorage in 117
  places across 35 web files with logout clearing only the new-bot draft, and
  no audit on ledger CSV download.
- Test: deterministic install is green on a clean lockfile and red on a
  tampered one; audit and signature reports are in the cycle report; the
  startup dist hash equals the build hash of the same source and the twin
  diff stays zero; after logout no panel key remains in browser storage; CSV
  download and invoice view create audit records; the data inventory diffs
  zero against real routes.
- Related: LAW-CI-01, LAW-RUN-01, LAW-WEBPROJ-01, LAW-SOURCE-01,
  LAW-WEBPROJ-06, LAW-WEBPROJ-07, LAW-DAFTAR-01, LAW-BACKUP-01.

## LAW-DAFTAR-01, LAW-IDEMP-01 and LAW-FRAUD-01 — Audit before money, idempotency fingerprint on every panel money action, panel action caps (amendment)

- Status: amendment approved 2026-12-31, court cycle 7 (C7-20 jury 24-0,
  C7-21 jury 24-0, C7-23 jury 22-2).
- Evidence: review 2 read the operator gate executing first and auditing
  after with only a lost-audit log line on failure, sensitive reads unaudited,
  several unlike idempotency key shapes with no body fingerprint, topup with
  no key and free asset and method, settlement actions with no key, reason or
  amount confirmation, and uncapped customer and operator money actions.
- Test: with the audit store cut, withdrawal, manual credit, settlement
  release and permission change none execute; invoice and CSV reads create
  records; a price-change record carries previous and next values and no
  secret; the same key with another amount, plan or hash errors clearly and
  moves no second money; duplicate topup credits once; duplicate settlement
  release pays once and is rejected without a reason; repeated bot creation,
  token swap and topup hit the rate cap; manual credit above the threshold
  demands second approval; repeated CSV hits the rate cap with an audit
  record.
- Related: LAW-LEDGER-01, LAW-OBS-01, LAW-WEBPROJ-06, LAW-PAY-01,
  LAW-MONEY-01, LAW-ADS-01, LAW-DEBIT-01, LAW-TENANT-01, LAW-WEBPROJ-03.

## LAW-SUBSCRIPTION-01, LAW-WEBPROJ-04 and LAW-WEBPROJ-06 — PriceSet in the panel, end of sample prices on the real path, one console and bot truth, sale-opening order (amendment)

- Status: amendment approved 2026-12-31, court cycle 7 (C7-22 jury 24-0,
  C7-24 jury 22-2).
- Evidence: review 2 counted PriceSet at zero across the whole panel, mock
  products purchasable with sample prices, a mock plan purchase completing at
  zero while the page showed a sample price, demo building a full fake-owner
  admin page for any visitor, plan controls validated then answered 501, and
  web money as float divided by 1e9.
- Test: a seed without PriceSet shows no price in the store and its purchase
  is rejected; cutting creator errors the catalog instead of mock; demo
  without the build flag builds no admin page; a large minor amount stays
  exact in display and sums; the fake buy, renew, topup and campaign journey
  is green on a phone from the reference binary with the same price and state
  in the matching bot; no customer button without a real backend stays
  unlabelled.
- Related: LAW-MONEY-01, LAW-PAY-01, LAW-SYNC-01, LAW-LEDGER-01,
  LAW-WEBPROJ-01, LAW-WEBPROJ-07, LAW-NOSKIP-01.

