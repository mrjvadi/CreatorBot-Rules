# Telegram user accounts laws (LAW-TGACC-01..10) — baseprog tgaccounts

Court verdict 2026-12-31, jury 24, judges 3 (chief/backend/frontend-bot),
dissent recorded in the report
`~/workspace/goals/goal/hidden_files/tgagent-redesign-court-fa.md`.
baseprog tgaccounts holds Telegram USER accounts (MTProto sessions) for
all of the owner's projects; CreatorBot only leases them (LAW-TGACC-10,
owner decision and court 2026-12-31). Until the migration gate in
LAW-TGACC-10 is met, the current CreatorBot tgagent stays as the interim
operator, frozen: security fixes only, no new capability, tool or caller.
Owner design: a session system — another service requests access and
receives a session for a duration it chooses (seconds or minutes); after
it ends it must request a new session; inside the session it requests
what it wants and baseprog tgaccounts applies it. Every service has its own
encryption/key and connects only with that key; a bad key never connects.
Best safe form chosen by the court: the raw Telegram session is NEVER
handed out; the session is a signed capability token with scope, short
TTL and revocation; per-service Ed25519 identity, signed requests, audit.
Governing: LAW-BASEPROG-01, LAW-GRAPH-01, LAW-NOSKIP-01, LAW-TENANT-01, LAW-NATS-01,
LAW-DAFTAR-01, LAW-TOKEN-01, LAW-PANEL-01, LAW-DIGITS-01, LAW-SOURCE-01,
LAW-BOTADMIN-01 (panel scope: the account panel belongs to
baseprog-admin with its owner; the CreatorBot panel shows only its own
leases; a bot's own panel stays with the bot).
Keywords: اکانت تلگرامی, اکانت های تلگرامی, tgagent, سیستم سشن, session system,
capability token, توکن قابلیت, کلید هر سرویس, per-service key, امضای درخواست,
signed request, سشن خام, raw session, قرنطینه, quarantine, سیاست اکانت,
account policy, تگ اکانت, account tag, دفتر ثبت اکانت, account audit, اشتراک تماشا, watch subscription, کد همبستگی, correlation code,
تماشای کانال, channel watch, ارسال پیام اکانت, send from account, عضویت کانال,
join channel, خروج از کانال, leave channel, رویداد ناتس, nats event forwarding,
گرفتن اکانت, اجاره اکانت, اجاره اختصاصی اکانت, اجاره مدت‌دار اکانت,
آزادسازی اکانت, انقضای اجاره, تمدید اجاره, لغو اجاره, قرنطینه میان‌اجاره,
سند اجاره امضاشده, مالکیت baseprog, مصرف‌کننده baseprog, داکیومنت نسخه‌دار استفاده,
telegram account lease, exclusive account lease, timed account lease,
lease grant, signed lease grant, lease expiry, lease epoch, fencing token,
quarantine between leases, baseprog tgaccounts, versioned usage document.

## LAW-TGACC-01 — Fixed account classes, ownership, isolation
- Status: approved, jury 24-0, 2026-12-31. Scope: backend, panel, bot, web.
- Rule: every account has exactly 1 owner, 1 fixed class (platform,
  customer, ads, support, test, quarantine), 1 instance_id when customer,
  1 sealed session, 1 lifecycle state. Tags select; class decides who may
  ever use it; a tag change never changes class or owner. No account is
  shared between 2 customers; another customer's account is invisible.
  Class change: admin action + mandatory reason + daftar record only.
- Where: baseprog tgaccounts (interim design: tgagent-redesign/tgaccounts
  Class/Account/AddAccount).
  Test: customer isolation test green.
- Amendment 2026-12-31 (LAW-TGACC-10): the account owner is baseprog;
  classes are baseprog pools. The lease consumer is a separate concept:
  project + service, plus instance_id only when the consumer is
  customer-based. Owner and lease consumer are never the same field;
  a lease gives no ownership, class or tag right.

## LAW-TGACC-02 — Login secrets only pass through
- Status: approved, jury 24-0, 2026-12-31. Scope: backend, panel, bot, web.
- Rule: api_hash, full phone, login code, 2FA password and QR data are
  never stored, logged, cached, indexed, backed up or echoed in errors;
  consumed in memory of the login operation only. Prefer QR. Login
  subjects: no persistence/replay/body logging on NATS, short expiry,
  TLS in production. Support/Nil never see or ask for secrets. Proxy
  credentials are secrets too: masked everywhere, never in replies.
- Amendment 2026-12-31 (LAW-TGACC-10): login happens only in the
  baseprog-admin panel; the CreatorBot panel has no login or secret
  screen after migration. Interim-only: the current CreatorBot panel
  hub tgaccounts passes secrets through in locals only, frozen.
- Where: baseprog-admin login (interim: panel hub tgaccounts), contract doc.
  Test: secret payload refused in session act; audit carries no secret.

## LAW-TGACC-03 — Raw Telegram session never leaves baseprog tgaccounts
- Status: approved, jury 23-1, 2026-12-31. Scope: backend, panel, bot, web.
- Rule: the MTProto session stays inside baseprog tgaccounts, sealed per account
  (AES-256-GCM, AAD bound to purpose+user id, key separate from blob).
  No download, copy, display, export or hand-off to any bot/service/panel.
  Panel sees state/health only. Backup holds sealed form only, keys apart.
- Amendment 2026-12-31 (LAW-TGACC-10): the sealed session's home is
  baseprog tgaccounts, not CreatorBot tgagent; the rule itself is
  unchanged and moves with the owner.
- Where: baseprog tgaccounts vault (interim-only: CreatorBot tgagent
  internal/vault); redesign SealHash audit fingerprint.
  Test: no API returns session; cross-account blob cannot open (vault tests).

## LAW-TGACC-04 — Session system: signed capability, chosen TTL, own key
- Status: approved with amendment, jury 22-2, 2026-12-31.
  Scope: backend, panel, bot, web.
- Rule: a service requests access signed with its OWN Ed25519 key
  (registry of public keys; no shared/bearer service key) and receives a
  session: a baseprog tgaccounts-signed capability token with scope (tag, policy,
  exact actions, max ops), TTL chosen by the service within 5 seconds to
  15 minutes, and revocation. After expiry the service must request a new
  session; no silent extension. Inside the session each request is signed
  with the service key + nonce (replay refused) and baseprog tgaccounts
  applies it.
  A bad signature never connects. instance_id comes from the credential,
  never the request body. Subjects are named only in the baseprog
  versioned usage document. Superseded/interim-only: the old
  svc.v1.tgagent.session.* and svc.v1.tgagent.call subjects exist only
  for current callers during the freeze and are never a basis for a
  parallel implementation or a lease bypass.
- Amendment 2026-12-31 (LAW-TGACC-10): a capability session exists
  only inside an active lease, bound to lease_id and lease epoch, and
  never outlives the lease. Every act checks the live epoch in the
  daemon; an old-epoch token does nothing. Subjects move to the
  baseprog namespace named in its versioned usage document.
- Where: baseprog tgaccounts session (interim design:
  tgagent-redesign/tgaccounts/session.go Sessions.Open/ActSigned/Revoke).
  Test: wrong key, TTL range, replay, expiry re-request, revoke — race green.

## LAW-TGACC-05 — Bounded actions, ready policies, easy use
- Status: approved, jury 23-1, 2026-12-31. Scope: backend, panel, bot, web.
- Rule: a session allows only its exact named actions (account.test,
  channel.check_member, message.read, message.send, group.join,
  group.leave); outside
  the list nothing runs, even with a valid session. Ready policies first:
  read-only, standard, ads, support; custom policy only through the court.
  Owner decision 2026-12-31: sending messages from the user account is
  allowed (standard and support policies; read-only still cannot send),
  and the account may join and leave channels/groups (standard and ads).
  Easy use is 3 steps for every bot/service: open session, act, release —
  one shared client, no per-bot duplicate code (LAW-BOTADMIN-01 shared
  files). Minimal output; raw Telegram replies never returned.
- Amendment 2026-12-31 (LAW-TGACC-10): the action catalogue, ready
  policies and shared client belong to baseprog tgaccounts. Easy use
  is: lease, open capability session inside the lease, act, release.
  No session or action runs without an active lease and valid epoch.
- Where: baseprog tgaccounts Policy/Action/Client. Test: read-only cannot send.

## LAW-TGACC-06 — Flood, rate, health, quarantine
- Status: approved, jury 24-0, 2026-12-31. Scope: backend, panel, bot.
- Rule: per-account rate/concurrency/daily caps and FLOOD_WAIT cooldown;
  nobody bypasses queue or caps. Health 0..100 shown in the
  baseprog-admin panel; below
  threshold or quarantined accounts are never sessioned. Flood cools the
  account and the selector picks another allowed account or answers
  retry-after. Writes are slow by default and never auto-retried blindly.
- Amendment 2026-12-31 (LAW-TGACC-10): caps, health, flood cooldown
  and quarantine run in baseprog tgaccounts; a quarantined or flooded
  account is never leased or sessioned, and no action runs without an
  active lease and valid epoch.
- Where: baseprog tgaccounts guard (interim-only: CreatorBot tgagent
  internal/guard); redesign Engine.Flood/health gate.
  Test: flooded account not sessioned, race green.

## LAW-TGACC-07 — Daftar audit complete, no secret, no private text
- Status: approved, jury 24-0, 2026-12-31. Scope: backend, panel, bot, web.
- Rule: every decision/action is daftar-recorded: who (service+instance),
  account, tag/policy, action, result, reason, time, request/lease id.
  No secret, session, code or unnecessary private text. Append-only;
  correction by compensating record. Customer export: own records only.
  The baseprog-admin panel audit filters by consumer/lease/account/
  action/result/time; each consumer sees only its own records.
- Amendment 2026-12-31 (LAW-TGACC-10): the daftar audit lives in
  baseprog tgaccounts and every record carries lease_id and epoch;
  no action without an active lease and valid epoch is ever recorded
  as allowed.
- Where: baseprog tgaccounts audit (interim-only: CreatorBot tgagent
  internal/audit); redesign Engine audit. Test: audit path
  complete, secret search 0.

## LAW-TGACC-08 — Lifecycle and one-time panel redesign
- Status: approved with amendment, jury 21-3, 2026-12-31.
  Scope: backend, panel, web.
- Rule: fixed lifecycle draft, logging_in, active, limited, needs_login,
  quarantine, revoked, deleted; invalid transitions refused and audited;
  revoke/delete/quarantine kills live sessions at once. The account
  panel belongs to baseprog-admin with its owner (not a bot panel and
  not the CreatorBot panel): one
  list page + one full page per account, no popup chains, no refresh,
  mobile-first spacious cards, single-line labels, English digits, class
  and owner always beside state, dangerous actions separate with
  amount/name confirmation. Owner list gate stays; per-owner account
  scope is required (not every owner sees every account) — open mistake
  recorded until applied in panel code.
- Amendment 2026-12-31 (LAW-TGACC-10): the account panel (add,
  login, class, quarantine, revoke, policy, tags) belongs to
  baseprog-admin, with its owner. The CreatorBot panel after migration
  shows only its own leases (lease_id, state, mode, expiry, allowed
  scope) and never login, secret, session or account management.
  Allocation state (available, reserved, leased_exclusive,
  leased_timed, releasing, quarantine) is separate from lifecycle.
- Where: baseprog-admin account pages (interim-only: CreatorBot panel
  TgAccounts/TgAccount pages); redesign State/transitions.
  Test: invalid transition refused; revoke kills session, race green.

## LAW-TGACC-09 — Timed watch subscription, signed correlation code
- Status: owner decision 2026-12-31, applied locally. Scope: backend, bot, nats, panel.
- Rule: for a timed job a service requests "a session or a code so I can
  recognize you", e.g. "for 24 hours send me everything in this channel".
  baseprog tgaccounts issues a signed correlation code bound to service + instance +
  account + channel/group + policy + expiry (1 minute to 72 hours,
  renewable, cancellable, both signed with the same service key). The
  service holds NO session open. Whatever arrives in that channel is
  forwarded NATS-to-NATS only to the requesting consumer's own derived
  subject named in the versioned usage document,
  carrying the same
  code and a baseprog tgaccounts signature over code+event, so the service
  recognizes it and no other service can receive or forge it. Subject is
  never request-supplied; per-service NATS ACL lets a service subscribe
  only to its own watch subjects. Account picked by tag/policy with
  health/flood/quarantine/customer isolation, only accounts known to be
  members of that channel/group, private chats never watched; service
  ids are [a-z0-9_-] only so no subject injection; unhealthy account drops
  delivery with audit. Caps per account and per service. Audit daftar:
  open/renew/cancel/deliver-drop, no private text in audit.
- Amendment 2026-12-31 (LAW-TGACC-10): a watch exists only inside an
  active lease, bound to lease_id and epoch, and its expiry is never
  later than the lease expiry; lease end kills the watch at once, so
  watch can never bypass lease exclusivity.
- Where: baseprog tgaccounts watch (interim design:
  tgagent-redesign/tgaccounts/watch.go), VerifyCode/VerifyEvent
  service-side. Subjects are named only in the baseprog versioned
  usage document. Superseded/interim-only: svc.v1.tgagent.watch.* and
  evt.v1.tgagent.watch.* are never a basis for a parallel
  implementation or a lease bypass.
- Test: 24h watch, only requesting service+instance subject, forged
  code/event rejected, other service rejected, cancel/renew/expiry,
  replay, tampered payload/chat/code, forged sender, subject injection,
  private/non-member chat — race green (TestWatchNegativeTamperForgeReplay).

## LAW-TGACC-10 — Telegram accounts belong to baseprog; CreatorBot only leases
- Status: approved 2026-12-31, owner decision + court (secretaries
  first, jury 24, judges 3 chief/backend/frontend-bot, all 3 approve
  with amendments). Jury votes: ownership P1 22-2, lease model P2
  20-4, migration order P3 23-1 as amended, interim gate P4 23-1,
  panel P5 21-3, identity P6 23-1. Scope: backend, panel, bot, web, nats.
- Rule: the Telegram-accounts part ("گرفتن اکانت") belongs to baseprog,
  under baseprog laws and its versioned usage document (each version's
  laws kept separately, never overwriting earlier versions). baseprog
  owns the accounts, sealed MTProto sessions, vault, login, account
  panel, action and policy catalogue, shared client, lease registry
  and daftar audit. CreatorBot is only a consuming project under
  LAW-BASEPROG-01: it requests a lease, receives a signed lease grant,
  and acts only inside that lease through short capability sessions.
  CreatorBot never owns, stores, displays or exports an account or a
  raw session, and keeps no parallel tgagent after migration. A
  consumer needing a new action, policy or lease mode asks through the
  baseprog court; it never builds a local copy or a bypass.
- Lease modes (owner rule): 1) exclusive — the account is given to
  exactly 1 service or project and is never given to another consumer
  at the same time, as with antispam; it ends only by consumer release
  or baseprog admin revocation, carries a signed grant, and needs
  signed periodic revalidation so it cannot lock an account forever.
  2) timed — the lease carries a fixed expires_at inside the signed
  grant; at expiry the account is released, passes quarantine, and may
  be leased again. In both modes the lease is exclusive while active
  (admin access only as audited break-glass), non-transferable, and
  gives no ownership, class, tag or raw-session right. Allocation is
  atomic: at most 1 active lease per account; a concurrent second
  request is refused or queued, never both granted. The same
  idempotency key returns the same grant, never a second lease.
- How the parts work together: lease request/renew/release, capability
  session (5 seconds to 15 minutes, LAW-TGACC-04) and watch
  (LAW-TGACC-09) subjects live in the baseprog namespace and are named
  only in the versioned usage document. Session and watch exist only
  inside an active lease, bound to lease_id and lease epoch, and never
  outlive the lease. Every request is signed with the consumer's own
  Ed25519 key (registry with key_id, rotation, revocation; no shared
  or bearer secret) with nonce anti-replay, bound to destination,
  subject, lease_id, epoch and time; every grant, response and event
  is signed by baseprog; per-consumer NATS ACL is the second layer;
  instance_id comes from the credential, never the request body, and
  one central key must never forge instance_id. Every lease end kills
  sessions and watches, raises the epoch, and sends the account
  through quarantine between leases (cooldown, health and flood check,
  cleanup of the previous consumer's trace) before any new lease.
  Daftar audit in baseprog records request, grant, refusal, revalidate,
  renew, expire, release, revoke, quarantine and act results with
  consumer, lease_id, epoch, account_ref, policy and result — never a
  secret, session, code or private text; each consumer sees only its
  own records.
- Interim gate (court P4): migration of real sessions is forbidden
  until baseprog main carries the approved account law, the versioned
  usage document, the account service and lease contract, per-consumer
  identity, NATS ACL, TLS and anti-replay. Checked 2026-12-31:
  baseprog main 76653b7 has none of these (its telegram service is a
  Bot API price notifier, no account service; no mandatory
  per-consumer identity, ACL, TLS or anti-replay — server credential
  is optional and baseprog-admin connects without one),
  so CreatorBot tgagent stays as interim operator, frozen: security
  fixes and critical repair only, no new capability, tool, subject or
  caller, no new bypass; the local CLI/MCP mode is inventoried,
  operator-only and audited until cutover. Building and testing in
  baseprog with fake data and a test account is allowed; moving a
  real session or depending on it is not.
- Migration order (court P3 as amended): 1) approved law, versioned
  usage document and lease contract on baseprog main; 2) signed
  identity, ACL, lease registry, exclusivity and epoch enforcement in
  baseprog, before any real session arrives; 3) daemon built in
  baseprog compatible with the current data format, tested only with
  a test account; 4) server inventory (real compose, volume, env,
  accounts, every current caller) and an equivalent lease decided for
  each caller — today's simultaneous callers list does not map
  automatically to exclusive leases; 5) snapshot and rollback rehearsed
  (rollback is valid only until the new daemon writes or rotates a
  session; the point of no return is written before cutover), then
  move in one short planned stop with exactly 1 active daemon per
  session, never 2; 6) leases activated, old callers path closed,
  stability observation; 7) only then tgagent, its contract and the
  daemon NATS role are deleted from CreatorBot. Exit criteria: every
  caller migrated, no traffic on old subjects, snapshot/restore and
  rollback proven, owner confirms the observation period.
- Where it lives: baseprog tgaccounts service and baseprog-admin
  panel; CreatorBot side only the shared baseprog client, its own
  business mapping of plans to requested policy, its callers
  (emojisearch, mediaarchive, nil-reader, remote MCP) under their own
  leases, and a filtered view of its own leases. No account login,
  secret or account management in the CreatorBot panel after migration.
- Why: owner decision 2026-12-31 — the accounts part belongs to
  baseprog with its laws; CreatorBot consumes under the approved
  baseprog laws and the versioned document, like every other project
  of the owner. A law approved in baseprog is propagated to and
  applied in every consuming project (LAW-BASEPROG-01).
- Source: owner instruction 2026-12-31, LAW-BASEPROG-01 propagation
  rule, LAW-TGACC-01..09 as amended in this file, secretary reports on
  CreatorBot code, baseprog main and the lease design, court verdict
  above.
- Exceptions: none. Interim security fixes in the frozen CreatorBot
  tgagent are maintenance, not an exception to ownership.
- Test/evidence: 2 concurrent lease requests for 1 account produce
  exactly 1 grant; exclusive lease blocks every other consumer; timed
  lease acts fail closed at expires_at; renewal after expiry refused;
  old-epoch session and watch refused after re-lease; replayed and
  wrongly signed requests refused; quarantined account never leased;
  audit carries no secret; after migration the CreatorBot tree
  contains no tgagent, no sealed session and no account-login screen.
- Owner decisions still open (court does not invent them): timed
  lease duration caps and renewal limits; exclusive revalidation
  interval and grace; quarantine duration and cleanup scope; which
  consumer gets which account in which mode and priority when accounts
  are scarce or current simultaneous callers conflict; allowed MTProto
  tool scope per consumer and lease type; who may add and log in
  accounts in the baseprog panel; per-instance credential model;
  cutover stop window, snapshot retention and deletion timing;
  break-glass approval; audit retention.
- Mistakes corrected in this cycle: header and LAW-TGACC-03/04 named
  CreatorBot tgagent as session owner; LAW-TGACC-01 had no consumer or
  lease; LAW-TGACC-08 put the account panel in the CreatorBot panel;
  LAW-TGACC-09 watch was not bound to a lease. All amended above in
  the same cycle, never left as a gap.
