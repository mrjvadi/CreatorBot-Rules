# Web laws (قوانین وب) — approved by court 2026-12-31 (completed, not duplicated)

Project-level law: LAWS-WEBPROJECT.md (LAW-WEBPROJ-01..08). This file is
the page/capability layer. Source: reference tree `panel-integration-src`
+ identical `bot-panels-frontend/panel-web` (428 files, 166 pages,
count corrected by court cycle 7, C7-45-1; both trees byte-identical
until the owner names the reference tree);
`platform-local-stack/src/panel/web` is the older snapshot
(LAW-WEBPROJ-01). Normal mode real API; `?demo=1` fake and labelled.
Scope (LAW-NOSKIP-01): customer capability = web + matching bot together,
one truth (LAW-SYNC-01); operator infrastructure = management web +
backend, stated not-bound for customer bots; a bot's own panel checked
against that same bot only.

Customer pages: dashboard, my bots, bot page/tabs (overview, renew,
version/token, domain, income, AI), swap, versions, store+product
(14 products, search/filter), new bot (single/package), packages
(max_bots/RAM/CPU usage, renew, stop/resume auto-renew, remove bot,
move single bot into package), wallet (topup address+memo, history, CSV;
NO withdraw — wallet bot only, stated), purchases (search/filter/CSV),
API guide/tokens, advertise+campaign detail, promo+connect (max 2 member
bots), publisher+chat settings, ad reports (share link, CSV),
chats/tickets, login (console/management, telegram, link, password).
Domain list/add/verify/main/remove and token change are in BOTH web and
Creator bot (LAW-EDGE-03; the old "web only" line here was the mistake
LAW-NOSKIP-01 corrected 2026-12-31).

Operator pages (management only, LAW-NATS-03 subjects): servers
(LAW-SERVER-07), edges + edge inbox (LAW-EDGE-06), monitor status/
settings (LAW-SERVER-08), instances, instance upgrade, versions,
withdrawals, deposits, topups, catalog, package plans, purchases,
reports, platform bots, member bots/posters, tg accounts, access
(admins/audit/user notes), ads admin (campaigns/categories/group tiers/
member pool/pricing/publishers/settlements/verify/audit), agent pages,
baseprog + keys, finance ledger.

Rules/mistakes to correct (never gaps): single plan has term/grace/
slots/max_domains/full, NO CPU/RAM/bot-count (package only);
allowed_months/max_per_user/ads_required/total_cap/sale discount/
term_prices in UI without creator contract are inactive controls —
either wire the contract or remove the control, in the same work;
store merging local preview/mock plans and sample prices disagreeing
with backend = one-truth mistake (LAW-WEBPROJ-04); support/tickets/Nil
still local demo = labelled mistake until real API (LAW-WEBPROJ-07);
auto-renew toggle exists but execution is not real — UI must keep saying
so honestly until backend executes it, in web and Creator bot alike;
bot panel registry (15 products) labelled real/mock/contract/drawer,
pages proxied `/bots/:instance/` (LAW-WEBPROJ-02); news drawer
(LAW-DRAWER-01). Digits English only via `fa-IR-u-nu-latn`
(LAW-WEBPROJ-05); stale Persian-digit comments fixed in all 3 trees
2026-12-31.
