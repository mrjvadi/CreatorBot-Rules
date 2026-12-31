# Product bots court — record (sources, panel pages, tests, dissent)

Detail file for `LAWS-BOTS-COURT.md` (court 2026-12-31, session opened
2026-12-30; PVME added by owner order 2026-12-31). The laws, belonging
decisions, common contract and correction orders live in the main file;
this file keeps the evidence record behind them. Open it when checking
what was actually read, a bot's full panel page list, test counts, or a
jury dissent. Nothing here overrides the main file.

## Sources actually read (no guessing)

- `hidden_files/bot-wiring-existing/` (products guardian/member/promo/
  uploader/vpn + `products/kit/platformwiring`), report
  `platform-bot-wiring-existing-fa.md`.
- `hidden_files/bot-wiring-new-a/` (channel-post, paid-subscription,
  giveaway, shop-support, anonymous-chat + shared `kit/`), report
  `platform-bot-wiring-new-a-fa.md` (122 PASS local).
- `hidden_files/bot-wiring-new-b/` (ai-credit, digital-shop, downloader,
  music-bot), report `platform-bot-wiring-new-b-fa.md` (104 tests green
  local).
- `platform-laws-bot-fa.md`, `platform-laws-backend-fa.md`,
  `platform-laws-frontend-fa.md`, `platform-laws-audit-fa.md`,
  `platform-bot-panels-frontend-fa.md` + `platform-bot-panels-p0-fa.md`
  (panel registry as judged, before PVME: 147 pages, P1-P94/Q1-Q55;
  existing 5 = REAL, new 9 = MOCK/demo-labelled, news = drawer, no
  pages), and the panel registry
  source `bot-panels-frontend/panel-web/src/pages/bot-panels/registry.ts`.
- Wiring adapter source of every bot was grepped/read in the court
  session: subjects, catalog seed, price flags, event kinds.
- PVME: owner order 2026-12-31 and `pvme-bot-idea-fa.md`; inspiration
  only from public relay/support and Mini App patterns, no source reuse.

## Court composition and how it judged

Chief law judge (registry, conflicts, admission), backend judge,
frontend judge, bot judge (separate domains, cross-domain referred), one
specialist per bot bringing that bot's rules from its real source, and
customer / tester / defensive hacker / programmer reviewers. Jury: 12
per bot (3 customer, 3 tester, 3 defensive hacker, 3 programmer), vote +
dissent recorded per bot below and in `LAWS.md`. Prior specialist jury
votes (wiring/panel courts 2026-12-30) were cited as evidence; this
court's vote admits the laws and the correction orders. PVME was
admitted by owner order, with no jury vote recorded, and is outside the
14-bot verdict counts (98 laws, jury 144-24 of 168).

## Shared wiring by group

- **Existing 5:** `products/kit/platformwiring` — Ed25519 per-instance
  identity, signed `ads.view`/`ads.membership`/`member.join` events
  (full payload: instance from credential, product, slot/ad, nonce,
  expiry, server time window; verifier rejects replay/backdate/
  cross-instance/wrong product), entitlement fail-closed with 60 s
  cache, declarative catalog seed `PriceSet=false`, Nil log scope
  instance+product+page with redaction. 4 shared tests + 2 per bot,
  green. Live bus, key registry, botpay not connected.
- **New group A:** `bot-wiring-new-a/kit` (module `platform/kit`) —
  payments contract (kit/payments + botpay, instance from credential,
  nil engine/entitlement fail-closed), NATS contract v1 per-instance
  identity + negative ACL (legacy `pay.*`, wallet, ads-view, other
  product refused), catalog seed (price 0 = owner sets in console;
  escrow text in seed refused), panel auth HMAC bound
  instance+user+expiry, Nil scope with extraction refusal + log
  redaction. Kit 6 PASS; bots 122 PASS total, 0 FAIL/SKIP; vet+build
  green. No cache in any group-A bot; panel pages MOCK/demo-labelled;
  live transport not connected (each main must call `ValidateStartup`).
- **New group B:** per-bot `internal/wiring` (+ `catalog.go`) —
  per-instance credential (only source of `instance_id`), subjects
  `svc.v1.<bot>.<instance>.<verb>` rejecting wildcard/dot, signed
  envelope per-instance key 5-minute expiry rejecting cross-instance,
  entitlement kit/botpay fail-closed (nil/error/inactive/expired/
  other-instance = refuse), scoped Nil (same instance/bot/page;
  summary/scoped_logs/settings_hint/ticket_context only; token/secret/
  other page/sensitive action without human approval refused, negative
  tests), seed `NeedsRealPrice=true`, `Sellable=false`. 104 tests
  green, vet + race clean, Persian digits in Go code 0. Panel pages
  MOCK; live backend/provider not connected; sample prices disagreed
  across sides (6/4/6/5 vs 2/1/2/1 TON).

## Panel pages, tests, dissent per bot

Page lists are the registry as judged; the panel law binding each list
to its bot is in the main file. Ranges are as recorded in court —
note shop-support [Q42-Q49] and music-bot [Q49-Q55] overlap at Q49 in
the record; no correction was recorded, so none is invented here.

### guardian — محافظ
11 pages [P28-P38]: dashboard, protected links, connected bots,
uploader connection (full page with contract status, not dead link),
locks, users, reports, texts, capabilities, admins, protection
settings. Tests: 97 green, 4 red then aligned, 1 pre-existing red
(`backup.sh` absent from checkout); forged-robot test
`TestForgedRobotPressDoesNotVerify` green. Vote: admit 11-1 (prior
wiring jury 11-1). Dissent (1 customer): guardian sold beside uploader
needs no separate entitlement — bot judge: entitlement stays
instance-level, packaging/price is the owner's. Owner questions open:
limited admin visibility; robot-check expiry.

### member — ممبر
8 pages [P39-P46]: dashboard, channels, connected bots, stats, texts,
capabilities, admins, settings. Tests: 110 green, 1 red (empty-name
stranger text) fixed and green. Vote: admit 10-2 (prior jury 10-2).
Dissent (2 customers): entitlement strictness must not sleep
guardian/uploader — backend judge accepted the narrow form (paid
features only, free membership check continues).

### promo — تبلیغات مشتری
17 pages [P47-P63]: dashboard/daily plan, ads, banners, banner
compose (full page + chat preview), helper-bot send (labelled
wiring-needed until real), campaigns, channels, chat labels,
bots/invite links, templates, publish timeline, stats,
reports/archive, texts, capabilities, admins, settings. Tests: 210
green, 0 red, 2 skip. Vote: admit 9-3 (prior jury 9-3). Dissent
(3 customers): promo has no money, signing is early — bot judge: promo
reports become the basis of customer ad money, so signed attribution
is a sale condition, not decoration.

### uploader — آپلودر
27 pages [P1-P27] (count corrected 2026-12-31; was 29): dashboard,
codes, code slots, delivery links, folders, media/shared archive,
series, ingest, uploads, members, locks + lock report, payments,
internal wallet, broadcast, growth + platform ad slot, guardian
connection, delivery, reports, group tools, texts/buttons,
capabilities, admins, changelog, backup, live status, settings,
bot-swap precheck. Tests: 912 green, 3 skip in full local run; reds
investigated/fixed; second full clean run still owed (proof before
sale). Migration 0033 applied clean on local Postgres. Vote: admit
11-1 (prior jury 11-1). Dissent (1 programmer): mandatory encryption
key may stop a live instance booting — bot judge: exactly why it ships
with migration warning and owner sets the key before deploy.

### vpn — فروش VPN
26 pages [P64-P89]: sales dashboard, sales/plans, VPN products,
categories, locations, upstream panels, configs/hosts, subs, customer
subscription page, customer services, users, orders, payments,
broadcast, notices, locks, texts/buttons, capabilities, admins, API
tokens, changelog, backup, live status, help, settings, end-customer
web panel. Tests: 376 green, 1 red fixed; bot+sales packages timed out
at 600 s (C-VPNTEST). Backup restore built and round-trip tested,
migration 0019. Vote: admit 10-2 (prior jury 10-2). Dissent
(2 customers): keep selling on old approved panels — accepted in
C-VPNLIVE form.

### channel-post — مدیریت کانال
8 pages [Q1-Q8]: dashboard/stats, channels/groups, post compose (full
page, preview, multi-destination), schedule queue, templates,
anonymous inbox (module page inside this panel), ads,
settings/admins. Tests: 26 PASS. Vote: admit 11-1 (prior jury: sell
now 0, wired-then-live 11, reject 1). Dissent (1 hacker): no even-free
release until live NATS ACL proven — accepted into C-WIRE proof.

### paid-subscription — اشتراک کانال خصوصی
6 pages [Q9-Q14]: dashboard, channels, plans/discount codes, orders,
subscribers (expiry filter), settings; Bot API limitation shown with
Alert in panel, same words as Telegram sale text. Tests: 18 PASS.
Vote: admit 10-2 (prior jury 10-2). Dissent (1 customer,
1 programmer): commission model more competitive — rejected; owner
rule explicit, no intermediary outside platform ads.

### giveaway — قرعه‌کشی دعوت
7 pages [Q15-Q21]: dashboard, campaigns, participants, anti-fraud
flags, draw/audit bundle (full page), prize delivery, plan/caps
settings. Tests: 27 PASS. Vote: admit 11-1 (prior jury 11-1).
Dissent (1 hacker): no networked demo until legal review — accepted
(C-GIVELEGAL).

### shop-support — فروشگاه و پشتیبانی
8 pages [Q42-Q49]: dashboard, products, orders, buyers, support
tickets (chat + side details + Nil suggestion layer), channel-import
draft, voice order/invoice (heard text confirmed before invoice),
settings. Tests: 16 PASS; English digits in Money fa fixed. Vote: admit 9-3 (prior jury 9-3). Dissent
(1 customer, 1 tester, 1 hacker): no sale until official-shop/Stars
decision — turned into sale condition C-SHOPBASE + Stars gate closed
by default.

### anonymous-chat — صندوق پیام ناشناس (module only)
5 pages [Q37-Q41] inside the host's panel: inbox stats, message
threads, blocks, reports, link/settings. Tests: 29 PASS. Vote: admit
10-2 (prior jury: standalone 0, module-then-host 10, reject 2).
Dissent: 1 customer wanted standalone sale, 1 hacker full stop — both
rejected; owner forbade standalone chat.

### ai-credit — هوش مصنوعی اعتباری
5 pages [Q22-Q26]: overview/credit use, manual grant, reports/abuse,
credit settings (kill switch, daily cost cap with Progress),
conversation/credit ledger. Tests: 33 green. Vote: admit 11-1 (prior
jury 11-1). Dissent (1 programmer): file ledger temporary, prefer
Postgres — court: testable local persistence now, Postgres at live
wiring, neither faked.

### digital-shop — فروشگاه کالای دیجیتال
4 pages [Q33-Q36]: dashboard, catalog (per-SKU on/off state), orders
(locked quote in detail, sensitive data masked), settings. Tests: 24
green. Vote: admit 12-0 (prior jury unanimous). Dissent: none;
customer warning recorded — shop is an empty showcase until real
supplier and real prices (C-DIGSUP/C-PRICE).

### downloader — دانلودر
6 pages [Q27-Q32]: stats/queue/cache, users, plans/daily quota,
blocklist, takedown requests, settings/free gate. Tests: 30 green.
Vote: admit 9-3 (prior jury 9-3). Dissent (2 hackers, 1 customer):
stop product entirely over copyright — stands recorded; legal risk
decision is the owner's (C-DOWNLEGAL), court does not waive it.

### music-bot — موسیقی
7 pages [Q49-Q55]: dashboard/stats, private archive, search insight,
plan/quota/quality, settings, central archive (management side,
slug-less in registry), voice search with STT status. Tests: 17 green.
Vote: admit 10-2 (prior jury 10-2). Dissent (2): central archive
copyright liability — recorded; source/licence is owner's decision
(C-MUSICLIC), private-only remains the fallback.

### pvme — پی‌وی من
5 pages [Q56-Q60]: chat list, chat thread, user profile and context,
labels and notes, settings and bans. No test count or jury vote
recorded; admitted by owner order 2026-12-31 (two-way
private relay for a restricted account / channel ads and sales
contact; research first, Mini App WebView Open button inside chat like
Telegram chat).

## Court verdict — parts the main file does not carry

The verdict itself (chief/backend/frontend/bot judges, jury 144-24)
is in the main file. Kept here: the chief judge's order list as
admitted — common C-WIRE, C-CACHE, C-PRICE, C-DEBIT, C-ANON, C-RLS,
C-PANELDIST, C-SIGN and per-bot C-UPBACKUP, C-VPNLIVE, C-VPNTEST,
C-PAIDDISC, C-GIVELEGAL, C-SHOPENC, C-SHOPBASE, C-ANONREV, C-DIGSUP,
C-DOWNLEGAL, C-MUSICSTT, C-MUSICLIC — and the reviewer summary:
customer/tester/hacker/programmer found the bots understandable
(fa/en, disclosures named), testable (counts above), not forgeable
where claimed (signed events, one-time tickets/links/tokens, price
from DB, identity HMAC), and buildable inside platform rules (no
per-bot payment, no new escrow).

Fixed in the court session: the registry file created; `LAWS.md`
verdict registered and its stale "gap/open conflict" audit language
superseded by correction orders (ads conflict already closed by
LAW-MONEY-01 exception; card-in-kit referred, not silently kept).
