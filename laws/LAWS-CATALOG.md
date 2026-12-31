# Catalog and extraction laws — court 2026-12-31 (sale-ready part 1)

Governing laws read first: LAW-GRAPH-01, LAW-SUBSCRIPTION-01, LAW-MONEY-01,
LAW-PAY-01, LAW-SYNC-01, LAW-NOSKIP-01, LAW-DIGITS-01, LAW-BOTADMIN-01.
Court: chief/backend/frontend/bot judges + customer/tester/defensive-hacker/
programmer, jury 12. Verdict and dissent are in the part report
(`hidden_files/sale-ready/part-catalog-prices-fa.md`). Local, fake/test data,
no push, no real money.

## LAW-CATALOG-01 — Owner price catalog, one PriceSet, TON rate from baseprog

- Status: approved 2026-12-31. Source: owner prices given 2026-12-31.
- Scope: backend, frontend/web, bot, panel — Creator catalog, customer
  console, platform management, entitlement purchase gate.
- Rule: one versioned catalog (`owner-2026-12-31`) holds all 18 bots
  (15 product bots + 3 platform bots: creator, wallet, ads) and the
  platform itself. Owner prices are fixed in TON (owner correction
  2026-12-31): the system runs on TON and the charged amount never
  moves with the rate. The owner stated them in Toman, monthly — one
  bot 50000; every 10 bots inside a package plan 300000; RAM and CPU
  together 100000 (not RAM alone; the CPU quantity of that item is
  not specified yet, only its 1 GB RAM side was recorded, and no
  number is invented for it) — and they were converted once to fixed
  nanoTON in source at 1 TON = 211793 Toman, recorded 2026-12-31
  12:25 Asia/Tehran (live baseprog unreachable from the converting
  machine; public market rate for that moment, cross-checked against
  alanchand, a baseprog currency provider): bot 236079569 nanoTON,
  package of 10 1416477410 nanoTON, RAM+CPU 472159137 nanoTON.
  Toman or the user's own currency is display only: at display time
  the fixed nanoTON price is converted with the day's baseprog rate,
  so a TON rise raises the Toman display (50000 -> 52000) while the
  charged TON stays fixed. Keeping a fixed Toman catalog price and
  converting it to TON at sale time is forbidden.
  No other price number is invented: a package quote whose bot count is
  not a multiple of 10 is refused until the owner prices it, and no
  discount, grace or proration number is derived from examples.
  PriceSet=true for these owner prices. PriceSet is not Sellable:
  Sellable stays false for every bot until its whole chain (live NATS
  identity, shared payment, Postgres/RLS, real Telegram journey, panel
  proxy, expiry backup/restore, inspector) is proven.
- Platform bots are catalogued but not sold separately; they are the
  platform. Their separate price is not invented.
- The live rate baseprog already fetches is for display conversion
  (and Toman-denominated top-ups), never for pricing the catalog: walletd (botpay's successor) asks baseprog's currency service
  over NATS, `svc.v1.currency.symbol` with symbol `gram` in IRT, and
  answers the one shared quote subject `svc.v1.wallet.ton.quote`.
  kit/payments takes the rate only through that path (its TONRate hook);
  no bot, panel or env var keeps its own rate and no rate is hard-coded
  anywhere. A missing, wrong-symbol, non-positive or stale (older than
  5 minutes) quote fails closed: no TON quote, no sale at a guessed
  rate. Conversion is integer nanoTON, rounded up, never float. The
  rate source is settled by the owner (2026-12-31); it is not an open
  owner decision. Per LAW-BASEPROG-01 baseprog is shared by all the
  owner's projects: `svc.v1.currency.symbol` is the generic contract
  any of his projects calls directly; `svc.v1.wallet.ton.quote` is
  only this platform's consumer of it (its own Toman prices and
  nanoTON conversion), never a rate path another project copies.
- How parts meet: Creator catalog code is the one price truth; the
  customer catalog and admin catalog contracts carry the same fields;
  panel and Creator bot display them; entitlement purchase requires
  PriceSet plus a verified payment reference, so a price alone never
  opens real sale.
- Test: catalog unit tests (18 entries, owner numbers, package/RAM+CPU
  quote, non-multiple refusal, TON ceil + stale/missing-rate fail-closed), Creator API and
  panel type/build checks, entitlement tests.

## LAW-CATALOG-02 — Previous-bot user extraction section in every creation journey

- Status: approved 2026-12-31. Source: owner correction 2026-12-31 —
  the extraction *section*, not an extraction price. No extraction price
  is set, suggested or charged under this law.
- Scope: backend, bot, frontend/web, panel — Creator bot creation
  (single plan, inside package, Managed Bots and manual token), panel
  new-bot journey, catalog/panel capability display.
- Rule: before a bot is completed, the customer may open the
  «استخراج کاربران ربات قبلی» section, supply the previous bot's token,
  and only on the explicit «استخراج کن» press are its users extracted
  (deduplicated, bots excluded, capped) and carried into the new bot's
  settings as `migrated_user_ids`. Skip is always present and creation
  continues automatically. Managed Bots creation does not need
  extraction, but the optional section is offered there too for a
  customer arriving from a previous bot; it is never forced.
- Safety: the previous token message is deleted, the token is sealed
  bound to user+flow, never logged or stored in panel draft storage,
  and is dropped after extraction/skip. Extraction without the token
  plus the explicit press is forbidden; a forged callback extracts
  nothing.
- Catalog/panel: every product bot entry states extraction is
  available in its creation journey; platform bots state it is not a
  customer creation feature. The same truth in Creator, panel and
  catalog (LAW-SYNC-01).
- Test: botui extraction tests (explicit press only, skip, managed
  offer), panel build, catalog tests.

## LAW-TRAFFIC-01 — Account traffic balance, one global fixed TON price

- Status: approved 2026-12-31 by the traffic court (traffic/network,
  payment/backend, panel/console and tester/customer/defensive-hacker
  specialists; chief/backend/frontend/bot judges; jury 12-0 conditional).
  Source: owner model 2026-12-31, replacing the earlier per-bot included
  traffic model. Example amounts the owner gave are examples only and are
  never a constant or a form default anywhere.
- Scope: backend, frontend/web, bot, panel, NATS — Creator catalog and
  packages, customer console, platform management, Creator bot, every
  product bot/project that transfers traffic, and baseprog reporting.
- Rule: traffic belongs to the customer account, not to a bot. A plan
  (single-bot plan or package plan) carries the traffic amount the owner
  enters when adding it in management; buying or renewing that plan adds
  exactly that amount to the customer's one account traffic balance.
  Buying another plan adds its amount to the same balance. No balance is
  stamped on individual bots.
- Account truth: for every account, total granted, used and remaining are
  known; usage is reported per bot/project so it is clear which bot
  consumes most, but every bot deducts from the same account balance.
  Management sees every account and per-bot usage and can edit an
  account's total traffic; every edit is audited in the traffic ledger
  with a reason and an idempotency key.
- Metering: every project measures its traffic and reports it to the
  server (`svc.v1.creator.traffic.report`, shared `kit/traffic` meter in
  Products). baseprog likewise measures download and upload of its
  services separately and reports them to the requesting project with
  source `baseprog` and the service name, attributed to that project's
  instance. A byte is reported by exactly one source: a bot never counts
  traffic baseprog already reported, and the server deduplicates by
  report id, so usage is deducted once from the shared balance. The
  account is derived from the instance, never from a customer field.
- Customer journey: until the account passes its traffic, the console
  shows no traffic purchase section and does not say traffic must be
  bought. When usage passes the balance, the customer is messaged and the
  traffic purchase section opens in the customer console (and the Creator
  bot asks the same status/purchase subjects). Purchased traffic is one
  shared balance for all the customer's bots, never a per-bot purchase.
- Price: traffic has one global fixed price in fixed TON for the whole
  platform, never a per-project price. Local currency is display only,
  converted at display time; the TON amount charged never moves with the
  rate. The owner has not set the global price or its unit yet, so
  PriceSet=false and traffic sale is closed; no price or unit is invented.
- Where it lives: CreatorBot `creator/migrations/0038_traffic.sql`,
  `creator/internal/store/traffic.go`, `creator/internal/api/traffic.go`,
  `platform-contracts/creator/v1/traffic.go`, panel hub/console traffic
  routes, panel `pages/Traffic.tsx` and `pages/admin/Traffic.tsx`, plan
  and package traffic fields in admin catalog; Products
  `products/kit/traffic`. baseprog side still to build: per-request
  download/upload metering in its services and the report call above;
  its API document carries the coordination contract.
- Test: traffic status opens only past the balance, price closed until
  owner sets it, kit meter counts once and resets, NATS role tests for
  product/baseprog/creatorbot/panel subjects, catalog/package tests.

## LAW-CRM-01 — Customer CRM: buyable add-on and included in VIP/higher plan

- Status: approved 2026-12-31. Source: owner decision 2026-12-31
  («هم میتونه افزونه بخره هم میتونه VIP» — heard as VPN, read as VIP:
  the CRM design already uses VIP as the customer label/tier and the
  customer CRM as a paid module or included in higher plans; a VPN
  reading has no meaning in the CRM context, so it is not legislated).
- Scope: backend, frontend/web, bot, panel — Creator catalog and
  packages, customer console, platform management, entitlement.
- Rule: the customer CRM (the in-bot CRM the customer runs for their
  own bot's users) is reachable both ways, never only one: the
  customer can buy it as a separate add-on, and it is also included
  inside VIP or the higher plan. Both paths grant the same CRM
  entitlement; the customer console and Creator bot show one clear
  subscription status (add-on, included in VIP/plan, or inactive,
  with expiry) in both places (LAW-SYNC-01).
- No double payment: a customer who already pays for the CRM add-on
  and then takes VIP or a higher plan that includes CRM is not
  charged for CRM twice, and a VIP/higher-plan customer is never
  offered the CRM add-on as a separate charge while it is included.
  When VIP/the higher plan ends, an unexpired separately bought CRM
  add-on keeps CRM active until its own expiry; when neither is
  active, CRM closes without deleting its data.
- Price: the CRM add-on price, when the owner sets it, is a fixed TON
  price in source like every catalog price (LAW-CATALOG-01); local
  currency is display only, converted at display time with the day's
  baseprog rate. The owner has not set the CRM add-on price or which
  VIP/plan tier includes it yet, so PriceSet=false for the add-on and
  its sale is closed; no price or tier is invented. The owner CRM
  (platform management CRM for the owner) is not sold and is not this
  add-on.
- Where it lives: design only so far — `crm-core.md` two-layer CRM
  design (owner CRM + customer CRM module); no CRM code exists yet.
  Build order (owner CRM first or customer CRM first) is still the
  owner's open decision. When built, the entitlement check is the one
  shared path (add-on OR VIP/plan inclusion), never a per-bot copy.
- Test: when built — add-on purchase grants CRM, VIP/plan inclusion
  grants CRM, both together charge once, VIP expiry with live add-on
  keeps CRM, neither active closes CRM and keeps data, status shown
  the same in console and Creator bot.
