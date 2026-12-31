# Detail: per-bot law registry and the 14-bot court

Detail for `LAWS.md`. Open when work touches a named bot: this is the
registry of each bot's own laws (`LAW-BOT-<NAME>-NN`), extracted
2026-12-30 from real source by section specialists, plus the
2026-12-31 court that admitted the 14 product bots. Full rule text,
sources and test evidence per law are in the specialist extraction
reports named per group and in `LAWS-BOTS-COURT.md`; cycle amendments
in `LAWS-COURT-CYCLE*.md` may supersede a correction order below.

Count warning (unresolved, do not silently fix): the registry heading
says 98 product laws admitted + 21 platform draft = 119, and group B
is headed 32 laws, but the list below also contains PVME (8), making
group B 40 as listed and 127 law lines in total. The 14-bot court
below excludes PVME. LAW-BOTADMIN-01 in `LAWS.md` binds 18 bots
including PVME; the graph correction in
`LAWS-DETAIL-OPS-REGISTRY-BACKUP.md` says 17 bot nodes. The
court/graph check must settle the count; until then cite a bot's own
laws by id, not by the totals.

## Per-bot laws (98 product admitted 2026-12-31; 21 platform draft)

Extracted 2026-12-30 from real source only by section specialists;
nothing invented — missing sides are correction orders (LAW-NOSKIP-01), never gaps. Each bot's laws bind
its backend + frontend/panel + Telegram together unless stated.
Full rule text, sources, and test evidence per law are in the
specialist extraction reports named per group; ids below are the
registry. The 14 product bots' laws were admitted by the court
below; Creator, Wallet and Ads laws remain draft in their own files.

### Platform + existing bots — 52 laws
Source: platform-local-stack/src, bot-wiring-existing/products;
reports platform-laws-bot-fa.md, platform-bot-wiring-existing-fa.md.
Common correction orders: live bus/key-registry/botpay connection, PriceSet=false,
panel dist (guardian/member/promo/vpn), frontend parity unverified.

- Creator (7): LAW-BOT-CREATOR-01 rented products chain
  Product→Version→Plan→Purchase→Subscription→Instance→Placement;
  02 plan price never edited in place (DB trigger); 03 two-phase
  hold→provision→capture, deterministic saga keys; 04 subscription
  lifecycle renew/cancel/resume/grace, notices 7/3/1; 05 creation
  per LAW-CREATE-01, one bot = one live instance, progress % gap;
  06 one-time panel entry, sealed token, token message deleted;
  07 packages/switches listed, web multi-month/discount + domain
  bot-side gaps.
- Wallet/botpay (7): LAW-BOT-WALLET-01 ledger only money truth,
  user balance never negative; 02 only outside-money accounts may
  go negative, treasury cap undecided; 03 debit policy per service,
  bot roles refused on money subjects, legacy pay.* gap; 04
  external:* source-only; 05 P2P TON only, caps in walletd,
  idempotent; 06 withdrawal request+operator approval, no server
  private key; 07 limits read from wallet.limits, debit message,
  top-up address+memo, web debit gap.
- Ads (7): LAW-BOT-ADS-01 advertiser/publisher sides, hub-only
  approval; 02 budget hold user→system:ads — LAW-MONEY-01 ads exception
  (platform advertising may be intermediary, nowhere else); 03 pay-per-member price×category×retention, free
  owner share; 04 daily settlement earned-minus-paid, crash-safe;
  05 slots free/paid, signed answer, forgery gap (real money
  forbidden until per-instance signing); 06 trust score, held
  settlement, operator-only; 07 view campaigns price per 100,
  anti-forgery rules in LAWS-ADS.md.
- guardian (6): LAW-BOT-GUARDIAN-01 optional separate product,
  uploader unchanged without it; 02 signed one-time user-bound
  ticket, key grants passage only; 03 pairing K1–K5 from own bot
  list; 04 membership checked exactly one place, atomic switch;
  05 robot check unforgeable; 06 wiring signed events, fail-closed
  entitlement, PriceSet=false, scoped Nil.
- member (6): LAW-BOT-MEMBER-01 member/requested/absent/unknown,
  unknown never passes; 02 channel only with bot admin, loss/
  recovery one message each; 03 answers only own channels, pairing
  key required, never speaks in channels; 04 cache TTLs, 20 calls/s,
  429 unknown, counts 400 days; 05 HMAC pairing link, resolver
  fallback + circuit breaker; 06 wiring, private-link attribution,
  PriceSet=false.
- promo (6): LAW-BOT-PROMO-01 customer's own ad manager; 02 shared
  schedule package, consumer pulls plan 60 s, 7-day valid_until;
  03 max 5 buttons after locks, platform slots first; 04 named
  invite attribution via member, views not counted; 05 optimistic
  version conflict, admins-only wizard; 06 wiring, banner jobs
  SKIP LOCKED idempotent.
- uploader (6): LAW-BOT-UPLOADER-01 one delivery gate, never
  fail-open, no group delivery; 02 forced RLS instance_id; 03
  platform money out, own sales via kit/payments (LAW-PAY-01 text
  conflict); 04 AES-256-GCM secrets, no key = no boot; 05 guardian
  pairing one-place membership; 06 wiring, full backup missing.
- vpn (8): LAW-BOT-VPN-01 clean-room only; 02 own panels behind one
  driver, unhealthy panel never sold, live panel approval gap; 03
  one payment = at most one config, failure = full refund; 04
  wallet never negative, audited admin money, own sales kit; 05
  my-services renew/extra/location, reminders, grace removal; 06
  backup restore empty-store allow-list, credentials excluded; 07
  wiring signed ads.view only, PriceSet=false; 08 LAW-BOT-VPN-08
  TLS/http written exception with pin, SSRF guard, token hash+sealed,
  backup allow-list, per-instance identity, no shared secret.

### New bots group A — 35 laws
Source: bot-wiring-new-a; report platform-bot-wiring-new-a-fa.md
(122 PASS local). Common correction orders: live NATS/botpay/kit/Telegram,
console registration + price 0 seed, Dragonfly absent, live Nil.

- channel-post (6): LAW-BOT-CHANNELPOST-01 subscription/free-ads,
  no intermediary; 02 entitlement caps fail-closed to free;
  03 publishing integrity, per-destination idempotent, classified
  errors; 04 schedule/recurrence/auto-delete, 6-hour missed window;
  05 channel health, per-action admins, honest stats; 06 forced
  RLS, panel fail-closed, subject allowlist, anonymous-inbox
  duplicate-implementation gap.
- paid-subscription (7): LAW-BOT-PAIDSUB-01 money direct to owner,
  sales fail-closed, intermediary design abolished; 02 member-list
  limitation disclosure fa/en everywhere sold (console gap);
  03 invite link bound to buyer, one-time 30 min; 04 lifecycle
  trial/reminders/grace/renewal/late-payment refund; 05 channel
  health gate; 06 tier caps, capacity, owner discounts; 07 tenant/
  panel/store/subjects, in-memory store gap.
- giveaway (8): LAW-BOT-GIVEAWAY-01 free entry, organizer prize,
  legal disclosure, review gap; 02 rules lock after publish;
  03 membership wall fail-closed; 04 invite points 72-hour final,
  168-hour revoke; 05 commit-reveal auditable draw; 06 claim
  72 hours, alternates; 07 anti-fraud review queue; 08 caps,
  fail-closed entry, forced RLS schema, signed callbacks.
- shop-support (7): LAW-BOT-SHOPSUPPORT-01 order money direct to
  seller, no held state; 02 order idempotency, price from DB never
  callback; 03 digital stock once, manual delivery, encryption
  gap; 04 channel import only ownership+approval, no invented
  price; 05 support tickets lifecycle; 06 Stars digital gate
  closed until owner decides; 07 caps from backend plan, RLS
  commented-out gap, official-shop-base decision open.
- anonymous-chat module (7): LAW-BOT-ANONCHAT-01 module only,
  standalone forbidden, host install gap; 02 sender identity never
  leaks (HMAC only); 03 text-only filtered fresh relay; 04 personal
  link expiry/rotation, hash only; 05 silent block, report
  snapshot encrypted 30 days, retention caps; 06 quota/rate limit,
  ads never inside conversation; 07 panel slice + events carry no
  text/identity, production store gap.

### New bots group B — 32 laws
Source: bot-wiring-new-b; report platform-bot-wiring-new-b-fa.md
(104 tests green local). Common correction orders: real backend (NATS/Postgres/
kit/botpay + provider/supplier/resolver/stt), platform shadcn panel
(registry MOCK), sample price mismatch (LAW-SYNC-01 gap 3).
News bot: LAW-DRAWER-01 only, no new law.

- ai-credit (8): LAW-BOT-AICREDIT-01 credit is not money, pack
  sale disabled; 02 three tiers never convertible, free light only;
  03 reserve-before-call idempotent settle/refund, 90-day expiry;
  04 caps before spend; 05 provider key central ai-gateway only,
  production guard; 06 per-user cache, content filter, edit/new
  message contract; 07 panel bound to instance; 08 wiring signed
  envelope 5 min, fail-closed entitlement, scoped Nil, seed
  Sellable=false.
- digital-shop (8): LAW-BOT-DIGITALSHOP-01 buyer pays owner
  directly, no escrow/commission; 02 placeholder price not
  sellable; 03 quote locks price 90 seconds; 04 delivery only
  after confirmed payment, idempotent; 05 refund first then close,
  uncertain never resends; 06 delivery secret shown once, masked;
  07 caps + supplier boundary fail-closed; 08 wiring/panel/Nil.
- downloader (8): LAW-BOT-DOWNLOADER-01 public links only, user
  URL never fetched, SSRF guard; 02 legal gate, resolver disabled
  until owner accepts risk; 03 quota reserve/commit/release, cache
  half; 04 priority queue, in-flight dedupe; 05 two-layer cache,
  takedown clears both; 06 in-bot subscription via kit/botpay,
  free ads mandatory; 07 delivery/UX contract; 08 wiring/panel/
  events, seed Sellable=false.
- pvme (8): LAW-BOT-PVME-01 two-way private relay, customer sees
  only own chat, owner sees all chats; 02 owner reply routing by
  stored message mapping, forged reply never routes; 03 Mini App
  owner console like Telegram chat, initData HMAC validated on
  server, never trust initDataUnsafe; 04 standard admin panel (telegram_bot_admin_panel skill, same
  shape for all bots): ban/mute/labels/notes/pin/unread/search/
  history, reports with user/message/request counts, last error,
  last-7-days new users and messages, broadcast message, broadcast
  forward, broadcast pin/unpin, broadcast delete with count
  confirmation, segment by label, scheduled broadcast, delivery
  report, audit log, warn, backup/restore, role-scoped admins,
  in bot and Mini App together; 05 anti-flood
  and abuse limits fail-closed, blocked user marked unreachable;
  06 edit/delete/reaction/media sync by mapping, no identity leak
  across customers; 07 fa/en, English digits, beginner-safe texts;
  08 wiring/kit-payments only, subscription only, seed
  Sellable=false, PriceSet=false until owner price.
- music-bot (8): LAW-BOT-MUSICBOT-01 central + private archives,
  private isolated, private wins ties; 02 provenance gate, sample
  seed never published; 03 plan quotas/quality/private caps
  fail-closed; 04 delivery token one-time user-bound, file_id per
  instance; 05 voice search central TinyASR only, baseprog P0 gap;
  06 viral feature set + per-instance RLS tables; 07 panel locked
  to instance, CSRF, demo guard; 08 wiring, kit/payments only,
  seed Sellable=false.


## Court 2026-12-31 — All product bots (14) admitted; no gaps, correction orders

Full record: `LAWS-BOTS-COURT.md` beside this file (platform
coordination per bot, each bot's own laws, panel-vs-own-bot laws,
sources, tests, votes, dissent). Bots: guardian, member, promo,
uploader, vpn, channel-post, paid-subscription, giveaway,
shop-support, anonymous-chat (module only), ai-credit,
digital-shop, downloader, music-bot. News bot: LAW-DRAWER-01,
untouched.

- **Chief judge verdict:** the 98 per-bot laws listed above for
  these 14 bots (6+6+6+6+7+6+7+8+7+7+8+8+8+8) are **admitted
  (approved)** as written in `LAWS-BOTS-COURT.md`. Creator/Wallet/
  Ads draft laws above are not changed by this verdict (their own
  court files: LAWS-CREATOR.md, LAWS-PAYMENT.md, LAWS-ADS.md).
- **Belonging (LAW-NOSKIP-01):** platform capability exists in
  platform bots + platform web + product-bot backend together
  (catalog/price/entitlement/wallet-debit/ads slots/health/Nil
  scope/token-domain-package); a part inside one bot's panel is
  judged against that same bot only; backend-to-backend binds
  bot laws + platform laws together; ads intermediary exception
  is platform ads only (promo = customer's own manager, no
  escrow); anonymous inbox = module inside channel-post/
  shop-support, channel-post duplicate implementation is a
  mistake to remove (C-ANON), not a second truth.
- **No gaps.** Every missing side found is a correction order
  with owner and proof, in `LAWS-BOTS-COURT.md`: C-WIRE (wiring
  adapters exist for all 14 but runtime mostly does not call
  them — verified by grep; startup must construct from
  per-instance credential and fail closed; not faked locally
  because credential provisioning/live bus/botpay are owner/
  server decisions), C-CACHE (Dragonfly via gateway for every
  bot; direct Redis / no cache / local-only cache corrected),
  C-PRICE (owner real price enters seed+web+backend+bot at once;
  until then PriceSet=false / price 0 / Sellable=false, not
  sold), C-DEBIT (web debit message), C-ANON, C-RLS (forced RLS;
  shop-support commented-out, paid-subscription/anonymous-chat
  in-memory corrected), C-PANELDIST (existing dist build; new
  MOCK panel pages wired, labels removed only with evidence),
  C-SIGN (no real-money ads settlement until per-instance
  signing live), plus per-bot C-UPBACKUP, C-VPNLIVE, C-VPNTEST,
  C-PAIDDISC, C-GIVELEGAL, C-SHOPENC, C-SHOPBASE, C-ANONREV,
  C-DIGSUP, C-DOWNLEGAL, C-MUSICSTT, C-MUSICLIC.
- **Superseded stale language:** earlier audit/sync records (in
  `LAWS-DETAIL-COURTS-AND-AUDITS.md`) that say "gap" or "OPEN
  CONFLICT" for these bots are historical evidence only. LAW-MONEY-01 vs ads is closed by
  the owner ads exception in LAW-MONEY-01 itself. Card-to-card
  inside kit/payments for customer bots' own sales vs
  LAW-PAY-01 text is referred to chief judge/owner (explicit
  customer-sales exception or card leaves kit); no new card
  path until decided. Nothing else from the earlier records is
  silently kept.
- **Judges:** backend judge — coordination contract sound, sale
  forbidden per bot until its correction orders close with live
  evidence; frontend judge — per-bot panel structure approved,
  MOCK/dist are orders not readiness, phone visual proof owed;
  bot judge — Telegram behaviour approved under LAW-BOTUI-01/
  DIGITS-01, closed P0s cited with tests in the court file.
  Customer/tester/defensive-hacker/programmer review recorded
  per bot in the court file.
- **Jury 12 per bot, admit laws + correction orders:**
  guardian 11-1, member 10-2, promo 9-3, uploader 11-1, vpn
  10-2, channel-post 11-1, paid-subscription 10-2, giveaway
  11-1, shop-support 9-3, anonymous-chat 10-2, ai-credit 11-1,
  digital-shop 12-0, downloader 9-3, music-bot 10-2.
  Aggregate 144-24 of 168. Dissent recorded per bot in
  `LAWS-BOTS-COURT.md`, none erased (separate entitlement for
  guardian; member strictness; promo signing timing; uploader
  key boot risk; vpn old panels; live-ACL-before-free;
  commission model; giveaway legal demo; shop/Stars decision;
  standalone anonymous chat; ai file ledger; downloader
  copyright stop; music central-archive liability).
- Evidence: local only, fake/sample data (existing Postgres/
  NATS local tests; new-a 122 PASS; new-b 104 green). No live
  bus/botpay/Telegram/server, no push. Green local tests never
  mean ready to sell.

Graph nodes/search for these bots and laws: LAW-GRAPH-01 mechanics
in `LAWS-DETAIL-OPS-REGISTRY-BACKUP.md`.

## Related files

- `LAWS.md` — standing platform laws and the per-bot summary.
- `LAWS-BOTS-COURT.md`, `bots-court-record.md` — full 14-bot court record.
- `LAWS-CREATOR.md`, `LAWS-PAYMENT.md`, `LAWS-ADS.md` — platform-bot draft laws.
