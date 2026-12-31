> Superseded on identity: `SERVICE_HMAC_SECRET` is removed; per-service/per-instance Ed25519 identity applies (LAW-SECCLOSE-01 in laws/LAWS-SECURITY-CLOSE.md). Mentions below are historical.

# Court cycle 1 detail — backend, bot, money and platform laws

Detail for `LAWS-COURT-CYCLE1.md`: court provenance, the evidence as found on 2026-12-31 (a dated snapshot, not current state), the proving test, rollback and related laws for each backend, bot, NATS, money and platform law. The rule itself lives in the main file; open this file when implementing or testing one of these laws.

**LAW-API-01 — One shared HTTP contract: timeouts, body caps, error shape, pagination**

- Status: approved 2026-12-31, court cycle 1 (proposal P-02, jury 23-1).

- Evidence: apimanager, log-collector, webhook-gateway and baseprog-admin
  built servers with only Addr and Handler; only paneld set
  ReadHeaderTimeout 5s; shared metrics used ListenAndServe with no timeout.

- Test: slow-header client is closed at the cap; large test upload and a
  healthy webhook still pass; code scan finds no http.Server or
  ListenAndServe outside the shared constructor.

- Rollback: per service, back to its previous constructor settings.

- Related: LAW-OBS-01, LAW-TENANT-01, LAW-NOSKIP-01, LAW-QUEUE-01.

**LAW-QUEUE-01 — Delivery class per subject: core for losable, JetStream plus outbox for must-not-lose**

- Status: approved 2026-12-31, court cycle 1 (proposals P-03 and P-08, jury 24-0 and 23-1).

- Evidence: shared NATS adapter published to JetStream without dedupe id,
  core subscribe had no ack, DLQ went over core, EnsureStream had only
  24h MaxAge; outbox existed only in member bot, 0 references in creator,
  baseprog and groups A and B.

- Test: kill consumer mid-processing and restart; redelivery happens, the
  effect happens once. Poison message lands in the DLQ after MaxDeliver
  and replays. Duplicate publish with the same Nats-Msg-Id is stored once.
  Kill between commit and publish and after publish before marking sent;
  exactly one effect in all 3 cases. Oldest unpublished outbox age is a
  metric with an alert (LAW-OBS-01).

- Rollback: one low-risk subject first, old contract kept during migration.

- Related: LAW-NATS-01, LAW-NATS-02, LAW-NATS-06, LAW-IDEMP-01,
  LAW-LEDGER-01, LAW-SIGN-01, LAW-PAY-01, LAW-DAFTAR-01.

**LAW-TEST-01 — Two-tenant integration test on real Postgres, NATS and cache, per bot**

- Status: approved 2026-12-31, court cycle 1 (proposal P42-1, jury 23-1).

- Evidence: uploader BYPASSRLS and guardian fail-open defects were only
  proven against a real database; group B had no retry_after handling.

- Test: the standard test itself, run per bot; law-to-test matrix report
  shows which law has no proving test (LAW-NOSKIP-01).

- Related: LAW-TENANT-01, LAW-PAY-01, LAW-SIGN-01, LAW-CACHE-01,
  LAW-IDEMP-01, LAW-CI-01.

**LAW-CI-01 — CI gates: race, govulncheck, static analysis, frontend checks, one Go version**

- Status: approved 2026-12-31, court cycle 1 (proposal P44-1, jury 22-2).

- Evidence: CI had only gofmt, vet and go test; modules mixed go 1.24 and
  1.25 while CI ran 1.25.x; no race, govulncheck, staticcheck or frontend
  test in CI.

- Test: local run of the same CI commands with time and findings reported
  before any gate blocks.

- Related: LAW-RUN-01, LAW-LEGACY-01, LAW-DIGITS-01, LAW-SOURCE-01,
  LAW-TEST-01.

**LAW-EDGE-09 — One safe-fetcher for user URLs: SSRF, traversal and egress**

- Status: approved 2026-12-31, court cycle 1 (review-2 proposal 5, jury 23-1).

- Evidence: SSRF guard existed only in netguard/safehttp/downloader, 0 in
  group A; path cleaning was near-absent; baseprog had open CDN traversal
  and SSRF findings.

- Test: negative tests for domains resolving to loopback, metadata and
  private IPv6, DNS rebinding between two resolutions, redirect to a
  private target, and traversal outside the root; all refused.

- Related: LAW-EDGE-01, LAW-EDGE-05, LAW-EDGE-08, LAW-SERVER-04,
  LAW-CACHE-01, LAW-TENANT-01.

**LAW-MIGRATE-01 — One migration engine, expand-contract, lock timeouts, concurrent index**

- Status: approved 2026-12-31, court cycle 1 (proposal P-06, jury 23-1);
  draft admitted.

- Evidence: kit engine was strong but creator had separate engines and no
  CREATE INDEX CONCURRENTLY existed anywhere in the SQL.

- Test: migration on a filled test database under concurrent read/write
  with lock time measured; re-run, concurrent runners and a tampered file
  are refused or no-ops.

- Related: LAW-RUN-01, LAW-BACKUP-01, LAW-TENANT-01.

**LAW-OBS-01 — Secret-free structured logs, RED metrics, trace id, real readiness**

- Status: approved 2026-12-31, court cycle 1 (proposals P-11 and P48-2,
  jury 23-1 and 22-2); draft admitted.

- Evidence: raw path label made unbounded cardinality, RevenueTotal summed
  money in float, health always returned ok, readiness was 0 in creator
  and baseprog, slog counts ranged from 549 to 0 across trees.

- Test: one test journey from request to NATS event to database row found
  by one trace id; log scan shows no secret or token; no raw path label in
  metrics; dependency cut in test makes readiness red while liveness stays
  green, and recovery is automatic.

- Related: LAW-DAFTAR-01, LAW-TENANT-01, LAW-CREATE-01, LAW-RUN-01,
  LAW-BACKUP-01, LAW-API-01.

**LAW-LEDGER-01 — Double-entry integer ledger is the only money truth; unknown state stays pending**

- Status: approved 2026-12-31, court cycle 1 (proposals P-04 and review-2
  proposal 9, jury 24-0 and 24-0); draft admitted.

- Evidence: float Balance, Price, Amount and AmountTON in legacy models;
  58 float-near-money hits in the main tree; card-to-card spread outside
  botpay (104 hits in existing tree).

- Test: duplicate payment with the same key settles once; two concurrent
  purchases never make balance negative; every document sums to zero;
  timeout then provider success is counted once; reconciliation finds a
  planted difference; two-tenant ledger sums stay separate.

- Related: LAW-PAY-01, LAW-MONEY-01, LAW-NATS-05, LAW-DAFTAR-01,
  LAW-IDEMP-01, LAW-SUBSCRIPTION-01.

**LAW-IDEMP-01 — Idempotent money and build effects, one key, same result on repeat**

- Status: approved 2026-12-31, court cycle 1 (proposals P-03, P-08 and
  review-2 proposal 9); draft admitted.

- Test: repeat with the same key, concurrent repeats, and redelivery after
  crash each produce exactly one effect.

- Related: LAW-LEDGER-01, LAW-QUEUE-01, LAW-PAY-01, LAW-SIGN-01.

**LAW-SIGN-01 — Signed commands and money events with per-instance keys; no shared secret**

- Status: approved 2026-12-31, court cycle 1 (review-2 proposals 1, 3 and
  11, jury 24-0, 23-1, 22-2); draft admitted.

- Evidence: SERVICE_HMAC_SECRET in 27 files of the main tree, 8 of
  products, 4 of group B; pay pattern in 101 and 93 files; escrow/refund
  counts 594, 538 and 271 across product trees needing classification.

- Test: negative tests on local real NATS: second instance cannot sign for
  the first, subject outside allow-list refused, publish on legacy pay
  refused for every role, forged callback and replay refused and recorded
  in the registry, source scan for the shared secret returns 0.

- Related: LAW-NATS-01, LAW-NATS-02, LAW-NATS-03, LAW-NATS-04,
  LAW-NATS-05, LAW-NATS-06, LAW-TENANT-01, LAW-AGENT-REG-01,
  LAW-DAFTAR-01, LAW-PAY-01, LAW-MONEY-01.

**LAW-WEBHOOK-01 — Authenticated Telegram ingress: secret_token, explicit allowed_updates, update dedupe**

- Status: approved 2026-12-31, court cycle 1 (proposal P37-2, jury 24-0);
  draft admitted.

- Evidence: secret_token count was 0 in all 4 bot trees; allowed_updates
  was 0 in group B and CreatorBot.

- Test: request without secret and with wrong secret refused; duplicate
  update deduped; each bot receives the updates its own laws require.

- Related: LAW-TENANT-01, LAW-BOTUI-01, LAW-EDGE-09.

**LAW-TOKEN-01 — Sealed secrets with envelope encryption, key_version and rotation; never logged, never plain**

- Status: approved 2026-12-31, court cycle 1 (review-2 proposal 4, jury
  23-1); draft admitted and extended.

- Evidence: guardian key stored plain in uploader store was a confirmed
  defect; log-next-to-token/secret/password counts needed manual review.

- Test: plain write refused, tampered ciphertext refused, KEK rotation on
  test data keeps every record readable, test log scan shows no secret
  value.

- Related: LAW-TENANT-01, LAW-BACKUP-01, LAW-DAFTAR-01, LAW-PRIVACY-01.

**LAW-LEGACY-01 — Legacy removal has a date, a counter and a removal proof**

- Status: approved 2026-12-31, court cycle 1 (proposals P-01, P44-1,
  P47-1); draft admitted.

- Evidence: 309 identical Go file groups (618 files) across creator,
  panel-integration and existing trees; two divergent panel trees with 38
  differing files.

- Test: identical-group count before and after; build and test of the
  reference tree; running binary proven to come from that tree.

- Related: LAW-RUN-01, LAW-SYNC-01, LAW-NOSKIP-01, LAW-CI-01.

**LAW-TENANT-01 — Instance isolation with database role guard and RLS matrix (amendment)**

- Status: amendment approved 2026-12-31, court cycle 1 (proposals P-04,
  P-05, review-2 proposal 2, jury 24-0, 22-2, 24-0).

- Evidence: FORCE RLS count 0 in main, panel and baseprog trees; BYPASSRLS
  checks missing; instance_id count 0 in baseprog; OFFSET 157 and 268
  hits in two trees; pool caps scattered 3, 4 and 6 with some pools
  uncapped.

- Test: two tenants on real Postgres, cross read/write/update/delete
  returns 0 rows or a policy error; BYPASSRLS DSN refused at startup;
  query without tenant context returns 0 rows; deep-page EXPLAIN ANALYZE
  before and after keyset on 1 million test rows.

- Related: LAW-TEST-01, LAW-MIGRATE-01, LAW-LEDGER-01, LAW-API-01,
  LAW-NOSKIP-01, LAW-SYNC-01, LAW-BACKUP-01.

**LAW-DAFTAR-01 — Append-only registry with Head anchor, read identically by panel and Creator (amendment)**

- Status: amendment approved 2026-12-31, court cycle 1 (review-2 proposal
  8, jury 23-1).

- Evidence: daftar/hash-chain existed only in the existing tree and botpay,
  0 in groups A and B; Head anchor and read surface were the recorded
  remainder.

- Test: deleting or editing a middle or tail record is detected; a secret
  in a record is refused; panel and Creator reads of one action agree.

- Related: LAW-SYNC-01, LAW-NOSKIP-01, LAW-OBS-01, LAW-PRIVACY-01.

**LAW-BOTUI-01 — Telegram text and buttons on Bot API 10.5, one truth web and Creator (amendment)**

- Status: amendment approved 2026-12-31, court cycle 1 (proposals P-36,
  P37-1, P38-1, jury 23-1, 22-2, 24-0).

- Evidence: hand-written client with no library; setMySettings,
  getManagedBotToken and DisabledButton count 0 everywhere; group B had
  retry_after 0, editMessage 0, deleteMessage 0; web had search, support,
  wallet history and en that Creator lacked.

- Test: contract tests against a fake httptest server for BotFullInfo
  getMe and 429 retry_after; scan forbids direct calls; managed-bot
  creation journey with fake data; forged callback with tampered price
  refused; stale button after state change has no effect.

- Related: LAW-CREATE-01, LAW-TOKEN-01, LAW-SYNC-01, LAW-NOSKIP-01,
  LAW-DIGITS-01, LAW-MONEY-01, LAW-WEBHOOK-01, LAW-FE-I18N-01.

**LAW-CACHE-01 — Dragonfly behind cache gateway with eviction classes (amendment)**

- Status: amendment approved 2026-12-31, court cycle 1 (proposal P-07,
  jury 22-2).

- Evidence: cache gateway references 0 in every tree while direct redis
  connections existed in shared adapters, platform-sdk-go and baseprog
  (26 hits in 23 files).

- Test: a bot cannot reach Dragonfly without the gateway; another tenant
  key is unreadable; filling cache-class memory evicts only cache while
  locks and quota survive; incompatible command refused by code scan.

- Related: LAW-TENANT-01, LAW-MONEY-01, LAW-EDGE-09.

**LAW-RUN-01 — One reference tree and one Go version per section (amendment)**

- Status: amendment approved 2026-12-31, court cycle 1 (proposals P-01,
  P-29, P47-1, jury 22-2, 23-1, 23-1).

- Evidence: Go versions mixed 1.24.0, 1.25.0 and 1.25.7 across modules;
  two divergent panel trees, 38 differing files, radix-ui/sonner/recharts
  only in one; 309 identical Go file groups across trees.

- Test: build, vet and test of all 36 modules on the one version; running
  binary proven to come from the reference tree; identical-group count
  before and after.

- Related: LAW-SYNC-01, LAW-NOSKIP-01, LAW-LEGACY-01, LAW-CI-01,
  LAW-WEBPROJ-01, LAW-WEBPROJ-08.
