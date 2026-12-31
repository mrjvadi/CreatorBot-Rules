> Superseded on identity: `SERVICE_HMAC_SECRET` is removed; per-service/per-instance Ed25519 identity applies (LAW-SECCLOSE-01 in laws/LAWS-SECURITY-CLOSE.md). Mentions below are historical.

# Detail: court records, belonging decisions and the 2026-12-30 audit

Detail for `LAWS.md`. Open when a belonging question (web vs bot vs
backend), a court verdict, dissent, or an old audit finding matters.
Standing rules live in `LAWS.md`; this file is the record behind
them. Anything below marked superseded or historical does not bind
as written; the correction it produced is in `LAWS.md`.

## Court 2026-12-30 — Web vs Creator vs Payment vs Ads (draft verdict)

Separate law files: `LAWS-WEB.md`, `LAWS-CREATOR.md`,
`LAWS-PAYMENT.md`, `LAWS-ADS.md`. Sources read whole:
panel-web + panel-integration-src, creator/botui + fa.json, wallet +
kit/payments, ads. Drafts bind nobody until jury + chief judge
admit; belonging was later settled in the autonomous-run court
(below) and the edge/servers/NATS/web-project court, which win where
they differ.

Belongs where, as drafted: store/plan/package/my-bots/purchases/
balance/renew = Creator + Web both, one truth LAW-SYNC-01.
Topup/withdraw/P2P/history = Payment (wallet bot); Web wallet topup
+ history only, Creator balance + link only. Campaigns/publisher/
reports = Ads + Web; Creator link only. Domain/version/token-swap/
API tokens/support/Nil = Web only (stated decision needed in court;
domain later corrected to Web + Creator bot, see LAW-NOSKIP-01 fix).
Managed creation/extraction/skip/remove-button/panel-login =
Creator only (web manual token; web creation incomplete).
Notifications expiry/topup/version = Creator; campaign notices =
Ads; debit notice = Payment/wallet bot (missing in Web).

In Creator not Web, as drafted: Managed Bots, extraction + skip,
remove bottom button, deep links, panel one-time login/password,
switches effect, attention home, honest auto-renew text. In Web not
Creator: search/filter, dashboard, domain, version/token swap,
income/AI tabs, CSV, API guide/tokens, promo connect, publisher
settings, ad reports share, tickets/Nil (demo), package
renew/stop/resume/remove, multi-month/discount controls (no
contract), en/theme. In neither complete: auto progress %,
auto-renew execution, package renew in Creator, withdraw in Web,
support real API, Creator en.

Conflicts named then (status now in `LAWS.md` open list):
LAW-MONEY-01 vs ads budget in system:ads + fee/payout (closed by
the ads exception); LAW-PAY-01 card-to-card botpay-only vs kit card
for customer bots (still open); treasury negative no backing; legacy
pay.* debit-policy bypass; two frontend trees reference undecided
(later decided); store preview/mock prices vs backend; group B
sample prices disagreed (web storeCatalog 6/4/6/5 TON vs backend
catalog 2/1/2/1 TON vs bots Sellable=false).

## Court 2026-12-30 — Autonomous run: plan, fix order, clarifications

Full record: court-plan-fa.md in autonomous-platform-run.
Governing: LAW-NOSKIP-01, LAW-SYNC-01, LAW-GRAPH-01, LAW-MONEY-01
(ads exception unchanged), LAW-PAY-01, LAW-TENANT-01, LAW-CACHE-01,
LAW-BOTUI-01, LAW-PANEL-01, LAW-CREATE-01, LAW-DAFTAR-01,
LAW-AGENT-REG-01, LAW-NATS-01 to 08, LAW-WEBPROJ-01 to 08, all bot
laws.

- Admitted: LAW-RUN-01 and LAW-BACKUP-01. Jury 12: 10-2. Dissent
  recorded in the court plan (panel reference tree should be the
  owner's choice; backup law too early for unsold bots) with court
  answers; neither erased.
- LAW-PANEL-01 and LAW-GRAPH-01 clarifications from this court are
  merged into those laws in `LAWS.md` and
  `LAWS-DETAIL-OPS-REGISTRY-BACKUP.md`.
- Belonging decisions from this court are consolidated in `LAWS.md`
  (Where capabilities belong), including the panel reference tree,
  web + Creator parity list, campaign and wallet placement,
  digital-shop subject rename, anonymous-inbox module, and music
  central archive placement.
- Fix order binding the next phases (dated plan): batch 1 platform,
  batch 2 bots, batch 3 frontend, batch 4 bring-up/test, as written
  in the court plan.
- Owner decisions (real prices, treasury cap, card-to-card location,
  downloader legal, music licence, giveaway jurisdiction,
  digital-shop supplier, shop base/Stars, anonymous reviewer, vpn
  live panels) are listed with options in the court plan and are
  never invented; the open list is consolidated in `LAWS.md`.

## Court 2026-12-31 — Edge, Servers, NATS, Web project (approved)

Separate law files: `LAWS-EDGE.md` (LAW-EDGE-01 to 08),
`LAWS-SERVERS.md` (LAW-SERVER-01 to 08), `LAWS-NATS.md`
(LAW-NATS-01 to 08), `LAWS-WEBPROJECT.md` (LAW-WEBPROJ-01 to 08);
`LAWS-WEB.md` completed in place (page layer under LAW-WEBPROJ), not
duplicated. Sources read whole, no guessing: src/edge,
src/agentmanager, src/platform-nats, src/platform-contracts, creator
placement/fleet/domains/edges/api, src/monitor, src/panel +
panel/web, panel-integration-src, bot-panels-frontend/panel-web,
Creator bot botui. Governing: LAW-NOSKIP-01, LAW-SYNC-01,
LAW-TENANT-01, LAW-DIGITS-01, LAW-PANEL-01, LAW-PAY-01,
LAW-MONEY-01 with the ads intermediary exception (nothing in this
court widens it).

Belonging decided here is consolidated in `LAWS.md` (Where
capabilities belong). Two points specific to this court: customer
domain, token change and move-single-to-package were fixed in web +
Creator bot together on 2026-12-31, verified in botui/manage.go;
wallet/botpay subjects stay under LAW-PAY-01 and the wallet bot
laws, and this court binds only their bus rights (LAW-NATS-03/05).

Verdicts: chief law judge admits all 32 laws (no conflict with
existing laws; the LAW-EDGE-01 draft from 2026-12-30 specialists is
superseded by LAW-EDGE-01 to 08; LAW-NATSACL-01/LAW-SIGN-01/
LAW-AGENT-01 drafts are absorbed into LAW-NATS-01 to 08/
LAW-SERVER-04 to 06). Backend judge: approves, notes phase-B
per-instance identity + shared SERVICE_HMAC_SECRET remain the top
mistake (LAW-NATS-04). Frontend judge: approves, reference-tree
decision (LAW-WEBPROJ-01) is the binding fix for the 184-entry
drift. Bot judge: approves, customer parity subjects must never
leave customerCreatorSubjects again (LAW-NATS-03). Customer:
server/edge pages are operator-only and that is fine; domain in both
places is what was asked. Tester: laws are testable; evidence
2026-12-31 go test ok: platform-nats, creator placement + domains,
edge proxy + edgenode, agentmanager agent + auth;
creator/internal/edges has no test files (mistake to correct).
Defensive hacker: closed SUB list on both ends, SSRF guard,
allow-only ACL, bot roles without admin subjects are right; shared
product role + heartbeat server-name forgery stay P0 until phase B.
Programmer: buildable inside platform rules, no new dependency,
contracts already carry the subjects.

Jury 12: 11 approve, 1 dissent. Dissent (juror 7): LAW-WEBPROJ-01
reference-tree choice should be the owner's, not the court's,
because platform-local-stack may be the canonical repo clone. Court
answer: evidence (newer, larger, identical in 2 trees vs older
snapshot) decides where it belongs under LAW-NOSKIP-01; owner may
overturn by instruction, and the correction owed (sync/archive the
stale snapshot, mark its README) is recorded either way. Dissent
recorded, not erased.

Fixes applied in that work: stale Persian-digit comments corrected
in lib.tsx of all 3 web trees (code already used fa-IR-u-nu-latn;
comment claimed Persian digits, against LAW-DIGITS-01); LAWS-WEB.md
"domain web only" corrected to web + Creator bot.

Mistakes to correct, with reason, not gaps (cycle amendments may
supersede): (1) sync/archive stale src/panel snapshot (184 differing
entries; a full sync is a separate reviewed change, not a silent
copy); (2) creator/internal/edges has no tests; (3) phase-B
per-instance NATS identity + remove shared SERVICE_HMAC_SECRET (P0,
LAW-NATS-04); (4) remove legacy pay.* with a date (LAW-NATS-05);
(5) store mock plans/sample prices to one truth and support/Nil
demo to real API, labelled until then (LAW-WEBPROJ-04/07);
(6) monitor user count unknown for member/ads bots needs a count
source (LAW-SERVER-08); (7) inactive UI controls without creator
contract wired or removed (`LAWS-WEB.md`). Local only, no push.

## Audit 2026-12-30 — backend + frontend + bot sync (historical)

Checked by section specialists against real source; full evidence in
platform-laws-backend-fa.md, platform-laws-frontend-fa.md,
platform-laws-bot-fa.md (hidden_files). Plan is an example only,
not a law. Findings as recorded then; later courts closed or
converted several into correction orders, so do not cite this audit
as current state without checking `LAWS.md` and the cycle files.

- LAW-DIGITS-01: violations found and fixed locally in bot, backend
  capacity, and both frontend trees; digit guard added to frontend
  prebuild (negative test proven).
- LAW-MONEY-01: open conflict then (ads escrow/commission/payout,
  aigate/creator holds); closed 2026-12-31 by the ads exception in
  LAW-MONEY-01.
- LAW-PAY-01: mostly present; card-to-card also inside kit and old
  botmanager (law says botpay only); treasury AllowNegative with no
  cap/backing; debit message missing in web.
- LAW-CACHE-01: Dragonfly + gateway built and live-tested separately
  (kit-cache-platform) but not merged into main kit/bots; bots still
  took Redis directly.
- LAW-TENANT-01: app-layer isolation + ACL present; forced RLS in
  migrations missing; shared SERVICE_HMAC_SECRET still everywhere
  (P0).
- LAW-BOTUI-01 / LAW-DRAWER-01 / LAW-SOURCE-01: compliant with
  evidence in checked sections.
- LAW-PANEL-01: mostly present (shadcn, full pages, no refresh,
  separate domains); Confirm/sheet exceptions not yet written in law
  (written later, see LAW-PANEL-01 in `LAWS.md`); reference panel
  tree undecided then (panel-web vs panel-integration-src, 38
  differing files; decided later).
- LAW-CREATE-01: Managed Bots, extraction + skip, remove button
  present in bot; automatic progress percentage missing everywhere
  (needs backend stages, no fake percent); web creation incomplete.

## Draft laws proposed by specialists (superseded list)

As proposed 2026-12-30, court verdict then pending. Most have since
been admitted or absorbed in `LAWS-COURT-CYCLE*.md` and the section
files; check there before treating any id below as a draft. Backend
proposals: LAW-LEDGER-01 double-entry ledger as money truth;
LAW-DEBIT-01 withdrawal policy; LAW-IDEMP-01 idempotent money/build
effects; LAW-NATSACL-01 role ACL least privilege; LAW-SIGN-01
signed commands/money events (P0); LAW-TOKEN-01 sealed bot tokens;
LAW-ADS-01 signed ad attribution (P0 for real money); LAW-AGENT-01
container quota/isolation; LAW-EDGE-01 edge/domain ownership;
LAW-NIL-01 scoped Nil, no data extraction; LAW-MIGRATE-01
migrations; LAW-OBS-01 secret-free logs/health; LAW-LEGACY-01
legacy removal dates; LAW-WEBHOOK-01 authenticated Telegram
ingress. Frontend proposals: LAW-FE-I18N-01 language/RTL;
LAW-FE-ROUTE-01 no-refresh navigation; LAW-FE-CARD-01
cards/buttons; LAW-FE-CONFIRM-01 money/destructive confirmation;
LAW-FE-DEMO-01 demo data labelling; LAW-FE-SUPPORT-01 Nil support
context; LAW-FE-STATE-01 page states; LAW-FE-CACHE-01 browser
storage; LAW-FE-A11Y-01 accessibility/phone. Details and evidence
were in the backend/frontend specialist reports.

Bot inventory without law entries yet, as recorded then (Creator
routes, 39 kit modules, botkit SDK, ads/groupwatch/emojisearch/
tgagent, legacy botmanager status): superseded by the per-bot
registry in `LAWS-DETAIL-PERBOT-REGISTRY.md` and the court files.

## LAW-SYNC-01 evidence base

platform-laws-backend-fa.md, platform-laws-frontend-fa.md,
platform-laws-bot-fa.md, platform-laws-audit-fa.md (hidden_files),
plus per-bot extraction from real source 2026-12-30 (the bot laws in
`LAWS-DETAIL-PERBOT-REGISTRY.md`).

## Related files

- `LAWS.md` — standing laws, consolidated belonging and open list.
- `LAWS-DETAIL-PERBOT-REGISTRY.md` — 14-bot court and per-bot laws.
- `LAWS-EDGE.md`, `LAWS-SERVERS.md`, `LAWS-NATS.md`, `LAWS-WEBPROJECT.md` — laws admitted by the edge/servers/NATS/web-project court.
