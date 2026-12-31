# Secretaries whole-platform court laws — approved by court 2026-12-31 (24 jury, 3 judges)

Court verdict 2026-12-31 on the 4 secretary reports in
`~/workspace/goals/goal/hidden_files/secretaries-whole-platform/`
(part-core, part-existing-pvme, part-group-a, part-group-b-nft-games),
under LAW-RESEARCH-01. Full votes, rejects and owner decisions:
`court-apply-fa.md` in that folder. Local fake data only, no push,
PriceSet=false, real sale closed. Registering a law here is not code
applied; each law says what is applied, what is queued, and what is
blocked on the owner. Governing: LAW-GRAPH-01, LAW-NOSKIP-01,
LAW-MONEY-01, LAW-PAY-01, LAW-BOTUI-01, LAW-PANEL-01,
LAW-BOTADMIN-01, LAW-DIGITS-01, LAW-TENANT-01, LAW-CACHE-01,
LAW-DAFTAR-01, LAW-SOURCE-01, LAW-SYNC-01.
Keywords: منشی تحقیق, research secretary, شمارش ربات, bot census,
مینی اپ هر ربات, mini app per bot, دادگاه منشی, secretary court.

## LAW-RESEARCH-02 — Bot census: 18 bots, NFT is a model, games are outside
- Status: approved, jury 24-0, judges 3-0, 2026-12-31.
- Scope: all sections, all reports, store, panel, graph.
- Rule: the platform census is 18 bot nodes: 3 core (Creator,
  Wallet/botpay, Ads) + 5 existing (guardian, member, promo,
  uploader, vpn) + 5 group A (channel-post, paid-subscription,
  giveaway, shop-support, anonymous-chat) + 4 group B (ai-credit,
  digital-shop, downloader, music-bot) + PVME. Sellable products
  are 14, because anonymous-chat is a shared inbox module inside a
  host bot, never a separate product, and the 3 core bots are the
  platform itself. NFT limited editions are an ownership/sale model
  over a dedicated bot, never bot 19. The 3 games (werewolf, city,
  merge-idle) are court designs in the execution queue, outside the
  18 until built and admitted by a later court. No report may mix
  these counts; a count that differs must name which set it counts.
- Applied: this law + graph rebuild; graph bot nodes stay 18.
- Test: graph query fa/en for census returns this law, bot count 18.

## LAW-RESEARCH-03 — Mini App decision per bot, never global
- Status: approved, jury 22-2, judges 3-0, 2026-12-31.
- Scope: every bot, panel, frontend.
- Rule: Mini App is decided per bot. Yes/strong: shop-support
  (buyer catalog), PVME (owner console, heart of the product), vpn
  (has it, service/QR), uploader (catalog/search/series, delivery
  stays in chat). Yes conditional/optional: channel-post (owner
  compose only, never anonymous sender), giveaway (card/leaderboard
  only, join and claim stay in chat), digital-shop and music-bot
  (only after real supplier/licence and stable bot version), NFT
  market (only after LAW-RESEARCH-11 blockers close). No: Creator,
  Wallet, Ads campaign creation, guardian, member, promo for now,
  paid-subscription buyer, anonymous-chat, ai-credit version 1,
  downloader, and all 3 games version 1. Money confirmation,
  receipts, delivery and prize claim always stay as durable chat
  messages even where a Mini App exists. A read-only dashboard Mini
  App for Creator/Ads is a separate future court decision.
- Applied: decision registered; no Mini App built in this cycle.
- Test: graph query fa/en for mini app per bot returns this law.

## LAW-RESEARCH-04 — Core truth fixes: en, real progress, search, packages, fees
- Status: approved, jury 23-1, judges 3-0, 2026-12-31.
- Scope: Creator, Wallet, Ads, panel/web.
- Rule: Creator and Ads get full en and Wallet en is wired into its
  bot UI, because the market is Iran and outside together. Build
  progress is the real backend stage and ready is said only after
  real health (LAW-CREATE-01); no invented percentage. Creator home
  gets the search row its source already has, with filter/dashboard
  in one truth with web (LAW-SYNC-01, LAW-NOSKIP-01). Package renew,
  cancel and remove-bot-from-package exist in Creator as in web;
  web controls without a Creator contract are wired or removed in
  the same work, never left decorative. Sample prices in web,
  backend and bots are one truth or hidden; placeholder prices are
  never shown to a customer while PriceSet=false. Withdrawal
  confirmation shows the exact fee or a fee cap before the user
  confirms, and the web debit notice matches the bot debit message.
  Ads first screen carries the per-100 price example, campaign copy
  exists, and publisher settings are either in both bot and web or
  an explicit written web-only decision. Pagination arrows follow
  RTL in fa (next points left, prev points right, as Wallet already
  does) and LTR in en; token, memo and campaign get one plain line
  for a beginner where they first appear.
- Applied: law registered only. Code execution is queued; the
  Creator tree reference dispute (owner decision) blocks picking a
  single tree for a code edit in this cycle.
- Test: inspector per applied part; fa/en journeys before sale.

## LAW-RESEARCH-05 — Money and registry order before any real money
- Status: approved, jury 24-0, judges 3-0, 2026-12-31.
- Scope: backend, bots, panel, ads, wallet.
- Rule: execution order is money trust first: legacy pay removal
  with a date, every money receiver verifies the signed envelope
  (LAW-NATS-09), shared secret removal outside the instance path,
  daftar wired to every writer with a reading surface in panel and
  Creator and an external head anchor (LAW-DAFTAR-01), then ads key
  registry and signed settlement wired to the real service and
  ledger with canonical types imported from the contract package,
  never copied. No real ads money, no real sale and no settlement
  on member/promo counts until per-instance signing is live and
  proven with negative tests. Premium emoji on buttons comes only
  from one shared button file with plain fallback and fa/en tests;
  no premium claim in sale text before that. Stars, if ever, live
  inside the single shared payment place, never a second payment
  path; the Stars decision itself is the owner's with legal review.
- Applied: law registered; wiring stays in the existing queue
  (ads registry, NATS identity) and is not duplicated here.
- Test: negative forgery/replay tests, inspector gate per part.

## LAW-RESEARCH-06 — baseprog connection gate, no fake dependency
- Status: approved, jury 23-1, judges 2-1, 2026-12-31.
- Scope: backend, bots, baseprog.
- Rule: no bot connects to baseprog until its docs tell the truth
  (no unauthenticated NATS, no fail-open rate limit, English digits
  per LAW-DIGITS-01) and server-side ACL, per-service account,
  per-instance quota from entitlement, and cache behind the
  Dragonfly gateway (LAW-CACHE-01) are in place. Connection is one
  shared client file: fixed subjects, per-instance identity, signed
  envelope, quota, one error shape; no raw customer key, no revived
  revoked key. A bot with no real baseprog need (the 5 existing
  bots and PVME today) must not grow a fake dependency. The news
  bot stays in the drawer (LAW-DRAWER-01); news stays baseprog data.
  Owner clarification 2026-12-31 (LAW-BASEPROG-01): baseprog is
  shared by all the owner's projects, not only this platform; a
  shared need is added there once and consumed by every project that
  needs it, with no per-project duplicate wiring. Whether it is also
  sold to outsiders is still an owner decision; no API key is sold
  before it.
- Applied: gate registered; baseprog code/docs fix is queued.
- Test: docs-vs-law check plus negative ACL/quota tests.

## LAW-RESEARCH-07 — Group A rulings: shared inbox, P1 fixes, legal gate
- Status: approved, jury 22-2, judges 3-0, 2026-12-31.
- Scope: channel-post, paid-subscription, giveaway, shop-support,
  anonymous-chat.
- Rule: anonymous inbox is one shared module; the duplicate inbox
  inside channel-post is removed when the module is installed in
  its hosts, and anonymous-chat is never sold as random chat or a
  separate product. Channel-post P1 before sale: clickable reusable
  templates, ad destination/terms in the approval row, destination
  pagination, queue times in the user timezone. Paid-subscription
  gets a pre-purchase support path. Giveaway gets one plain line
  explaining pending invite points where the invite card is, and a
  jurisdiction legal review before sale; prize stays the
  organizer's, no escrow, no sponsor commission. Shop-support
  Mini App follows LAW-RESEARCH-03. Wiring order for group A:
  entitlement/NATS and shared kit/payments first, then
  Postgres+RLS, then real Bot API journeys, then inspector; no
  group A bot is called sellable before that chain.
- Applied: law registered; runtime wiring stays in the queue.
- Test: two-tenant tests, stale/forged callback tests, inspector.

## LAW-RESEARCH-08 — Existing bots and PVME: bundles, backup, driver gate
- Status: approved, jury 21-3, judges 3-0, 2026-12-31.
- Scope: guardian, member, promo, uploader, vpn, PVME.
- Rule: guardian, member and promo are sold as complements to
  uploader, not as lonely standalone products; bundle price is the
  owner's. Uploader backup covers users, subscriptions and wallet
  before any instance migration, and a customer-content policy with
  fast report handling is part of the sale law. Member Left counts
  and promo stats timezone are shown honestly (unknown is said as
  unknown, timezone is labelled); settlement never rests on an
  unsigned count. Guardian error pages get an exit/contact path.
  Vpn drivers for new 3x-ui paths and Hiddify stay unsold until
  live-verified against an owner test panel; only verified panels
  are sold. PVME is rebuilt on the shared kit and webkit, not
  separate code, and its production persistence closes before sale;
  PVME, anonymous inbox and shop tickets are three different
  things and are never merged. Source truth is stated per version:
  pre-patch source and locally patched copy are never mixed in a
  claim, and neither is sellable today.
- Applied: law registered; execution queued with inspector gate.
- Test: backup/restore proof, driver live proof, negative access.

## LAW-RESEARCH-09 — Group B order and external-dependency gates
- Status: approved, jury 20-4, judges 2-1, 2026-12-31.
- Scope: ai-credit, digital-shop, downloader, music-bot.
- Rule: order to sale is music-bot and ai-credit first (contractable
  dependencies), digital-shop only after supplier tests, downloader
  only after an explicit owner legal decision. The ai-credit design
  selling credit packs with escrow and a revenue share is rejected
  under LAW-MONEY-01 and stays disabled; it returns only with an
  explicit owner exception and legal review. The digital-shop
  design with margin plus escrow plus core supply is rejected the
  same way; supply from the shop owner's own account through the
  shared payment module is the only registered model. Downloader
  production resolver and any bypass of platform limits are
  rejected until the owner legal decision; the low-risk allowed-
  source variant is an owner choice. Music central archive needs a
  licence/provenance decision before any real catalog; music-bot
  callbacks get version/nonce and server re-check of quota and
  takedown, and playlist/favorites/history inner pages are finished
  in the bot. Placeholder prices are never shown (PriceSet=false).
- Applied: law registered; group B runtime wiring stays queued.
- Test: supplier small-amount protocol, licence gate, inspector.

## LAW-RESEARCH-10 — Support, Nil, entitlement and expiry backup instantiation
- Status: approved, jury 23-1, judges 3-0, 2026-12-31.
- Scope: panel, Creator, every bot.
- Rule: the local support/ticket and scoped Nil module is wired to
  panel and Creator with no invented SLA numbers; SLA, attachment
  limits and working hours are owner decisions and stay empty until
  he sets them. Nil stays scoped to the current page/ticket/bot
  with negative extraction tests. Entitlement gets its production
  caller in Creator and a database-backed issuer store; plan type
  is never static env. Expiry backup is instantiated in every bot
  main with real restore and one status truth in panel, Creator
  and bot (LAW-BACKUP-01, LAW-BACKUP-02); retention period and
  storage cost are owner decisions and nothing auto-deletes before
  them. A bot without real restore is not stopped or deleted in a
  way that loses customer data.
- Applied: law registered; wiring stays in the existing queue.
- Test: extraction negative tests, restore proof, expiry flip proof.

## LAW-RESEARCH-11 — NFT production blockers before any market
- Status: approved, jury 22-2, judges 3-0, 2026-12-31.
- Scope: NFT model, platform panel, holder bot panel.
- Rule: no NFT market, Mini App or real trade until the inspector
  blockers close: durable compensation record in the shared ledger
  with retry and alarm, production idempotency guarantee with
  ambiguous-charge reconciliation, a needs-attention state for
  failed transfer, persistent platform licence key with the honest
  documented-not-enforced label until enforced, no monthly charge
  with empty period or while PriceSet=false, suspension rule for
  non-payment, non-empty identity and price cap and real caller
  authentication outside the module, and update broadcast with a
  per-serial queue and delivery report. Edition settings live in
  the platform panel; each edition bot panel stays with its holder
  (LAW-PANEL-01). Transfer stops the old instance fully and starts
  the new owner's, with rollback. No profit promise is ever sold;
  only edition ownership and the right to run it.
- Applied: law registered; module fixes queued, sale stays closed.
- Test: restart/compensation tests, transfer rollback, inspector.

## LAW-RESEARCH-12 — Games order, one social rule set, no money promise
- Status: approved, jury 20-4, judges 2-1, 2026-12-31.
- Scope: werewolf, city, merge-idle game designs.
- Rule: build order is merge-idle first (fast entry, testable
  economy), then werewolf (also the natural first limited NFT
  candidate), then city (loyalty, long subscription). Version 1 of
  each is bot only (LAW-RESEARCH-03). The separate social/retention
  numbers are proposals, not law, until unified with the version 1
  designs into one rule set by the court; room and faction sizes
  must be one number in one place. Revenue is subscription, season
  pass and allowed digital items through the shared payment place
  only (LAW-GAME-06); no prize pool, no withdrawable balance, no
  tap-to-earn or airdrop promise, points say they have no cash
  value. Server is authoritative for points, energy, votes, roles
  and rewards. Which game is truly first and its price remain
  owner decisions if he overrides this order.
- Applied: order registered; no game code built in this cycle.
- Test: economy playtest, anti-cheat and AFK tests, inspector.

## LAW-RESEARCH-13 — Applied means evidence, inspector gate, honest status
- Status: approved, jury 24-0, judges 3-0, 2026-12-31.
- Scope: all sections, every court cycle.
- Rule: a registered law, a local mock, a design doc and a patched
  copy are four different statuses and are never reported as each
  other. Applied means code in the correct reference tree, tests
  run with results, graph rebuilt and proven with fa/en queries and
  0 errors, and an inspector team of 10 to 15 programmer, security
  and tester specialists approving that part before the next part
  starts; defects return to the executive team. Sellable is said
  only when the whole chain for that bot is closed: live NATS
  per-instance identity, shared payments, Postgres+RLS, real Bot
  API journey, panel proxy, backup/restore, owner price with
  PriceSet true, and inspector approval. Until then every bot in
  the census is Sellable=false and real sale is closed.
- Applied: this cycle applied law registration, graph rebuild and
  query proof; code parts remain queued under this gate.
- Test: graph check 0 errors, fa/en query proof in court report.
