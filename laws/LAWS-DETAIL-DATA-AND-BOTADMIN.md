# Detail: two-Postgres data domains and the standard bot admin panel

Detail for `LAWS.md`. Open before provisioning, deployment,
backup/restore, region, cache, admin-panel, plan-type or entitlement
work. The standing rules are LAW-TENANT-02 and LAW-BOTADMIN-01 in
`LAWS.md`; this file holds their full mechanics.

## LAW-TENANT-02 — mechanics (owner, 2026-12-31)

Scope: backend, every created bot instance, panel, backup/restore,
provisioning, deployment. Court: full court, 24 jury and 3 judges,
reviewed the whole design on the owner's order 2026-12-31; verdict in
the report two-postgres-platform-bots-fa.md.

Provisioning:

- Creating a bot creates its database/role only in the bots Postgres,
  through the one shared provisioning file `kit/botdb`, with a
  per-instance login role (never superuser, never BYPASSRLS, never
  CREATEDB/CREATEROLE), forced RLS keyed on `instance_id` from the
  credential, and additive migrations run against the bots endpoint
  only. Platform migrations run against the platform endpoint only; a
  migration or DSN naming the wrong domain is refused before it runs.

Bots Postgres cluster (cluster-ready applies to this domain only):

- No bot code, DSN, compose or runbook may assume a single bots node.
  Bot clients connect only through one pooler/endpoint per region
  (`BOTS_PG_ENDPOINT`, PgBouncer/HAProxy-style virtual endpoint),
  never to a node hostname/IP directly.
- Replication and failover are part of the design: primary +
  replicas, automatic failover behind the same endpoint, writes to
  the primary only, read replicas only where stale reads are
  explicitly safe, fail-closed on money/quota/entitlement when no
  primary is reachable.
- Session state must survive pooling: tenant identity is set
  transaction-locally (`SET LOCAL`) or the pooler runs in session
  mode, never a session GUC under transaction pooling.
- The platform Postgres takes none of this machinery (LAW-TENANT-02
  in `LAWS.md`): direct endpoint, regular backup.

Dragonfly cluster: behind the cache gateway only, keys hash-tagged
by instance, gateway failure fail-closed for
money/quota/entitlement (LAW-CACHE-01, LAW-TENANT-02).

Docker:

- Postgres, pooler and Dragonfly all run inside Docker with
  allowlisted digest-pinned images under LAW-AGENT-REG-01
  (distroless/nonroot where the image allows it, no shell/exec
  surface, no published ports in production, separate internal
  networks per domain so a bot container cannot even route to the
  platform Postgres network).

Region pinning (owner, 2026-12-31):

- Data is regional and local. A bot instance is pinned to one region
  (a bot on the England server keeps its data in England; a bot in
  Sweden keeps its data in Sweden). Its bots-Postgres database/role,
  its Dragonfly cluster keys and its backup files live only in that
  region's bots-Postgres cluster and that region's Dragonfly cluster,
  each reachable only from that region's services: platform cluster
  to platform services, bots cluster to that region's bot instances,
  Dragonfly cluster to that region's cache gateway.
- Cross-region database, cache or backup access is refused by
  network, credential and code (region in the credential, checked
  before any query); no silent cross-region replication of customer
  data. Moving an instance to another region is only by explicit
  migration with a verified, hash-checked backup restored in the
  target region, then the source copy deleted after verification.
- Backup/restore scopes stay separate (LAW-BACKUP-01/02): platform
  backup restores only into the platform Postgres, a bot instance
  backup only into the bots Postgres under its own instance role;
  the Telegram backup file + hash carries its scope and a restore
  into the wrong domain is refused.

Shard registry and capacity (owner, 2026-12-31):

- One registry records every bots-Postgres shard/cluster and
  Dragonfly cluster per region with capacity (instances, connections,
  disk, memory), current load, health and state (accepting, full,
  draining, failed). Provisioning picks a shard in the instance's
  region with free capacity from the registry only; a full or
  draining shard refuses new instances, never silently overfills; a
  new shard in the same region is added when capacity runs low.

Failover inside the region (owner, 2026-12-31):

- Each bots shard has a replica in the same region; on primary
  failure the replica in the same region is promoted behind the same
  endpoint (fencing the old primary), and the bot instance restarts
  on another server in the same region with the same instance_id,
  role and data. Failover never moves data to another region. If the
  whole region is lost, restore is from the Telegram backup file with
  its hash verified (LAW-BACKUP-02), into the same region when it
  returns, or by explicit verified migration.

## LAW-BOTADMIN-01 — full checklist and entitlement mechanics

Owner instruction 2026-12-31; court application to every bot in
cycle 8 rework, inspector gate after each part. Skill:
`telegram_bot_admin_panel`
(`~/workspace/custom-skills/telegram_bot_admin_panel/SKILL.md`).
First full instance: LAW-BOT-PVME-04 in
`LAWS-DETAIL-PERBOT-REGISTRY.md`; every other bot's own law section
records its admin-panel slice and per-bot differences. Why, owner
2026-12-31: one structure for all bots so no bot panel is missing
stats, broadcast or controls another bot has. Bots whose admin panel
lacks any always-item are
corrected bot by bot, not registered as a gap (LAW-NOSKIP-01); cycle
amendments may record parts already applied.

Always present:

- Dashboard stats: user, message and request counts; last error with
  what/when/count; last 7 days new users and messages received/sent;
  per-bot extra stats only where needed.
- Broadcast tools: broadcast message, broadcast forward, broadcast
  pin/unpin, broadcast delete everywhere it can be deleted,
  segment/filter recipients where segments exist, flood-limit-safe
  queued sending with progress, cancel and delivery/failure report,
  scheduled broadcast.
- Admin controls: block/unblock user, reports view, forward
  anything, edit texts, add/edit buttons, mandatory channel join
  settings with membership check button and resume of the pending
  action after join, user list/search/detail with
  name/username/language/status/last activity and
  notes/labels/tags where relevant, settings with sensible defaults
  and preview before save.
- Researched patterns (inspiration only, LAW-SOURCE-01): role-based
  Admin/Super Admin with scoped permissions;
  growth/retention/broadcast-delivery/channel-membership statistics;
  text management for welcome/rules/help/support/mandatory-join in
  fa/en; bot enable/disable; purchase/payment/support sections
  through the shared platform payment files only (LAW-PAY-01,
  LAW-MONEY-01), including NFT commission and monthly maintenance
  (LAW-NFT-02/03 in `LAWS-NFT.md`).
- Password-protected scheduled backup/restore of bot data
  (LAW-BACKUP-01), direct message to a single user, warn system,
  audit log of every admin action (LAW-DAFTAR-01), Mini App console
  for the same panel where useful with server-validated initData.

Counters, broadcast queueing, confirmations and panel pages follow
LAW-BOTADMIN-01 in `LAWS.md` with LAW-TENANT-01, LAW-QUEUE-01,
LAW-BOTUI-01 and LAW-PANEL-01.

Test/evidence per bot:

- Dashboard counts match store; broadcast to a test segment shows
  count confirmation, progress, cancel and delivery report;
  pin/unpin/delete broadcast verified; block/unblock and
  mandatory-join resume verified; forged admin callback rejected;
  audit row written for each admin action. Inspector with 10-15
  programmer/penetration/security specialists approves each applied
  part before the next (inspector law, 2026-12-31).

Dynamic entitlement mechanics (owner law, 2026-12-31):

- Env carries only bootstrap identity: instance_id and the
  entitlement issuer public key. The live plan comes from a signed
  entitlement claim (instance_id, plan_type, issued_at, expires_at,
  monotonic version, nonce; Ed25519 issuer signature) from
  Creator/entitlement issuer over NATS: query
  svc.v1.creator.entitlement.get and change event
  evt.v1.creator.entitlement.changed.<instance_id>, per-instance
  identity/ACL.
- Short proof TTL cache (5 minutes): no fresh proof, forged,
  stale-version, replayed or foreign-instance claim fails closed to
  free. One shared file `kit/plantype` (Resolver) for all bots; no
  per-bot entitlement code.
- Issuer service (owner order, 2026-12-31): Creator issuer
  `kit/entitlementissuer` owns plan truth, answers the signed
  per-instance query (instance Ed25519 key registered at
  provisioning; payload instance_id alone is never trusted) and
  publishes the changed event on purchase/renewal/expiry sweep.
- Exact per-instance ACL: publish only
  svc.v1.creator.entitlement.get, subscribe only
  evt.v1.creator.entitlement.changed.<own instance_id> (plus inbox).
  Provisioning returns bootstrap env identity only and that ACL;
  re-provisioning with another key is refused. Purchase is idempotent
  and refused while PriceSet=false outside explicit local fake mode.
- NATS adapter is `kit/plantype` NATSClient/ConnectNATS with
  per-instance NKey; runtime wiring starts the watch for guardian,
  vpn, uploader and every Runtime bot.

## Related files

- `LAWS.md` — LAW-TENANT-02 and LAW-BOTADMIN-01 standing rules.
- `LAWS-DETAIL-PERBOT-REGISTRY.md` — each bot's own laws and admin-panel slice.
- `LAWS-NFT.md` — NFT commission and maintenance through shared payments.

