> Superseded on identity: `SERVICE_HMAC_SECRET` is removed; per-service/per-instance Ed25519 identity applies (LAW-SECCLOSE-01 in laws/LAWS-SECURITY-CLOSE.md). Mentions below are historical.

# NATS laws (قوانین NATS) — approved by court 2026-12-31

Source read whole: `platform-local-stack/src/platform-nats` (README,
DESIGN ADR-001 G-31, roles.go 683 lines, roles_nilops.go, gen.go, tests),
`platform-contracts` (107 Go files, subject constants), `shared/pkg/auth`,
wallet legacy `pay.*`. Scope: backend-to-backend exception of
LAW-NOSKIP-01 — when a bot connects to the platform or the reverse, the
bot's own laws and the platform laws govern together. NATS itself has no
customer surface; every capability a subject carries must still exist on
both customer sides (web + bot) per LAW-NOSKIP-01, or be a stated
operator/backend-only decision in the law that owns the capability.

## LAW-NATS-01 — roles.go is the single truth; allow-lists only; no anonymous
- Status: approved 2026-12-31. Scope: every service, bot, product, panel.
- Rule: `platform-nats/roles.go` is the only source of who may say what.
  Subjects come from `platform-contracts` constants, never string
  literals, so renaming a contract subject moves the permission with it.
  Only allow lists are used (a wildcard overlapping a deny is silently
  filtered by the server, so a deny list would look safe and not be).
  Anything not listed is forbidden. There is no `no_auth_user`: a
  connection without a key is refused, from day one, no migration bridge.
  New subject = contract constant + roles.go entry + test, in the same
  work; a subject in code but not in roles.go is a mistake corrected on
  the spot, never a gap.
- Source: platform-nats/roles.go header, DESIGN.md section 2.

## LAW-NATS-02 — One NKey per role, per-server agent, private inbox, queued responders
- Status: approved 2026-12-31. Scope: platform-nats, every role.
- Rule: each role (wallet, creator, agent-<server>, memberbot, ads,
  panel, edge, product, walletbot, creatorbot, adsbot, tgagent,
  mediaarchive, aigate, monitor, platformbots, nilops, nilagent,
  emojisearch, groupwatch) has its own NKey: public key in server config,
  seed only with the service, no shared password on the wire. Each
  server's agentd is `agent-<SERVER_ID>` and hears only
  `svc.v1.agent.<SERVER_ID>.*`, so one agent cannot steal another
  server's commands. Requesters use a per-role inbox prefix
  `_INBOX.<role>` and may subscribe only `_INBOX.<role>.>`, so no role
  reads another's replies. Responders get `allow_responses: true` (reply
  only to the message received, no publish right on any inbox).
  Responder subscriptions are queue-qualified (`subject queue`), so a
  role cannot listen plainly and read requests meant for another
  instance. Adding a server = re-run `natsauth gen` with the new
  `-servers` list, `nats-server --signal reload`, put
  `env/agent-<server>.env` on that server.
- Source: platform-nats/README.md, DESIGN.md sections 2-3, roles.go.

## LAW-NATS-03 — Bot roles never hold admin or money-approval subjects
- Status: approved 2026-12-31. Scope: creatorbot, walletbot, adsbot, panel.
- Rule: operator subjects (wallet withdrawal queue/decision, creator
  admin catalog/servers/edges/deposits, ads decide/ban/settlements) are
  held by the panel role only; no bot role may hold an admin subject
  (a Telegram bot that could approve a withdrawal could pay itself;
  pinned by `TestNoBotRoleHoldsAnAdminSubject`). Customer subjects are
  the same set for chat and console: token swap, domains, and
  move-single-bot-to-package are in `customerCreatorSubjects` for the
  Creator bot exactly as in the console (token message deleted, sealed,
  one-time confirmation), per LAW-NOSKIP-01 — the old panel-only ACL was
  the mistake that law answers and must never return. Edge routing
  subjects (`edge.allow/route/nodes/report/stay`) are kept out of the
  console list: the panel cannot read them, only edged asks them.
- Source: platform-nats/roles.go (adminWalletSubjects,
  customerCreatorSubjects, consoleCreatorSubjects, edgeCreatorSubjects).

## LAW-NATS-04 — Shared product role is a known weakness; per-instance identity is the fix
- Status: approved 2026-12-31. Scope: products, link, sponsor, member.
- Rule: all rented product containers share the one `product` role: it
  may ask member.check, sponsor.slots, panel.keys.resolve, emoji.search,
  archive.catalog, ai product subjects, and publish/answer on
  `svc.v1.link.*.*` (queue `link` only). The bus therefore does NOT tell
  products apart: a compromised container can publish on any link address
  and read `_INBOX.product.>` replies; the per-message HMAC under a key
  only the two paired bots hold is what stops link forgery today. This is
  a mistake to correct (phase B: per-instance identity/keys, removing the
  shared `SERVICE_HMAC_SECRET` that `shared/pkg/auth` still derives
  service keys from), never a gap to pass over. Until it closes, no new
  money-moving subject may be granted to the shared product role, and
  ads real money stays forbidden until per-instance signing is proven
  live (LAW-BOT-ADS-05). The same applies to an agent naming another
  server in its heartbeat payload.
- Source: platform-nats/DESIGN.md section 4, roles.go `product()`,
  shared/pkg/auth/auth.go.

## LAW-NATS-05 — Legacy pay.* is closed and being removed; float money is forbidden
- Status: approved 2026-12-31. Scope: wallet, platform-nats, every caller.
- Rule: legacy botpay subjects (`pay.balance/authorize/deduct/credit/
  transfer/invoice.*`, float64 TON, codes 0/1/2/3) have no caller in the
  new platform: wallet subscribes `pay.>` (queue `botpay-workers`) and
  publishes `pay.completed.*` + `wallet.updated`, and no role may publish
  to `pay.>`, so the path is effectively closed. It bypasses the debit
  policy and is a mistake to remove with a date (LAW-LEGACY draft), not a
  gap. New money code uses `svc.v1.wallet.*` integer nanoton only
  (LAW-PAY-01); float64 amounts never enter a new contract.
- Source: platform-nats/roles.go legacy constants, DESIGN.md section 3,
  wallet/internal/payapi/legacy/legacy.go.

## LAW-NATS-06 — Versioned contracts, caller + idempotency, errors envelope
- Status: approved 2026-12-31. Scope: platform-contracts, every service.
- Rule: subjects are versioned `svc.v1.<service>.<action>` for
  request/reply and `evt.v1.<service>.<event>` for events; a breaking
  change is a new version, never a silent reshape. Commands carry
  `caller` identity and an idempotency `key` where the effect must not
  repeat (provision, upgrade, money); replies and refusals use the
  `errors/v1` envelope with a machine `reason`. Contract packages own
  validation (`Validate()`), so a malformed heartbeat/command is refused
  at the contract, not trusted downstream. Services connect with
  `natsx.Connect(..., WithEnvAuth())`; a malformed seed, or seed and
  seed-file set together, refuses to boot.
- Source: platform-contracts/agent/v1, creator/v1, errors/v1,
  platform-nats/README.md.

## LAW-NATS-07 — Seeds are secrets; generation never rotates a live service
- Status: approved 2026-12-31. Scope: platform-nats tooling, operator.
- Rule: `natsauth gen` writes `nats.conf` + `auth.conf`, `seeds/<role>.seed`
  and `env/<role>.env`, all 0600; seeds are never committed and the tool
  prints only public keys and paths. Existing seeds are kept: re-running
  generation never changes a running service's key. Each env file goes
  only to its own service (`product.env` into agentmanager
  `ENV_DIR/base.env`, reaching every product — which is exactly why
  LAW-NATS-04 binds). The `e2e` role is the union of panel + ads publish
  rights, is `DevOnly`, and must never exist in production.
- Source: platform-nats/README.md, gen.go, roles.go `e2e()`/`For()`.

## LAW-NATS-08 — Least privilege per role, named exceptions only
- Status: approved 2026-12-31. Scope: nilagent, nilops, monitor, edge,
  emojisearch, platformbots, aigate, mediaarchive, tgagent.
- Rule: a role holds exactly the subjects its job needs and the comment
  in roles.go says why. nilagent (reads hostile web pages) may only ask
  nilops (`svc.v1.nilops.run/.confirm`) and its own bot token subject;
  nilops is the only responder and holds no money, deploy, token, access,
  or settings subject. monitor holds no wallet subject and changes
  nothing on servers (LAW-SERVER-08). edge asks only edge subjects
  (LAW-EDGE-08). emojisearch answers only emoji.search and asks only
  tgagent.call. Platform bot tokens (`svc.v1.pbot.<bot>.token`) are
  asked only by the services in `pbotv1.TokenServices(bot)` and answered
  only by platformbots. Any widening is a court change to this law, with
  the reason written in roles.go, never a silent ACL edit.
- Source: platform-nats/roles.go, roles_nilops.go, README.md.
- Evidence 2026-12-31: `go test` in platform-nats ok (real-server tests
  need nats-server on PATH, otherwise skip — recorded, not hidden).

## LAW-NATS-09 — Every NATS message is a signed envelope; static bearer and shared secret forbidden for money/admin
- Status: approved 2026-12-31 by project court (24 jury, 3 judges; see
  `~/workspace/goals/goal/hidden_files/nats-whole-system-audit-fa.md`).
  Scope: every NATS subject, service, bot, product instance, baseprog,
  panel, agent, webhook and legacy path — no exceptions by family.
- Rule (پاکت امضاشده ناتس، امضای هر پیام): every NATS message travels in
  the one shared signed envelope (`kit/signedenvelope`, one shared file,
  byte-identical in both kit trees): Ed25519 signature by a per-service
  or per-instance key (never a shared secret, never one key for all
  instances), bound to subject + payload + nonce + issued-at + expiry +
  signer identity, domain-separated canonical bytes. The receiver
  verifies signature, subject binding, expiry window and nonce against a
  replay cache, and fails closed on any missing/unknown signer, tamper,
  replay, expiry or subject mismatch. Idempotency keys do not replace
  the signature or the replay cache.
- Forbidden: a static bearer (`ServiceKey = HMAC(shared secret,
  service_id)` or any constant key) and any shared-secret-derived
  credential as authentication for money-moving or admin/control-plane
  subjects (wallet, pay, ads fund/settle/release/void, creator
  purchase/topup/admin credit, withdraw/refund, deploy/agent, tgagent
  login, webhook register, panel keys, baseprog admin/CDN). Such a
  message is rejected even if the bearer matches. The shared secret
  itself is removed, not rotated into a new shared secret
  (LAW-NATS-04, LAW-SIGN-01).
- ACL: signing does not replace the bus ACL. Each role/instance holds an
  allowlist of exactly its subjects (publish and subscribe separately,
  private inbox per LAW-NATS-02); the real server config
  (nats.conf/auth.conf from roles.go) must exist in the tree, be loaded
  by the deployed server, and be proven by negative tests (a role
  publishing/subscribing outside its allowlist is refused by the
  server). One shared user/password for the whole bus is forbidden.
  No NKey/credentials/TLS outside loopback = refuse to boot.
- Migration: the 2026-12-31 whole-system audit counted 476 subjects:
  5 truly signed, 209 static-ServiceKey bearer, 262 unsigned. Until a
  subject is migrated to the signed envelope + ACL allowlist it is a
  known P0/P1 defect with an owner and a date, never a gap; no new
  unsigned or bearer-only subject may be added, and no money/admin
  subject may go live for real customers before its signed-envelope
  negative tests (tamper, forge, replay, expired, wrong-subject) pass.
  The reference patterns already in the tree (entitlement issuer
  Ed25519 SignedClaim, tgagent watch) are folded into the one shared
  envelope, not copied per service.
- Source: nats-audit-subjects.md + nats-audit-signing.md (2026-12-31),
  kit/signedenvelope, LAW-NATS-01..08.

## Evidence 2026-12-31 — queued cycle part 2 (per-instance identity applied)

- LAW-NATS-04 closed in code: the shared `product` role is deleted from
  `platform-nats` (no role, seed, env file or `_INBOX.product` is
  generated); `instance.go` gives each instance its own NKey, inbox
  `_INBOX.inst-<token>.>`, exact per-kind ACL (unknown kind refused),
  link subscribe only on its own address, link publish only the two v1
  ops. `natsauth gen -instances id:kind,...` writes one env file per
  instance; agentmanager layers it only into that instance's container
  and ignores bus seeds in `base.env`/`<product>.env`.
- LAW-NATS-09 envelope built: `platform-contracts/signed/v1` (Ed25519
  per-instance key, subject+payload+nonce+issued-at+expiry+signer+
  key-version bound, replay cache, revocation and rotation by key
  version, legacy `pay.*` and bearer-only messages rejected).
- Proof: real nats-server negative ACL tests (other kind's money
  subjects, wallet, admin, legacy pay, another instance's inbox and
  link address, anonymous connection all refused; signed money event
  accepted once, replay and forgery rejected at the receiver) plus
  race tests. Report:
  `~/workspace/goals/goal/hidden_files/project-court-24h/queued-nats-identity-fa.md`.
- Still open, not hidden: `SERVICE_HMAC_SECRET` remains in services
  outside the instance path (94 references tree-wide at scan time), and
  each money receiver must call `VerifyMoney` for end-to-end binding;
  until then real ads money stays forbidden (LAW-BOT-ADS-05).
