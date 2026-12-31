# Court cycle 6 backend detail — provenance, evidence, tests, related laws

Detail for the backend and money amendments in `LAWS-COURT-CYCLE6.md`, from
the shared group B runtime through observability. The rules themselves live in
that document; this file keeps how each amendment was approved, what the
reviews found on 2026-12-31, the test that proves it, and its related laws.
Open it when implementing or auditing a cycle-6 backend amendment, or when
checking whether a finding has actually closed.

## LAW-RUN-01 and LAW-SYNC-01 — shared group B runtime and wiring

- Status: amendment approved 2026-12-31, court cycle 6 (C6-01 jury 23-1,
  C6-18 jury 23-1, C6-47-1 jury 22-2, C6-48-1 jury 24-0).
- Evidence: reviews 1, 2 and 4 scanned bot-wiring-new-b and found four
  near-identical 194-line wiring copies that runtime almost never calls,
  four unlike entry points with no shared update loop, pgstore, periodic
  loop or health, go 1.24 and 1.24.0 mixed against a floating 1.25.x in the
  only CI seen, and four i18n copies of 220, 196, 260 and 77 lines with
  different hashes.
- Test: every group B bot starts from the shared runtime on fake data and
  its startup report shows the same kit version; a source scan shows no
  wiring copy and no hand-written update loop or HTTP server outside the
  shared runtime; golden journey and text snapshot of each bot stay green
  after its extraction; all go.mod files carry one Go version or a recorded
  exception.
- Related: LAW-CI-01, LAW-LEGACY-01, LAW-GRAPH-01, LAW-NOSKIP-01,
  LAW-SIGN-01, LAW-TEST-01.

## LAW-NATSACL-01, LAW-QUEUE-01 and LAW-SIGN-01 — generated subjects, signed central responses, replay ledger

- Status: amendment approved 2026-12-31, court cycle 6 (C6-03 jury 24-0,
  C6-13 jury 24-0).
- Evidence: review 1 found four subject styles in one group and empty
  subject and capability lists in the graph for all 4 bots while real
  subjects exist in code, JetStream mentioned only in 3 comments and
  mandatory events published fire-and-forget with ignored errors; review 2
  found the wiring contract unused in runtime, a 16-byte envelope key
  accepted, no kid or replay check, and unsigned central responses with a
  fixed STT event id and no voice payload or deadline.
- Test: a source scan shows no subject outside the generated list and the
  graph lists subjects for all 4 bots; killing a consumer mid-order and
  restarting shows the effect once; a poison message lands in the DLQ and
  replays; replaying the same EventID is rejected; an unsigned central
  response or one with another EventID is rejected; no pay. subject remains
  in source.
- Related: LAW-NATS-01, LAW-IDEMP-01, LAW-PAY-01, LAW-TENANT-01,
  LAW-LEGACY-01, LAW-SYNC-01, LAW-GRAPH-01.

## LAW-TENANT-01 — Postgres adapter and complete RLS for group B; actor in the service layer

- Status: amendment approved 2026-12-31, court cycle 6 (C6-04 jury 24-0,
  C6-05 jury 22-2, C6-06 jury 23-1, C6-14 jury 24-0).
- Evidence: reviews 1 and 2 found all 4 bots in-memory with no pgx or
  database/sql adapter, 3 bots with no migration at all, and the one
  music-bot schema with USING-only policies, non-composite primary keys, no
  foreign keys and no secondary indexes; music search scans and re-normalizes
  the whole archive per query; service write functions take no actor and the
  kill switch turns off every instance in one call.
- Test: two-tenant tests on real Postgres for all 4 bots, including INSERT
  and UPDATE with another instance_id rejected, a connection without
  instance_id seeing zero rows, and the runtime role with rolsuper and
  rolbypassrls both false; kill mid-order and mid-reservation and restart
  with data intact; a cross-instance reference rejected by foreign key; two
  tenants with the same private track id both intact; migration rerun and
  two concurrent runners green; EXPLAIN ANALYZE recorded for search, chart
  and lists with no full scan on a hot path.
- Related: LAW-TEST-01, LAW-MIGRATE-01, LAW-BACKUP-01, LAW-PRIVACY-01,
  LAW-LEDGER-01, LAW-IDEMP-01, LAW-NOSKIP-01.

## LAW-QUEUE-01 and LAW-WEBHOOK-01 — update inbox, event outbox, durable downloader queue

- Status: amendment approved 2026-12-31, court cycle 6 (C6-08 jury 24-0,
  C6-20 jury 23-1).
- Evidence: review 1 found inbox and outbox at zero in all 4 bots, events
  published separately after the data change with ignored errors, update
  dedupe only an in-memory seen map, and the downloader queue fully
  in-memory so queued jobs and reserved quota die on restart; review 2
  found publish errors silently dropped in all 4 bots.
- Test: kill the process mid update batch and mid download job and restart;
  every update and job has exactly one effect and dead-job quota is released
  or continued; crash between commit and publish still delivers from the
  outbox and duplicate delivery makes no second effect; an uncertain order
  reaches a definite state by re-query after restart.
- Related: LAW-IDEMP-01, LAW-PRIVACY-01, LAW-PAY-01, LAW-DAFTAR-01.

## LAW-IDEMP-01 and LAW-FRAUD-01 — idempotency fingerprint; refunded keys; caps reserved at order creation

- Status: amendment approved 2026-12-31, court cycle 6 (C6-15 jury 24-0,
  C6-09 jury 23-1).
- Evidence: review 2 found ai-credit Ask returning a settled answer before
  any owner check, a refunded key re-calling the provider and then failing
  settlement, empty keys collapsing onto one record, cross-instance flight
  waiters receiving media blocked in their own bot, and digital-shop caps
  counted only at Quote so stockpiled quotes bypass them; review 1 found
  recover at zero in all 4 bots, retry without backoff and uncapped waiters.
- Test: another user's, tier's or prompt's settled key returns no answer; a
  refunded key does not call the provider again; an empty key is rejected; a
  waiter from a blocking instance receives no media; batch orders from
  stockpiled quotes cannot pass the daily cap; a viral job keeps memory
  under its cap and extras get a clear answer; one job panic does not kill
  the process and the counter rises; race tests on queue and loop patterns
  are green.
- Related: LAW-TENANT-01, LAW-BOTUI-01, LAW-PRIVACY-01, LAW-QUEUE-01,
  LAW-OBS-01.

## LAW-API-01, LAW-EDGE-09 and LAW-FE-DEMO-01 — one panel body and error contract; hardened listener; demo on localhost

- Status: amendment approved 2026-12-31, court cycle 6 (C6-02 jury 23-1,
  C6-17 jury 23-1, C6-46-1 jury 23-1).
- Evidence: review 1 found digital-shop reading panel bodies with no
  MaxBytesReader, DisallowUnknownFields at zero in all 4 bots, and two bots
  on raw ListenAndServe with no timeouts; review 2 found the ai-credit demo
  on all interfaces with a known token and digital-shop always up on fake
  data marking PriceVerified true itself; review 4 found log.Fatal 11 times,
  raw printing 5 times and panic 3 times in group B.
- Test: an over-cap body gets 413 in all 4 panels; two JSON values, an
  unknown field and broken JSON each get their own code and none is silently
  accepted; a slow header connection is closed at the cap; demo does not
  start on a non-local address; digital-shop without a demo flag is rejected;
  an unknown CDN domain and a private redirect are rejected; a synthetic
  handler panic and synthetic escrow wording in production code are red and a
  reasoned startup panic is green.
- Related: LAW-OBS-01, LAW-SYNC-01, LAW-TOKEN-01, LAW-RUN-01, LAW-BOTUI-01,
  LAW-CI-01, LAW-NOSKIP-01, LAW-MONEY-01.

## LAW-TOKEN-01 and LAW-NIL-01 — one panel token; sealed snapshot and delivery code; named Nil approver

- Status: amendment approved 2026-12-31, court cycle 6 (C6-16 jury 23-1).
- Evidence: review 2 found four different panel-token mechanisms with no kid,
  revocation or audience, a token printed in a URL, a plaintext JSON snapshot
  holding full provider answers with no seal or validation and saved only at
  startup, delivery codes plaintext in the store, and HumanApproved as a
  self-declared boolean.
- Test: a token with an old kid, over-cap lifetime or another audience is
  rejected; a tampered snapshot, negative remaining and oversized allocation
  are rejected; restart does not revive spent credit; no printed URL carries
  a token and the store holds no plaintext delivery code.
- Related: LAW-PRIVACY-01, LAW-LEDGER-01, LAW-LEGACY-01.

## LAW-CACHE-01 — data classes and memory caps for group B in-process state

- Status: amendment approved 2026-12-31, court cycle 6 (C6-07 jury 22-2).
- Evidence: review 1 found no Redis or Dragonfly in the group and every fast
  state in process memory with no written data class: the downloader file_id
  map uncapped with no TTL and takedown scanning the whole map, and ai-credit
  answer cache, history, session and seen maps all uncapped.
- Test: building cache, history and session with very many test keys keeps
  memory under the cap; takedown of one key clears all its file_ids in every
  instance and touches no similar key; restart behaviour of each state
  matches its contract with a metric; another instance's key is unreadable.
- Related: LAW-TENANT-01, LAW-FRAUD-01, LAW-OBS-01, LAW-PRIVACY-01.

## LAW-PRIVACY-01 and LAW-DAFTAR-01 — retention executed; audit on all 4 group B bots

- Status: amendment approved 2026-12-31, court cycle 6 (C6-19 jury 23-1,
  C6-20 jury 23-1).
- Evidence: review 2 found no scheduled retention, tenant deletion path or
  data export in any of the 4 bots, uncapped history and answer cache with
  full answers in ledger and snapshot, search kept to 1000 records with no
  TTL, voice sent to central STT with no written retention, audit only 3 hits
  in ai-credit as an in-memory string, and OwnerGrant looped, non-atomic and
  ignoring step errors.
- Test: with a fake clock, expired history, cache and search are deleted by
  the scheduler run and the run is recorded; the data inventory diffs zero
  against the real schema; published events carry no extra text or identity;
  every listed sensitive act creates an audit record; cutting the bus keeps
  the payment event in the outbox and delivers it once after reconnect; a
  half-finished OwnerGrant creates no credit and daily reconciliation shows
  the difference.
- Related: LAW-BACKUP-01, LAW-NIL-01, LAW-CACHE-01, LAW-QUEUE-01,
  LAW-OBS-01, LAW-IDEMP-01, LAW-LEDGER-01, LAW-PAY-01.

## LAW-PAY-01 and LAW-MONEY-01 — payment confirmation; Stars gate fail-closed; digital-shop money model

- Status: amendment approved 2026-12-31, court cycle 6 (C6-21 jury 24-0,
  C6-24 jury 21-3, C6-45-1 jury 24-0).
- Evidence: review 2 found digital-shop taking only a PayPaid state with no
  amount, currency, buyer or reference check and a free payment kind, so
  digital goods inside Telegram were open on TON against the Stars rule;
  unpaid orders never expire; downloader receipt checks and paidRefs are
  in-memory and non-atomic; review 4 counted 322 Persian-digit lines in the
  4 design documents and escrow wording 14 and 19 times in two of them
  against LAW-MONEY-01.
- Test: confirmation with a different amount or reference delivers nothing;
  digital checkout inside Telegram on TON and on XTR both stay closed until
  the owner decision; an expired order releases its cap; two concurrent
  purchases of one attempt charge once and extend once and restart makes no
  second extension; the Persian-digit scan of the 8 documents is 0 after
  cleanup and unquarantined escrow wording is 0.
- Related: LAW-IDEMP-01, LAW-LEDGER-01, LAW-SUBSCRIPTION-01, LAW-SOURCE-01,
  LAW-DIGITS-01, LAW-GRAPH-01, LAW-SYNC-01, LAW-NOSKIP-01.

## LAW-SUBSCRIPTION-01 — PriceSet for group B; price change revokes verification; one sale gate for all 17 bots

- Status: amendment approved 2026-12-31, court cycle 6 (C6-22 jury 24-0,
  C6-24 jury 21-3, C6-28 jury 23-1).
- Evidence: review 2 found PriceSet at zero in the whole group B tree, sample
  float prices converted to nanoTON, panel price changes keeping the old
  verification, zero and negative prices unchecked, an unknown ai-credit plan
  silently becoming single, and cost caps removable to unlimited from the
  panel; review 3 found 9 bots still without registered capability in the
  graph and paysupport and consent at zero in the panel while a preview price
  shows in non-demo mode.
- Test: a seed without PriceSet does not sell; a price change revokes the
  prior verification; zero, negative and near-int64-cap prices are rejected;
  an unknown plan gives the free cap and a zero cost cap cannot be built from
  the owner panel; every group B bot with an incomplete checklist does not
  sell and a catalog scan shows no Sellable=true without PriceSet and licence.
- Related: LAW-MONEY-01, LAW-PAY-01, LAW-FRAUD-01, LAW-LEDGER-01,
  LAW-PRIVACY-01, LAW-BOTUI-01, LAW-SOURCE-01, LAW-SYNC-01.

## LAW-FRAUD-01 — speed, amount and cost caps for all 4 group B bots

- Status: amendment approved 2026-12-31, court cycle 6 (C6-23 jury 22-2).
- Evidence: review 2 found caps in pieces: a fresh ai-credit account minting
  fresh daily quota, digital-shop with order-count caps but no daily amount,
  quote speed, order speed or repeat-recipient cap and no risk review,
  downloader rate limits in-memory per process with an unauthenticated global
  takedown, and music quota per-instance only so one user eats everyone's.
- Test: back-to-back quote, order and report past the cap are rejected; one
  music user cannot exhaust the instance quota; takedown without a platform
  actor is rejected and a new buyer of a high-fraud good goes to review.
- Related: LAW-ADS-01, LAW-PAY-01, LAW-TENANT-01, LAW-DAFTAR-01.

## LAW-OBS-01 — structured log, trace and RED metrics; benchmark; readiness, port, ordered shutdown

- Status: amendment approved 2026-12-31, court cycle 6 (C6-10 jury 22-2,
  C6-11 jury 22-2, C6-12 jury 23-1).
- Evidence: review 1 found slog only in digital-shop, trace id, metrics and
  health effectively zero across the group, no benchmark, fuzz or pprof in
  any of the 4 modules, the whole-ledger snapshot rewritten per change, no
  memory cap in any entry point, digital-shop and music-bot on a fixed
  127.0.0.1:8080 port, and ordered shutdown only half-present in downloader.
- Test: one test journey per bot is found from update to database row to NATS
  event by one trace id; a log scan shows no secret or full delivery code; no
  raw-path or user-id metric label exists; publish errors and queue depth
  have counters; the benchmark report per hot path is recorded with data and
  machine named; two test instances of each bot start together on separate
  ports; cutting each dependency keeps liveness green and readiness red or
  degraded and recovers alone; shutdown mid-update and mid-download leaves no
  half effect; a drilled restore per bot matches counts and sums.
- Related: LAW-DAFTAR-01, LAW-TENANT-01, LAW-PRIVACY-01, LAW-RUN-01,
  LAW-TEST-01, LAW-BACKUP-01, LAW-QUEUE-01.
