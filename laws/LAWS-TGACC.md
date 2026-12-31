# Telegram user accounts laws (LAW-TGACC-01..09) — tgagent

Court verdict 2026-12-31, jury 24, judges 3 (chief/backend/frontend-bot),
dissent recorded in the report
`~/workspace/goals/goal/hidden_files/tgagent-redesign-court-fa.md`.
tgagent holds Telegram USER accounts (MTProto sessions) for the platform.
Owner design: a session system — another service requests access and
receives a session for a duration it chooses (seconds or minutes); after
it ends it must request a new session; inside the session it requests
what it wants and tgagent applies it. Every service has its own
encryption/key and connects only with that key; a bad key never connects.
Best safe form chosen by the court: the raw Telegram session is NEVER
handed out; the session is a signed capability token with scope, short
TTL and revocation; per-service Ed25519 identity, signed requests, audit.
Governing: LAW-GRAPH-01, LAW-NOSKIP-01, LAW-TENANT-01, LAW-NATS-01,
LAW-DAFTAR-01, LAW-TOKEN-01, LAW-PANEL-01, LAW-DIGITS-01, LAW-SOURCE-01,
LAW-BOTADMIN-01 (panel scope: tgaccounts is platform management, in the
platform panel; a bot's own panel stays with the bot).
Keywords: اکانت تلگرامی, اکانت های تلگرامی, tgagent, سیستم سشن, session system,
capability token, توکن قابلیت, کلید هر سرویس, per-service key, امضای درخواست,
signed request, سشن خام, raw session, قرنطینه, quarantine, سیاست اکانت,
account policy, تگ اکانت, account tag, دفتر ثبت اکانت, account audit, اشتراک تماشا, watch subscription, کد همبستگی, correlation code,
تماشای کانال, channel watch, ارسال پیام اکانت, send from account, عضویت کانال,
join channel, خروج از کانال, leave channel, رویداد ناتس, nats event forwarding.

## LAW-TGACC-01 — Fixed account classes, ownership, isolation
- Status: approved, jury 24-0, 2026-12-31. Scope: backend, panel, bot, web.
- Rule: every account has exactly 1 owner, 1 fixed class (platform,
  customer, ads, support, test, quarantine), 1 instance_id when customer,
  1 sealed session, 1 lifecycle state. Tags select; class decides who may
  ever use it; a tag change never changes class or owner. No account is
  shared between 2 customers; another customer's account is invisible.
  Class change: admin action + mandatory reason + daftar record only.
- Where: tgagent-redesign/tgaccounts Class/Account/AddAccount.
  Test: customer isolation test green.

## LAW-TGACC-02 — Login secrets only pass through
- Status: approved, jury 24-0, 2026-12-31. Scope: backend, panel, bot, web.
- Rule: api_hash, full phone, login code, 2FA password and QR data are
  never stored, logged, cached, indexed, backed up or echoed in errors;
  consumed in memory of the login operation only. Prefer QR. Login
  subjects: no persistence/replay/body logging on NATS, short expiry,
  TLS in production. Support/Nil never see or ask for secrets. Proxy
  credentials are secrets too: masked everywhere, never in replies.
- Where: panel hub tgaccounts (secrets in locals only), contract doc.
  Test: secret payload refused in session act; audit carries no secret.

## LAW-TGACC-03 — Raw Telegram session never leaves tgagent
- Status: approved, jury 23-1, 2026-12-31. Scope: backend, panel, bot, web.
- Rule: the MTProto session stays inside tgagent, sealed per account
  (AES-256-GCM, AAD bound to purpose+user id, key separate from blob).
  No download, copy, display, export or hand-off to any bot/service/panel.
  Panel sees state/health only. Backup holds sealed form only, keys apart.
- Where: tgagent internal/vault; redesign SealHash audit fingerprint.
  Test: no API returns session; cross-account blob cannot open (vault tests).

## LAW-TGACC-04 — Session system: signed capability, chosen TTL, own key
- Status: approved with amendment, jury 22-2, 2026-12-31.
  Scope: backend, panel, bot, web.
- Rule: a service requests access signed with its OWN Ed25519 key
  (registry of public keys; no shared/bearer service key) and receives a
  session: a tgagent-signed capability token with scope (tag, policy,
  exact actions, max ops), TTL chosen by the service within 5 seconds to
  15 minutes, and revocation. After expiry the service must request a new
  session; no silent extension. Inside the session each request is signed
  with the service key + nonce (replay refused) and tgagent applies it.
  A bad signature never connects. instance_id comes from the credential,
  never the request body. Subjects: svc.v1.tgagent.session.open,
  svc.v1.tgagent.session.act, svc.v1.tgagent.session.revoke (new; the old
  svc.v1.tgagent.call with bearer ServiceKey is superseded by this law).
- Where: tgagent-redesign/tgaccounts/session.go Sessions.Open/ActSigned/Revoke.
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
- Where: tgaccounts Policy/Action/Client. Test: read-only cannot send.

## LAW-TGACC-06 — Flood, rate, health, quarantine
- Status: approved, jury 24-0, 2026-12-31. Scope: backend, panel, bot.
- Rule: per-account rate/concurrency/daily caps and FLOOD_WAIT cooldown;
  nobody bypasses queue or caps. Health 0..100 shown in panel; below
  threshold or quarantined accounts are never sessioned. Flood cools the
  account and the selector picks another allowed account or answers
  retry-after. Writes are slow by default and never auto-retried blindly.
- Where: tgagent internal/guard; redesign Engine.Flood/health gate.
  Test: flooded account not sessioned, race green.

## LAW-TGACC-07 — Daftar audit complete, no secret, no private text
- Status: approved, jury 24-0, 2026-12-31. Scope: backend, panel, bot, web.
- Rule: every decision/action is daftar-recorded: who (service+instance),
  account, tag/policy, action, result, reason, time, request/lease id.
  No secret, session, code or unnecessary private text. Append-only;
  correction by compensating record. Customer export: own records only.
  Panel audit filters by account/instance/action/result/time.
- Where: tgagent internal/audit; redesign Engine audit. Test: audit path
  complete, secret search 0.

## LAW-TGACC-08 — Lifecycle and one-time panel redesign
- Status: approved with amendment, jury 21-3, 2026-12-31.
  Scope: backend, panel, web.
- Rule: fixed lifecycle draft, logging_in, active, limited, needs_login,
  quarantine, revoked, deleted; invalid transitions refused and audited;
  revoke/delete/quarantine kills live sessions at once. Panel tgaccounts
  is platform management in the platform panel (not a bot panel): one
  list page + one full page per account, no popup chains, no refresh,
  mobile-first spacious cards, single-line labels, English digits, class
  and owner always beside state, dangerous actions separate with
  amount/name confirmation. Owner list gate stays; per-owner account
  scope is required (not every owner sees every account) — open mistake
  recorded until applied in panel code.
- Where: redesign State/transitions; panel TgAccounts/TgAccount pages.
  Test: invalid transition refused; revoke kills session, race green.

## LAW-TGACC-09 — Timed watch subscription, signed correlation code
- Status: owner decision 2026-12-31, applied locally. Scope: backend, bot, nats, panel.
- Rule: for a timed job a service requests "a session or a code so I can
  recognize you", e.g. "for 24 hours send me everything in this channel".
  tgagent issues a signed correlation code bound to service + instance +
  account + channel/group + policy + expiry (1 minute to 72 hours,
  renewable, cancellable, both signed with the same service key). The
  service holds NO session open. Whatever arrives in that channel is
  forwarded NATS-to-NATS only to the requesting service's own derived
  subject evt.v1.tgagent.watch.<service>.<instance>.<watch id>, carrying the same
  code and a tgagent signature over code+event, so the service
  recognizes it and no other service can receive or forge it. Subject is
  never request-supplied; per-service NATS ACL lets a service subscribe
  only to its own watch subjects. Account picked by tag/policy with
  health/flood/quarantine/customer isolation, only accounts known to be
  members of that channel/group, private chats never watched; service
  ids are [a-z0-9_-] only so no subject injection; unhealthy account drops
  delivery with audit. Caps per account and per service. Audit daftar:
  open/renew/cancel/deliver-drop, no private text in audit.
- Where: tgagent-redesign/tgaccounts/watch.go Watcher.Open/Renew/Cancel/Deliver,
  VerifyCode/VerifyEvent service-side. Subjects: svc.v1.tgagent.watch.open,
  svc.v1.tgagent.watch.renew, svc.v1.tgagent.watch.cancel (production wiring).
- Test: 24h watch, only requesting service+instance subject, forged
  code/event rejected, other service rejected, cancel/renew/expiry,
  replay, tampered payload/chat/code, forged sender, subject injection,
  private/non-member chat — race green (TestWatchNegativeTamperForgeReplay).
