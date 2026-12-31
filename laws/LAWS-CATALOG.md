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
