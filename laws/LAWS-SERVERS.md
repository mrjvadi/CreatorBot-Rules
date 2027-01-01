# Server laws (قوانین سرورها) — approved by court 2026-12-31

Source read whole: `platform-local-stack/src/agentmanager` (README,
DESIGN ADR-001, UPGRADE.md, cmd/agentd, internal/agent, auth, docker,
observe, scrub, native), `creator/internal/placement`, `fleet`,
`capacity`, `api` (servers), `agentclient`, `platform-contracts/agent/v1`,
`monitor` (README, SPEC), panel `Servers.tsx`, monitor pages.
Scope rule (LAW-NOSKIP-01): servers/placement/agentmanager are operator
infrastructure; management belongs to management web + backend together,
stated not-bound for customer bots. What a customer must see about their
own bot (status, expiry, egress change, restart result) is a platform
capability and belongs to web + Creator bot together. Backend-to-backend
(creator <-> agentd <-> monitor) obeys both sides' laws.

## LAW-SERVER-01 — Creator decides, agent executes; agent has no database
- Status: approved 2026-12-31. Scope: creator, agentmanager, monitor.
- Rule: agentd runs on every server and only brings product containers
  up, keeps them, reports, and deletes them exactly as creator asked; it
  never decides what should run (CB-03). It has no database; its memory
  is Docker itself plus the tombstone folder. Commands are request/reply
  per server: `svc.v1.agent.<SERVER_ID>.{provision,teardown,status,
  reconfigure,upgrade,job,observe,restart}`; a command for another server
  gets no responders here. Every command carries `caller` (HMAC) and an
  idempotency `key`; replies use the `errors/v1` envelope. Heartbeat on
  `evt.v1.agent.heartbeat` every `TICK_EVERY`: capacity, free RAM, images
  present, every instance's state.
- Source: agentmanager/README.md, DESIGN.md, platform-contracts/agent/v1.

## LAW-SERVER-02 — Placement is deterministic arithmetic, a proposal not a promise
- Status: approved 2026-12-31. Scope: creator placement, panel, packages.
- Rule: creator chooses where; agent does the work there. Placement is
  pure arithmetic over reported capacity (always slightly stale), so a
  chosen server may still fail to start and the caller must handle it.
  Eligibility: not draining, not placement-paused, heard from within the
  silence window, free capacity slot, enough free memory (floor check,
  never the ranking), holds the required image (agent never pulls),
  region match when pinned, and the tag rule (tagged plan needs a server
  sharing a tag; untagged plan needs a server accepting untagged plans).
  Ranking: dedicated free/paid role first, then most free slots, ties by
  server id — same inputs, same answer. Capacity is an operator policy
  number (override beats the agent's number), not a measurement.
  Utilisation excludes draining/silent servers. `ErrNoCapacity` reports
  how many servers were considered and why each was rejected.
- Source: creator/internal/placement/placement.go, creator/internal/api/
  capacity.go, packages.go.

## LAW-SERVER-03 — Heartbeat is the truth; two clocks; reconcile only ends lapsed
- Status: approved 2026-12-31. Scope: creator fleet, agentd, monitor.
- Rule: the heartbeat consumer stamps the server row with creator's clock
  (placement compares with creator's now) and each instance report with
  the agent's clock (store guard drops the older write), so two creatord
  replicas are safe. Upgrade status in the heartbeat is level, not edge,
  kept apart from observed state, and never rewrites the recorded
  release. The reconciler does one thing: a subscription past grace has
  its instance marked removed and torn down (teardown wins over an
  in-flight upgrade; one failure does not stop the rest, retried next
  pass). It never corrects release drift and never restarts/repairs
  mid-upgrade, so it cannot fight the rollout runner.
- Source: creator/internal/fleet/fleet.go.

## LAW-SERVER-04 — Fixed container template; nothing security-shaped from the request
- Status: approved 2026-12-31. Scope: agentmanager, products, creator.
- Rule: Docker is reached through the socket proxy (`CONTAINERS=1
  IMAGES=1 POST=1`; EXEC/BUILD/VOLUMES/NETWORKS/SYSTEM/SWARM/PLUGINS/
  AUTH/SECRETS off), and because the proxy cannot see the create body,
  HostConfig is built from a fixed template in code: Privileged false,
  CapDrop ALL, no-new-privileges, read-only rootfs (only `/data` and
  `/tmp` tmpfs 64m noexec/nosuid writable), nonroot user 65532:65532,
  Memory = MemorySwap (no swap) capped by `MAX_MEMORY_MB`, NanoCPUs,
  PidsLimit 256, restart on-failure max 5, json-file logs 10m x 3, only
  bind `<DATA_ROOT>/<instance>:/data`, product network, no published
  ports, stop timeout 20 s. `memory_mb` is the only number from creator
  and it is capped. Every destructive operation first checks the
  `platform.managed=true` label. Container env layers base.env ->
  product.env -> instance values; infrastructure secrets in base.env
  never travel on NATS.
- Source: agentmanager/DESIGN.md sections 2-4, internal/agent, scrub.

## LAW-SERVER-05 — Images are pinned by digest; agent never pulls
- Status: approved 2026-12-31. Scope: agentmanager, operator, rollout.
- Rule: the operator puts product images on the machine (`docker pull`/
  `load`); agentd never pulls and creates containers by local image id,
  so a missing image fails instead of fetching. Only digest-pinned
  `name@sha256:...` references in `ALLOWED_IMAGES` plus
  `ALLOWED_IMAGES_FILE` may run; the file is reloaded on SIGHUP to the
  agentd pid (not `docker kill -s HUP`), and a malformed file is refused
  with the previous list kept. A server without the image is ineligible
  in placement (LAW-SERVER-02).
- Source: agentmanager/README.md, DESIGN.md section 1.

## LAW-SERVER-06 — Upgrade is stop-first with health gate, rollback, and journal
- Status: approved 2026-12-31. Scope: agentmanager, creator rollout, web.
- Rule: one bot token is never polled by two processes: old container
  stops and is renamed `inst-<h>-prev`, new container takes the same
  local name, data, and labels with the new image (admin_url unchanged).
  Health gate: `/healthz` 200 continuously for `UPGRADE_STABLE` (15 s)
  inside `UPGRADE_MONITOR` (120 s), no exit/restart/OOM; exit 78/69
  refuses at once. Success deletes `-prev`; failure keeps the new one as
  `-failed` for logs and restores the old (`rolled_back` with reason, or
  `failed`). The command reply is only `phase=stopping`; the result
  arrives in the heartbeat and stays until the next upgrade/teardown.
  Idempotent per (instance, key) and (instance, target image):
  `duplicate`, `already_current` without restart, `upgrade_in_progress`.
  After any crash the journal (`DATA_ROOT/.upgrade/<name>.json`, 0600,
  contains env, never logged) plus the real container state decide what
  continues: never two containers, never zero (except explicit `failed`);
  Tick does not restart an instance with an open journal. `job` (only
  `migrate`) runs the product image with no data and no capacity,
  `restart=no`, and `PRODUCT_MIGRATE_DSN` only from
  `<product>.migrate.env`, which no instance ever sees.
- Source: agentmanager/README.md, UPGRADE.md.

## LAW-SERVER-07 — Server management is operator web; customer sees own bot truth
- Status: approved 2026-12-31. Scope: panel management, creator, Creator
  bot, customer web.
- Rule: «سرورها» page (operator only, stated not-bound for customers)
  shows each server's role (general/backup selectable; legacy free/paid
  still displayed), tags, capacity/used, draining, placement-paused,
  capacity override, region, host facts, last seen (stale after 2 min =
  offline), and free slots by tag; placement settings are set only via
  `SubjAdminServerPlacement` by the panel role (LAW-NATS-03). The
  customer-facing side of the same truth — own bot status, expiry,
  unhealthy/stopped attention, egress address change — exists in BOTH
  the web and the Creator bot with the same states (LAW-SYNC-01); a
  difference is corrected on the spot, never registered as a gap.
- Source: panel/web/src/pages/admin/Servers.tsx, creator/internal/api/
  api.go + users.go, platform-contracts/creator/v1 (Server, ServerList).

## LAW-SERVER-08 — Monitor observes and alerts; it changes nothing by itself
- Status: approved 2026-12-31. Scope: monitor, agentd, panel, operator bot.
- Rule: monitord takes container state and scrubbed error lines from
  agentd `observe`, probes central services' health, keeps history in
  its own database, sends one Telegram alert per problem and edits that
  same message, and answers the operator panel on `svc.v1.monitor.*`.
  Its NATS role holds no wallet subject and can change nothing on any
  server; the one action, restart, goes through creator
  (`SubjInstanceRestart`), needs confirmation in the group bot, is rate
  limited to once a minute per bot, and every command/button is recorded
  with the actor's name. Group bot answers only allowed people in
  registered chats (owner also in private); everyone else gets silence.
  Switches (monitoring/logs/digest/bot/check/test/restart/alert kinds)
  live in its database and change via `svc.v1.monitor.settings.set`;
  history recording and error scrubbing have no switch. Unknown user
  counts are shown as unknown, never invented.
- Source: monitor/README.md, SPEC.md, platform-nats/roles.go `monitor()`.
- Evidence 2026-12-31: `go test` ok for creator placement, agentmanager
  internal/agent + internal/auth. Mistake to correct: monitor user count
  is unknown for member/ads bots (healthz has none) — shown honestly,
  needs a count source, not a gap.

## LAW-MONITOR-01 — One monitoring truth: monitord; log-collector is a legacy feeder only
- Status: approved 2026-12-31 (monitoring court: 24 jurors, 3 judges; reports
  `monitoring-court/specialist-*.md`, verdict `court-apply-fa.md`).
- Scope: backend, panel, nats, agent, edge, operator bot. Customer bots are
  not bound as a surface (operator/backend only, LAW-NOSKIP-01 recorded
  decision); a customer sees only own-bot status in web and Creator
  (LAW-SERVER-07). Why not bound: monitoring records, recipients and switches
  are operator control-plane data; exposing them to a customer bot would leak
  other tenants' state.
- Rule (one truth, LAW-SYNC-01): monitord (`svc.v1.monitor.*`, panel
  `/api/admin/monitor/*`, LAW-SERVER-08) is the single source of truth for
  component state, error groups, alerts, ack/mute/resolve, switches,
  recipients and action history. `log-collector` is not a second truth: it is
  a legacy feeder (warn+ log capture, per-service Telegram topic, heartbeat
  dashboard, `GET /logs`) under the same switches/recipients in the target
  state, retired or merged into monitord under LAW-LEGACY-01 with a removal
  date and usage counter set by the owner. Until then, where the two disagree
  monitord wins, and no new monitoring capability is added to log-collector
  alone.
- Safety floor for every monitoring path, old and new, no switch can turn
  these off: (1) scrub secrets/PII before storage and before Telegram
  (LAW-OBS-01, LAW-SERVER-08 scrubbed lines); bot tokens never appear in
  errors or logs; (2) a monitoring consumer never publishes its own logs to
  the subject it consumes (no self-log loop); (3) level/service/instance and
  every operator input are validated and HTML-escaped at the boundary,
  unknown level is dropped, never promoted to warn; (4) bounded everything:
  message/field size, topic/service/instance counts, page size
  (monitor `MaxPage=100`), skip, queue/workers with backpressure and drop
  counters; (5) identity from credential, never payload: per-service NKey +
  ACL allowlist and TLS off loopback (LAW-NATS-01/02/08/09), signed envelope
  for admin subjects, no static bearer; boot fails closed without them;
  (6) delivery class is explicit per subject (LAW-QUEUE-01): must-not-lose
  logs on JetStream with ack/redelivery cap, or recorded at-most-once with
  drop counting; panel mutations carry idempotency keys, retry only on
  NoResponders for reads; restart/check have explicit timeouts above
  creator's worst case and restart keeps confirmation + 1/minute cap
  (LAW-SERVER-08) on every surface including the panel;
  (7) honest state: last-seen from receive time, stale instances evicted,
  unknown shown as unknown, transition alerts (up→down, down→up) not only a
  silently edited dashboard, dashboard service list from the platform
  registry, never hardcoded; (8) real readiness (`/health` checks its
  dependencies), HTTP timeouts, constant-time key compare, no internal error
  text to callers, invalid parameters are 400, never silently ignored;
  (9) retention/TTL and old-log scrub/delete are owner decisions recorded
  here before enforcement; trace id + instance_id on every stored log
  (LAW-OBS-01); direct Bot API only through kit, with 429/`retry_after`
  honoured and text capped under the Telegram limit.
- Where it lives: `panel/internal/hub/monitor*.go`,
  `panel/internal/console/monitor.go`, monitord + `monitor/v1` contract,
  `log-collector/`, `shared/pkg/logger`. Evidence and the applied/deferred
  split per finding: monitoring-court verdict and inspector reports
  2026-12-31. Mistakes to correct (never gaps): signed envelope + ACL/TLS
  wiring, JetStream/idempotency contract change, registry-fed dashboard,
  retention decision, kit migration of the Telegram client, audit-copy
  buildability (contracts/SDK present so panel tests run from the copy).
- Related: LAW-SERVER-08, LAW-SERVER-07, LAW-OBS-01, LAW-SYNC-01,
  LAW-NOSKIP-01, LAW-NATS-01, LAW-NATS-02, LAW-NATS-08, LAW-NATS-09,
  LAW-QUEUE-01, LAW-LEGACY-01, LAW-TEST-01, LAW-API-01, LAW-PRIVACY-01.

## LAW-MONITOR-02 — پیام خوانا و گزارش ورود — Readable monitoring messages, and every panel login reported
- Keywords: پیام خوانای مانیتورینگ، خطا چیست، چه باید کرد، خطای لاگین، ورود موفق، ورود به سیستم، رویداد امنیتی ورود، متن خام خطا | readable monitoring message, what the error is, what to do, login error, successful login, sign-in event, raw error text
- Scope: monitord and its group bot (`monitor/`), the `monitor/v1` contract, the operator panel login paths (`panel/internal/hub`, `panel/internal/auth`, `panel/internal/console`), `platform-nats` roles for the login subject, and every future monitoring surface. log-collector stays a legacy feeder (LAW-MONITOR-01): no readable-message or login capability is added there alone.
- Rule (EN): Every monitoring message the owner receives says in plain Persian (and the same in English) what happened, where (the service or bot by its Persian name, the bot also by @username and owner when known), since when and how many times when that is known, and what to do next. The raw error text is never the message: it may appear only as a short technical detail, scrubbed of secrets (bot tokens, bearer values, secret-looking key=value pairs, card-like digit runs) and truncated, after the plain explanation. An error whose cause is not recognised says so plainly instead of dressing the raw text up as an explanation. Numbers are English digits (LAW-DIGITS-01).
- Rule (EN, login): Every panel sign-in outcome is reported to monitord as a readable security event: a successful entry always, and every failed login (Telegram widget refused, one-time link invalid/expired/used, creator login link refused, wrong password, bot entry link refused, password enrolment outcome). The event says who (numeric Telegram id, and name/@username when verified), when, by which method, and on failure why, from a fixed reason list — never free text from the request. No token, password, code, hash, cookie or link value ever enters the event, the stored alert or the message. An identity that was not verified is never attributed: a refused widget login names nobody, and a password attempt names only the claimed account id, marked as claimed. Reporting never blocks or breaks the login itself: the panel reports with a short timeout off the response path and logs a reporting failure; the event subject is `svc.v1.monitor.login`, published by the panel role alone and answered by monitord alone (negative ACL test), with the caller identity verified the same way as every monitor operation. No switch, mute or recipient setting turns login reporting off; repeated failures of the same method, reason and account inside 5 minutes collapse into one message with a count, so an attack cannot flood the chat, while every successful entry is its own message.
- Explanation: The owner directed (2027-01-01) that monitoring errors must be readable and say what each error is, and that even a login error or someone entering the system must always be reported. Before this law the error alert's main text was the raw English log line with an English source slug and no next step, and panel logins reached no monitoring at all (one internal log line for a refused widget login, silence otherwise).
- Exception: None. Court 2027-01-01: monitoring specialist, owner/customer, tester, defensive hacker and programmer heard; approved with the guards written in the rule (unverified identity never attributed, failure collapse against flooding, reporting off the login response path, no off switch).
- Test: Render tests show the Persian error, login-failure and successful-entry messages with what/where/count/what-to-do and the raw text only as scrubbed technical detail; a negative test plants a bot token, bearer value and password pair in the raw text and proves none reaches the message; panel tests prove a successful and a failed login each report one event carrying no secret; contract validation refuses unknown method/reason/outcome and oversized names; the NATS role test proves only the panel publishes the login subject and only monitord answers it.
- Related: LAW-MONITOR-01, LAW-DIGITS-01, LAW-OBS-01, LAW-PRIVACY-01, LAW-NATS-01, LAW-NATS-02, LAW-TEST-01.
