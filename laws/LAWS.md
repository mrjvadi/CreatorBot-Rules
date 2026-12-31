> Superseded on identity: `SERVICE_HMAC_SECRET` is removed; per-service/per-instance Ed25519 identity applies (LAW-SECCLOSE-01 in laws/LAWS-SECURITY-CLOSE.md). Mentions below are historical.

# Laws registry (لیست قوانین)

Read with `SKILL.md` before starting any work: central graph first
(LAW-GRAPH-01), then this registry, then the detail and section
files the work touches. One law, all sections it names. New laws
and changes enter only through the court in `SKILL.md`. Reports to
the owner are Persian with English digits.

This file holds the standing platform laws, where each capability
belongs, the per-bot registry summary, and what is still open.
Mechanics, court records, audits and per-bot law lines live in the
detail files at the end; a fact is written in one place only.
Amendments in `LAWS-COURT-CYCLE*.md` and the section files may
supersede a correction order recorded here: check them before
treating an order as still open. Green local tests on fake/sample
data never mean ready to sell.

## Money

## LAW-MONEY-01 — Subscription only, no intermediary

Approved, standing owner rule (2026-12-30). Scope: backend,
frontend, every bot, panel. Sell subscriptions only. The owner
never holds others' money: no escrow, deposit, commission, or
refund-through-owner models. An idea needing an intermediary names
the conflict and needs the owner's explicit exception. Two
exceptions exist, both owner, 2026-12-31, and neither widens the
rule anywhere else:

- Our own advertising: the ads bot belongs to the platform, and
  being the intermediary there is fine and necessary. Ads budget
  escrow, fee, and publisher payout are allowed there only.
- Limited-edition NFT bots (LAW-NFT-01 to 07 in `LAWS-NFT.md`):
  owners trade editions and the platform takes the panel-set
  commission through kit/payments and botpay only.

## LAW-PAY-01 — One shared payment path

Approved, standing owner rule (2026-12-30). Scope: backend,
frontend, every bot. All payments through shared `kit/payments` and
`botpay`/wallet on TON; card-to-card only inside `botpay` (an
Iranian customer buys TON there); no per-bot or per-market payment
fork. A purchase debit sends a message with amount, reason, and
balance after. Open conflict: card-to-card also exists inside
kit/payments for customer bots' own sales (uploader, vpn); referred
to chief judge/owner for an explicit customer-sales exception or
removal of card from kit. No new card path until decided.

## LAW-DIGITS-01 — English digits

Approved, standing owner rule, owner final decision 2026-12-30.
Scope: every section, chat, panels, reports, bot texts. Numbers
always in English digits (123), never Persian digits.

## Data and tenancy

## LAW-CACHE-01 — Dragonfly cache from the beginning

Approved, standing owner rule (2026-12-30). Scope: backend, every
bot, panel. Cache exists from the start in all bots/platform;
production is Dragonfly only, behind the cache gateway; bots never
connect directly; identity and `instance_id` come from the
credential; no cross-user sharing by default; money/quota/
entitlement fail closed.

## LAW-TENANT-01 — Instance isolation

Approved, standing rule (backend court verdict and owner rules,
2026-12-30). Scope: backend, frontend, every bot. `instance_id`
comes from the credential, never a submitted field; per-instance
identity/keys; tenant data isolated (forced RLS); no direct
cross-service database access, NATS contracts only.

## LAW-TENANT-02 — Two Postgres domains: platform single-node, bots cluster per region

Approved, standing owner rule 2026-12-31. Scope: backend, every
created bot instance, panel, backup/restore, provisioning,
deployment. Full mechanics: `LAWS-DETAIL-DATA-AND-BOTADMIN.md`.

Exactly two Postgres domains. One Postgres for the main platform
only (Creator, Wallet/botpay, Ads, panel, platform services): it
stays simple and single-node, no cluster, no pooler, no replicas;
its count does not grow, do not complicate it. One separate
Postgres for created bots only (every customer bot instance): only
this one becomes a cluster, per region, because bot count grows.
Never one shared server/cluster for both, never a bot instance
database or role in the platform Postgres, never a platform service
database or role in the bots Postgres. No cross direct database
access in either direction; the two domains talk only over signed
NATS contracts (LAW-TENANT-01).

Bot instances are pinned to one region: database/role, Dragonfly
keys and backup files live only in that region's clusters, reachable
only from that region's services, with no silent cross-region
replication. Moving region is explicit migration by verified backup
only. Dragonfly likewise runs as a cluster behind the cache gateway
(LAW-CACHE-01), keys hash-tagged by instance. Provisioning,
pooler/endpoint, shard registry, in-region failover and Docker
rules are in the detail file.

## Bots and panels

## LAW-BOTUI-01 — Telegram text and buttons

Approved, standing rule (owner rules and text/button court,
2026-12-30). Scope: every platform and customer bot. Navigation
edits the same message; durable results are a new message;
money/destructive actions need amount-bearing confirmation; stale
buttons never act on fresh state; a beginner stuck or a forgeable
callback is a P0; multilingual fa/en.

## LAW-PANEL-01 — Panel design

Approved, standing owner rule (2026-12-30, clarified by the
autonomous-run court 2026-12-30). Scope: frontend, management,
customer console, bot panels. Real shadcn/ui components; full pages
not popups; no refresh or scroll jump; single-line complete labels,
no truncation; spacious phone layout; management and customer
console separate domains with the same visual language.

Clarifications: admin dialogs for money/destructive/provider
actions become full pages; named exceptions only: small Confirm,
mobile sheet, CommandPalette. Truncation only for user data with
full text reachable; interface labels never truncated. Tablet 768
to 1099: 72px rail with label under icon + 264px overlay; below 768
mobile, from 1100 full sidebar. Floating support/Nil button never
covers card content; dark theme uses tokens, no hard-coded sidebar
colours. Demo data never enters normal mode.

## LAW-BOTADMIN-01 — Standard Telegram bot admin panel, same shape for all bots

Approved, owner instruction 2026-12-31. Scope: every platform and
customer Telegram bot (Creator, Wallet, Ads and all product bots),
its backend, panel pages and Telegram surface together; web/console
shows the same truth (LAW-SYNC-01). News bot excluded while
LAW-DRAWER-01 stands. Full checklist, test evidence and entitlement
mechanics: `LAWS-DETAIL-DATA-AND-BOTADMIN.md`; skill
`telegram_bot_admin_panel`.

One general admin-panel structure for all bots, only small per-bot
additions/removals, each recorded in that bot's law section;
silence is not an exception. Always: dashboard stats (user, message
and request counts; last error; last 7 days new users and messages
received/sent), broadcast tools (message, forward, pin/unpin,
delete, segment/filter, flood-limit-safe queued sending with
progress, cancel, delivery/failure report, scheduled broadcast),
admin controls (block/unblock, reports, forward anything, edit
texts and buttons, mandatory channel join with membership check and
resume after join, user list/search/detail, settings with defaults
and preview), role-scoped admins, bot enable/disable, direct
message, warn system, audit log of every admin action
(LAW-DAFTAR-01), password-protected scheduled backup/restore
(LAW-BACKUP-01), and a Mini App console for the same panel where
useful with server-validated initData. Counters come from the bot
backend store per instance, never the browser; broadcast runs
through the shared queue/outbox (LAW-QUEUE-01), never an unbounded
send loop.

Panel placement (owner, 2026-12-31, never repeat): each bot's panel
is with the bot itself, its own Telegram surface, Mini App or bot
panel, not on the platform panel; PVME is the example. Only
platform-level management, such as NFT editions and commission,
lives in the platform panel. Judges check panel scope in every
ruling and reject any proposal that repeats this mistake.

Shared files for everything (owner law, 2026-12-31, corrected same
day: not only payment): for everything a bot or panel needs, the
shared platform files are used first. If a shared file/module does
not exist yet, it is created once as a shared platform module and
every bot/panel uses that one; only the part specific to that
user/bot (its own data, texts, settings, small differences) lives
inside the bot itself. Payment is one instance: kit/payments and
botpay/wallet, never a per-bot payment implementation, including
NFT commission and monthly maintenance. A needed change is made
once in the shared module (LAW-PAY-01, LAW-SYNC-01); a copied/forked
implementation of anything shared is a defect corrected on sight
(LAW-NOSKIP-01). This binds bot backend, admin panel and web
console together.

Plan type and mandatory join (owner, 2026-12-31): every bot checks
its plan through the one shared file `kit/plantype`. Free plan: the
mandatory-join lock is enforced. Paid plan: mandatory join is not
used. Unknown plan fails closed to free until paid entitlement is
proven. Applies to all bots including PVME.

Dynamic entitlement, never static Docker env (owner law,
2026-12-31): plan type/entitlement is never a fixed env value inside
the container (`PRODUCT_PLAN_TYPE` is dead); env carries only
bootstrap identity. The live plan comes from a signed entitlement
claim from the Creator issuer over NATS, applied immediately with
no container recreation and no restart; renewal extends expiry
live, and paid expiry flips back to free automatically by the
`expires_at` check even if the change event is missed. No fresh
proof, or a forged, stale, replayed or foreign-instance claim,
fails closed to free. Claim fields, subjects, issuer service and
exact per-instance ACL: detail file.

## LAW-CREATE-01 — Bot creation and user extraction

Approved, owner instruction 2026-12-30. Scope: Creator bot,
backend, frontend. Managed Bots is the creation path (Telegram
creates the bot, platform fetches and rotates the token); manual
token is the fallback. Extracting users from a previous
platform/bot happens only when the customer gives the old bot token
and presses extract, with a skip button; a bot created by our
Managed Bots needs no extraction. When creation finishes, the
bottom create button is removed with remove_keyboard. Creation
status shows an automatic progress percentage. The buyer becomes
the bot admin; ready is shown only after real instance health.

## LAW-SOURCE-01 — Inspiration only

Approved, standing owner rule. Scope: every section. Other
bots'/designs' sources are inspiration only, never reused without
licence; shadcn block use is owner-authorized under its licence.

## LAW-DRAWER-01 — News bot in the drawer

Approved, owner instruction 2026-12-30. Scope: every section. News
lives inside baseprog; the news bot is put aside and not built,
wired, or judged until the owner reopens it.

## Process: no gaps, one truth, graph

## LAW-NOSKIP-01 — Read everything, skip nothing, fix differences on the spot

Approved, owner correction 2026-12-31. Scope: backend,
frontend/web, panel, every bot, contracts, ACL. Before any work,
the whole web and the whole relevant sources are read; nothing is
passed over cursorily. There is no gap and there never was one
(owner, 2026-12-31). Everything seen goes to the court; the court
decides where it belongs, what it connects to, where it is needed,
whether it is the bot itself or the bot section's settings;
specialists search the sources. Everything is a platform capability
and must exist both in the bots and in the platform/web. If it is
missing on a side, it was written wrong and is corrected in the
same work, never counted as a gap and passed over. Scope: a
capability in the platform bots and the platform web belongs to
both together; a part inside one bot's own panel is checked against
that same bot only, not the other bots. Exception: backend to
backend, when a bot must connect to the platform or the reverse,
both the bot's own laws and the platform laws govern together.
Why this law exists and the fix it produced:
`LAWS-DETAIL-OPS-REGISTRY-BACKUP.md`.

## LAW-SYNC-01 — One truth across web, platform, and bots

Approved, owner correction 2026-12-30. Scope: backend,
frontend/web, panel, every bot. Whatever is in the web is the same
in the platform/bots, and vice versa: same names, prices, caps,
states, terms, disclosures, and money rules on every side a law
binds. A difference found is either fixed to the law or written as
an open correction in the law entry, never left silent, never fixed
on one side only. Backend laws hold both layers: platform laws here
and each bot's own laws. Every bot has its own law section, written
like this law book. A needed new rule is added through the court
first so no problem comes from its absence. Evidence base and the
original conflict list: `LAWS-DETAIL-COURTS-AND-AUDITS.md`; what
remains open is consolidated below.

## LAW-GRAPH-01 — Central graph first, for every project

Approved, owner instruction 2026-12-30. Scope: every section, every
project (backend, frontend/web, bot, panel, edge, NATS, agent,
registry). One central graph holds all skills, all laws, the courts,
and the sections, with their edges: `GRAPH.json` (machine-readable)
and `GRAPH.md` (readable) beside this file, rebuilt by
`graph_build.py`. Every project reads the central graph first,
before re-adding skills or laws per project, then reads the laws
and skills the graph points to for its sections. Skills and laws
are added once, centrally; a project never forks its own copy of
the list. The owner's Persian search for a platform capability must
reach its governing law; correction orders are searchable keywords.
Rebuild/check commands, the graph-app, validation and search
mechanics: `LAWS-DETAIL-OPS-REGISTRY-BACKUP.md`.

## Where capabilities belong

Settled by the courts of 2026-12-30/31 (records in
`LAWS-DETAIL-COURTS-AND-AUDITS.md`); LAW-NOSKIP-01 scope applies
throughout.

- Web + Creator bot together, one truth: store, plan, package,
  my-bots, purchases, balance, renew; search/filter, dashboard,
  support, rented-bot settings, stop/restart/delete/rename, version
  install, package renew/cancel/remove, multi-month/discount, en;
  customer domain, token change, move-single-to-package; Managed
  creation, extraction + skip, remove bottom button, real progress
  percentage.
- Wallet bot + web: topup, withdraw, P2P, history; Creator shows
  balance + link only. Debit notice is Payment/wallet-bot truth and
  is owed in web.
- Ads + web: campaigns, publisher, reports; Creator link only.
  Campaign notices are Ads; expiry/topup/version notices are
  Creator.
- Operator/backend only, management web + backend, stated not-bound
  for customer bots: edge fleet, servers/placement, monitor, NATS
  ACL, requests-out/exit address (customer notified of an egress
  change in web + Creator bot).
- That bot's own panel only, checked against that bot: SUB/payment
  closed list, vpn customer panel, every bot's admin panel
  (LAW-BOTADMIN-01 placement rule). Music central archive lives in
  platform management, not the customer panel. Anonymous inbox is a
  module only inside channel-post/shop-support; the channel-post
  duplicate implementation is a mistake to remove, not a second
  truth. Digital-shop subjects are digitalshop.*, not shop.*.
- Panel reference tree: bot-panels-frontend/panel-web. Other trees
  are copies to sync from it or archive (LAW-RUN-01); the owner may
  overturn the reference choice by instruction.

## Agent, registry, running truth

## LAW-AGENT-REG-01 — Hard agent registration

Approved by the court, owner order 2026-12-30. Scope: backend
(agentmanager/agentd, creator fleet/placement, contracts, NATS
roles, edge), panel (operator registration), every product
instance. Creator bot: no registration surface (operator-only,
stated decision). Full text, evidence, fixes and court:
`LAWS-AGENT.md`; fixes and mistakes list:
`LAWS-DETAIL-OPS-REGISTRY-BACKUP.md`.

Nobody installs or runs anything on an agent, server, edge or
instance without operator permission. Registration is
operator-created with a one-time expiring token bound to one id and
one public key; no self-registration by heartbeat/join.
Per-server/per-edge/per-instance identity, no shared seed or master
secret on an agent; identity from the credential, never a payload
field. Commands signed, scoped to server+instance, fresh (expiry at
most 5 minutes), replay refused; only named callers, never `bot_*`.
Only allowlisted `name@sha256:<64 hex>` images already present locally; the
agent never pulls/builds/loads. Fixed container template from the
agent only: no privileged, no cap add, CapDrop ALL,
no-new-privileges, read-only rootfs, capped noexec tmpfs, non-root
numeric uid:gid, no ports, only the instance data bind. Positive
hard caps (memory/CPU/pids/capacity), atomic admission. One named
operator network, never host/none/container:*/bridge in production;
Docker socket only through the filtered proxy. Refuse by default,
auth before validation, unmanaged containers never touched.
Secret-free audit of every registration, acceptance and refusal. No
install surface (no fetch-at-registration); native runner dev-only.

## LAW-DAFTAR-01 — Daftarخانه: one append-only registry for every action

Approved, court 2026-12-31; owner order 2026-12-31. Scope:
backend, frontend/web, panel, every platform and product bot,
support/Nil. Implementation, tests, court and correction orders:
`LAWS-DETAIL-OPS-REGISTRY-BACKUP.md`.

Nobody is outside the registry: any actor that changes anything
(service, bot, panel operator, Nil, agent) reports actor + action +
subject + detail (no secrets) to the daftar. Records are appended
in order and never deleted or edited; a correction is a new record
referencing the old one. Each record carries seq, UTC time, actor,
action, subject, detail, prev_hash, and its own SHA-256 hash over
length-prefixed fields, so editing, deleting, or reordering any
earlier record breaks the chain and is detected. An append is
durable (fsync) before it is acknowledged; acknowledged records
survive restart. Detail never carries a secret (token/password/key/
seed shapes are refused). One writer process at a time (exclusive
lock); concurrent reporters inside a process are serialized, seq
has no duplicates or holes. A crash-torn tail that was never
acknowledged is the only bytes ever removed, on open, and is
reported. Reading/searching is a panel/management surface and a bot
surface for the owner's own records, same truth both sides
(LAW-SYNC-01); a customer sees only their own subjects
(LAW-TENANT-01). Existing per-service audit tables stay as local
views, never a second truth; their writers must also report here.
Known limit: silently truncating whole tail records cannot be
detected from the file alone; `Head()` (seq + head hash) must be
anchored outside the file on a schedule, and a head that goes
backwards is tampering.

## LAW-RUN-01 — One reference tree; the running binary is that source

Approved, court 2026-12-30. Scope: backend, frontend/web, panel,
every platform and product bot, edge, agent, registry. Nobody is
outside it. Why, mistakes and evidence:
`LAWS-DETAIL-OPS-REGISTRY-BACKUP.md`.

Every section has one named reference tree. Every other copy is
either synced from it in the same work or archived with a README
saying it is not the source. Nobody edits a tree that is not
running. A fix is "visible" only when the live process is proven to
run a binary built from the reference tree after the fix (binary
time/hash of the running process + health), never from source
alone. All sides a law binds are rebuilt and restarted together,
not only the bot. Ports of native services have one written
registry; two caches/databases up at once must be named or one is
stopped.

## Backup

## LAW-BACKUP-01 — Backup and restore for every bot and service

Approved, court 2026-12-30. Scope: backend, every platform and
product bot, panel (that bot's own panel page), Creator/web status.
A bot's backup page is checked against that same bot only
(LAW-NOSKIP-01 scope). Why and mistakes:
`LAWS-DETAIL-OPS-REGISTRY-BACKUP.md`.

Every bot and every platform service has a tested backup and
restore. Restore runs only on an empty store, with an allow-list of
tables/columns, and never carries credentials/secrets. The backup
page states exactly what restore does and does not bring back. A
failed backup is reported to the daftar (LAW-DAFTAR-01) and alerted
to the owner; backup state in the bot panel and in Creator/web is
one truth (LAW-SYNC-01). Exceptions: none; anonymous-chat module
data backs up with its host.

## LAW-BACKUP-02 — Expiry backup and automatic restore on renewal

Approved, owner order 2026-12-31. Scope: backend, every platform
and product bot, Creator/web status, that bot's own panel page.
Whole platform, no bot exempt. Adapters, tests and mistakes:
`LAWS-DETAIL-OPS-REGISTRY-BACKUP.md`.

If a customer forgets to renew and the free tier is full or the
service stops, the platform first takes a backup of that instance's
database and everything belonging to the customer, stores it safely,
and when the customer charges/renews again restores the backup
automatically so no customer data is lost. The trigger is the
dynamic entitlement (LAW-BOTADMIN-01): paid to free on expiry starts
the backup, free to paid on charge/renewal starts the restore, both
without container recreate or restart. One shared contract only,
`kit/expirybackup`, no per-bot duplicate code; each bot supplies
only its snapshot/restore seam. The backup is encrypted
(kit/secretbox AES-256-GCM, no plaintext fallback), instance-scoped
(manifest instance_id + AAD binding; another instance's backup is
refused), and hash-verified by read-back before the service may
stop or anything is deleted: no verified backup, no stop/delete.
Restore is idempotent by backup id, so a repeated renewal never
restores twice and money never doubles; money inside a backup
restores only into an instance with no wallet money yet. A corrupt
backup is refused and kept, never half-restored. Backup state is
one truth in bot panel and Creator/web (LAW-SYNC-01) and every
backup/restore/refusal is reported to the daftar (LAW-DAFTAR-01).

Telegram backup file (owner amendment, 2026-12-31): the encrypted
backup file is sent inside Telegram itself to the configured
owner/admin chat or channel, with the file sha256 hash in the
caption under it plus scope (instance/bot/platform), timestamp and
version. With that file + hash, any bot instance, a whole bot, or
even the platform can be restored at any time. Restore verifies
caption hash, Ed25519 signature and exact scope before touching
data; tampered or wrong-scope files are refused whole. Shared
contract `kit/expirybackup` TelegramBackup (Deliver/RestoreFile),
one file for all bots and platform. No plaintext backup file ever
travels in Telegram.

Retention: how long an expiry backup is kept and what storage costs
are owner decisions, still open. Until the owner decides, retention
is a placeholder that never auto-deletes a customer backup.
Exceptions: none.

## Per-bot laws

Each bot's own laws bind its backend + frontend/panel + Telegram
together unless stated, and are registered line by line in
`LAWS-DETAIL-PERBOT-REGISTRY.md`, with full text in
`LAWS-BOTS-COURT.md` and the specialist extraction reports. Read
the registry lines for every bot the work touches.

Status as recorded 2026-12-31: the 14 product bots guardian,
member, promo, uploader, vpn, channel-post, paid-subscription,
giveaway, shop-support, anonymous-chat (module only), ai-credit,
digital-shop, downloader and music-bot had their 98 laws admitted
by the court; Creator, Wallet and Ads draft laws (21) were not
changed by that verdict and live in `LAWS-CREATOR.md`,
`LAWS-PAYMENT.md` and `LAWS-ADS.md`. PVME laws are also registered
in the detail file and LAW-BOTADMIN-01 binds it. The recorded
law/bot totals do not add up (count warning in the detail file);
cite bot laws by id, not by totals, until the court/graph check
settles it. News bot: LAW-DRAWER-01 only, untouched.

Belonging for product bots (LAW-NOSKIP-01): a platform capability
exists in platform bots + platform web + product-bot backend
together (catalog/price/entitlement/wallet-debit/ads slots/health/
Nil scope/token-domain-package); a part inside one bot's panel is
judged against that same bot only; backend-to-backend binds bot
laws + platform laws together; the ads intermediary exception is
platform ads only (promo is the customer's own manager, no escrow).
Sale is forbidden per bot until its correction orders close with
live evidence; the orders (C-WIRE, C-CACHE, C-PRICE, C-DEBIT,
C-ANON, C-RLS, C-PANELDIST, C-SIGN and the per-bot orders) are in
the detail file.

## Still open: corrections and owner decisions

Consolidated from the audits and courts in the detail files;
cycle amendments may have closed an item
since. Nothing here is a silent gap: each item is a correction
order or an owner decision, never invented.

Corrections:

- Live wiring absent for product bots: real NATS bus/key registry,
  botpay, kit/payments engine, Telegram, panel dist, catalog prices
  (PriceSet=false / price 0 / Sellable=false). Sample prices
  disagree across web, backend and bots until the owner's real price
  enters seed + web + backend + bot at once; until then not sold.
- Shared SERVICE_HMAC_SECRET and shared product role: phase-B
  per-instance NATS identity is the fix (P0, LAW-NATS-04,
  LAW-AGENT-REG-01 mistakes). Legacy pay.* removal with a date
  (LAW-NATS-05). No real-money ads settlement until per-instance
  signing is live.
- Forced RLS missing in platform migrations and several bots
  (shop-support RLS commented out; paid-subscription/anonymous-chat
  in-memory stores). Dragonfly + gateway not merged into main
  kit/bots; direct Redis / no cache corrected to gateway cache.
- Creator automatic progress percentage missing (real backend
  stages, no fake percent); web creation incomplete; debit message
  missing in web. Store mock plans/sample prices to one truth;
  support/Nil demo to real API, labelled until then; inactive UI
  controls wired or removed.
- Reference trees: sync/archive the stale panel snapshot and other
  copies, paneld embeds the real dist, one source per product bot,
  prove running binaries (LAW-RUN-01). creator/internal/edges has
  no tests. Monitor user count unknown for member/ads bots needs a
  count source.
- Daftar wiring, Head anchoring, and the single-writer service
  (C-DAFTAR-WIRE/ANCHOR/SVC). Backup/restore for bots without it,
  guardian/member/promo snapshot export, production backup storage.
- Treasury AllowNegative with no cap/backing; treasury cap is an
  owner decision.

Owner decisions, never invented: real prices; treasury cap;
card-to-card location (LAW-PAY-01 conflict); downloader legal risk;
music licence; giveaway jurisdiction; digital-shop supplier; shop
base and Stars; anonymous-chat reviewer; vpn live panels; expiry
backup retention and storage cost.

## Detail Files

Open with `muse.read` only the files the work touches.

- `LAWS-DETAIL-DATA-AND-BOTADMIN.md` — LAW-TENANT-02 mechanics
  (provisioning, bots-Postgres cluster, Dragonfly cluster, region
  pinning, shard registry, failover) and LAW-BOTADMIN-01 full
  checklist, test evidence, dynamic-entitlement claim/subjects/
  issuer/ACL. Open before provisioning, deployment, region, cache,
  admin-panel, plan-type or entitlement work.
- `LAWS-DETAIL-PERBOT-REGISTRY.md` — every bot's own law lines
  (Creator, Wallet, Ads, existing and new product bots, PVME), the
  14-bot court verdict, correction orders, jury votes and dissent,
  and the unresolved law/bot count warning. Open for any named-bot
  work.
- `LAWS-DETAIL-COURTS-AND-AUDITS.md` — court records and belonging
  decisions (web/Creator/payment/ads draft, edge/servers/NATS/web
  project, autonomous run), the historical 2026-12-30 audit, and
  the superseded specialist draft list. Open for belonging
  questions, verdicts, dissent or old findings.
- `LAWS-DETAIL-OPS-REGISTRY-BACKUP.md` — LAW-NOSKIP-01 history and
  fix, LAW-GRAPH-01 mechanics and graph-app, LAW-AGENT-REG-01
  fixes/mistakes, LAW-DAFTAR-01 implementation/tests/court,
  LAW-RUN-01 and LAW-BACKUP-01/02 why, adapters, tests and
  mistakes. Open before graph, agent, registry, reference-tree or
  backup work.

Section law files in this folder, each the full text for its area:

- `LAWS-AGENT.md` — hard agent registration in full.
- `LAWS-EDGE.md`, `LAWS-SERVERS.md`, `LAWS-NATS.md` — edge fleet,
  servers/placement, NATS roles/ACL/signing.
- `LAWS-WEBPROJECT.md`, `LAWS-WEB.md`, `LAWS-WEBSEC.md` — web
  project, panel pages, panel web/API security.
- `LAWS-CREATOR.md`, `LAWS-PAYMENT.md`, `LAWS-ADS.md` — Creator,
  wallet/botpay, ads platform-bot laws.
- `LAWS-BOTS-COURT.md` and `bots-court-record.md` — 14 product bots:
  coordination, each bot's laws, panel-vs-own-bot, votes, dissent.
- `LAWS-NFT.md` — limited-edition NFT bots; `LAWS-GAME.md` — games;
  `LAWS-TGACC.md` — Telegram account classes and tgagent sessions;
  `LAWS-SECRETARIES.md` — research secretaries.
- `LAWS-COURT-CYCLE1.md` to `LAWS-COURT-CYCLE8.md`, with their
  `*-BACKEND-DETAIL`, `*-PRODUCT-FRONTEND-DETAIL` and `*-REGISTRY`
  companions — court cycle amendments; check the latest cycle
  touching an area before treating a correction order here as open.
- `GRAPH.md`, `GRAPH.json`, `GRAPH-laws.md`, `GRAPH-registry.md`,
  `GRAPH-bots-skills.md`, `GRAPH-edges-exceptions.md` — the central
  graph and its generated views (LAW-GRAPH-01); rebuild with
  `graph_build.py`, never edit generated views by hand.
