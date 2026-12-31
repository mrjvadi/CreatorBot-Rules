# Product bots court — platform coordination, each bot's laws, panel-vs-own-bot laws

Court date: 2026-12-31 (opened 2026-12-30). Read first: `SKILL.md` + `LAWS.md` here. Governing: LAW-MONEY-01
(subscription only, no intermediary; platform ads the only exception), LAW-PAY-01 (shared `kit/payments` +
`botpay`/wallet on TON, card-to-card only inside `botpay`, debit message), LAW-DIGITS-01 (English digits),
LAW-CACHE-01 (Dragonfly behind cache gateway from the start, no direct bot access, fail-closed money/quota), LAW-TENANT-01
(`instance_id` from credential, forced RLS, NATS only), LAW-BOTUI-01 (edit to navigate, new message for
durable results, amount-bearing confirmation, stale/forgeable callback = P0, fa/en), LAW-PANEL-01 (real
shadcn/ui, full pages, no refresh, single-line labels, spacious phone layout, management vs console
separate), LAW-CREATE-01,
LAW-SOURCE-01, LAW-DRAWER-01 (news in drawer: not judged/built/wired), LAW-SYNC-01 (one truth),
LAW-NOSKIP-01 (no gap: everything seen goes to court, which decides where it belongs/connects/is needed and
whether it is the bot or its settings; a platform capability exists in platform bots **and** web; a part in
one bot's panel is checked against that bot only; backend-to-backend: bot + platform laws together).

Bots judged (14): guardian, member, promo, uploader, vpn, channel-post, paid-subscription, giveaway,
shop-support, anonymous-chat (module, not standalone), ai-credit, digital-shop, downloader, music-bot. News:
drawer only. PVME (پی‌وی من) was added by owner order 2026-12-31 after the verdict, with its own 8 laws
below; it is not part of the 14-bot counts (98 laws, jury 144-24).

Evidence limits: all wiring evidence is local with fake/sample data. No live NATS bus, key registry, botpay,
Telegram, Postgres production, or server was touched; nothing was pushed. Green local tests prove the local
contract, never readiness to sell. **No bot here is sale-ready** until its correction orders close with live
evidence. Sources read, court composition, full panel page lists, test counts and jury dissent:
`bots-court-record.md` (Detail Files).

## Belonging decisions (LAW-NOSKIP-01) — applies to the 14 judged bots; PVME where its section says

1. **Platform capability = platform bots + platform web + product bot backend together**
   (catalog/price/plan, subscription/entitlement, wallet/botpay + debit message, free-tier ads status/slots,
   instance health, support/Nil scope, token/domain/package moves): Creator + web + product backend at once,
   one truth. Missing on one side is written wrong and corrected, never a "gap", never web-only/bot-only by
   silence.
2. **Inside one bot's own panel = that bot only.** A panel page of e.g. vpn is judged against vpn's Telegram
   behaviour and vpn's backend, not against guardian/uploader/etc. Panel law per bot is the panel paragraph
   of each bot below.
3. **Backend-to-backend exception.** Where a product bot connects to the platform (NATS subjects,
   entitlement, signed events, catalog seed, Nil log scope) or the platform connects to it, the bot's own
   laws and the platform laws govern together.
4. **Ads exception is narrow.** Platform ads (ads bot) may hold budget/fee/payout (LAW-MONEY-01 exception).
   Promo is the customer's own ad manager — it is not platform escrow and gains no intermediary right.
   Free-tier ad slots in any product bot belong to platform ads; the product bot only reports signed events
   and shows the slot, it never settles money itself.
5. **Anonymous inbox = module inside a host bot** (channel-post or shop-support), never standalone.
   Channel-post's duplicate inbox is one truth written twice: the module is the implementation, and the
   duplicate is removed in the work that installs it (C-ANON).
6. **Two money paths, both named.** Platform subscription: `botpay`/wallet on TON only. Customer's own
   in-bot sales (uploader, vpn, paid-subscription, shop-support, digital-shop, ai-credit packs,
   downloader/music plans): shared `kit/payments` only, direct to the bot owner, platform owner never
   intermediary. Card-to-card in `kit/payments` conflicts with LAW-PAY-01 ("only inside botpay"): referred
   to chief judge/owner — explicit customer-sales exception or card leaves kit. Until decided, no new card
   path anywhere.
7. **Cache in every bot from the beginning** (LAW-CACHE-01): Dragonfly via cache gateway, fail-closed
   money/quota/entitlement. Direct Redis (existing 5), no cache (new-a 5), local-only (parts of new-b) are
   written wrong, corrected via the gateway (C-CACHE).

## Common platform-coordination contract (every bot, no exception)

- **Identity:** per-instance credential is the only source of `instance_id`, never a submitted field;
  per-instance asymmetric key (Ed25519 existing; signed envelope 5-minute expiry new-b; NATS contract v1 +
  ACL new-a). Shared global HMAC secret forbidden (P0 where still in platform services; never reintroduce in
  bot wiring).
- **NATS only** between services; no direct cross-service DB. Subjects are allowlisted per bot (listed per
  bot); wildcard/dot injection and cross-instance publish are rejected; legacy `pay.*`, wallet money
  subjects, and other products' subjects are refused for bot roles.
- **Entitlement:** subscription state read from creator/botpay contract, short cache (60 s in existing
  wiring), fail-closed: nil/error/expired/other-instance = no paid access, never fail-open. The bot never
  writes balance.
- **Payments:** platform subscription via `botpay`/wallet TON; customer sales via shared `kit/payments`
  only; no per-bot payment fork; debit message with amount/reason/balance-after wherever money moves (web
  debit message still missing = C-DEBIT).
- **Catalog seed:** declarative, idempotent, fa/en; price is the owner's — `PriceSet=false` (existing 5,
  PVME), price 0 = owner sets in console (new-a 5), `NeedsRealPrice=true` + `Sellable=false` (new-b 4; PVME
  also `Sellable=false`). Sample price is never a sale price; cross-side disagreement (group B 6/4/6/5 vs
  2/1/2/1 TON) is corrected by the owner's real price entering all sides at once.
- **Nil/support:** scoped instance+product+page, token/key redacted; negative extraction tests (other
  instance, secret field, traversal, sensitive action without human approval) must refuse; no extraction
  through the support layer.
- **Panel:** entry from Creator/web console into that bot's own panel pages (registry); demo/mock pages
  labelled «نمایشی» / «سیم‌کشی لازم» until wired; a switched-off bot shows the reason, never a dead link; no
  invented destinations.
- **Telegram:** LAW-BOTUI-01 + English digits + fa/en in every bot.

## Common correction orders (each is an order, not a gap)

- **C-WIRE — wiring adapter exists but runtime does not call it.** Grep-verified: adapters exist for all 14
  judged bots (anonymous-chat: `wiring/`), almost nothing imports them outside tests (exceptions:
  downloader resolver, music-bot voice). Correction: startup constructs the adapter from the per-instance
  credential and calls validation/entitlement fail-closed before paid features. Not fixed in court:
  credential provisioning, live bus/key-registry and botpay transport are owner/server decisions; a fake
  import or hard-coded credential would be false compliance. Proof: startup refuses without credential;
  entitlement in request path; negative cross-instance test on live bus. Recorded here and in `LAWS.md`.
- **C-CACHE** — connect every bot to Dragonfly via cache gateway; remove direct Redis (existing) and add
  cache where absent (new-a); local caches (new-b) become gateway-backed or are explicitly per-instance
  non-money caches with TTL stated in the bot's law. Proof: no direct Redis connection string in bot config;
  gateway ACL negative test.
- **C-PRICE** — owner sets real price/plan/caps per bot; seed, web store, backend catalog and bot text
  change in one work. Until then `Sellable=false`/`PriceSet=false`/price 0 stays and the bot is not sold.
- **C-DEBIT** — debit message in web, same amount/reason/balance as wallet bot and Creator.
- **C-ANON** — one anonymous-inbox implementation (module) hosted by channel-post/shop-support; delete
  channel-post duplicate.
- **C-RLS** — forced RLS with `instance_id` in every bot's migrations (shop-support RLS commented out;
  paid-subscription and anonymous-chat still in-memory store) + two-tenant test on real Postgres. In-memory
  store in production = written wrong.
- **C-PANELDIST** — existing bots' product web `dist` not built (guardian/member/promo/vpn
  `cmd`+`internal/web` setup failed in wiring tests); new bots' panel pages are MOCK in the platform
  registry. Correction: build dist / wire registry pages to the bot's real backend, labels removed only with
  evidence. Phone visual proof still owed per LAW-PANEL-01.
- **C-SIGN** — until per-instance signing is live on the real bus, real-money ads settlement from any
  product bot's events is forbidden (ads exception does not waive attribution integrity).

Per-bot orders (C-UPBACKUP, C-VPNLIVE, C-VPNTEST, C-PAIDDISC, C-GIVELEGAL, C-SHOPENC, C-SHOPBASE, C-ANONREV,
C-DIGSUP, C-DOWNLEGAL, C-MUSICSTT, C-MUSICLIC) are stated with their bot.

## Existing product bots (bot-wiring-existing/products)

Shared `products/kit/platformwiring` (signed events, 60 s entitlement cache, seed `PriceSet=false`, scoped
Nil). Panel REAL, dist unbuilt (C-PANELDIST); direct Redis today (C-CACHE); live bus/registry/botpay not
connected (C-WIRE/C-SIGN).

## guardian — محافظ

Coordination: subjects `svc.v1.creator.catalog`, `svc.v1.ads.instance`, `svc.v1.member.check`; capabilities
join-wall, robot-check, ads-wall; signed events ad-view + ad-membership. Membership truth is read through
member check, exactly one place. Orders: C-WIRE, C-CACHE, C-PRICE, C-PANELDIST, C-SIGN; plus restore the
`backup.sh` path its red test expects or remove the test's false premise with chief-judge note, never
silently green. Owner questions open: limited admin visibility; robot-check expiry. Own laws
(LAW-BOT-GUARDIAN-01..06, admitted): 01 optional separate product, uploader unchanged without it; 02 signed
one-time user-bound ticket, key grants passage only, never identity or money; 03 pairing K1-K5 from own bot
list only; 04 membership checked in exactly one place, atomic switch of source; 05 robot check unforgeable
(forged «ربات نیستم» callback P0 closed, verified is permanent, code guessing capped, ticket is a durable
new message, double-tap = one delivery); 06 wiring per common contract, scoped Nil.

Panel: 11 pages [P28-P38] (list in record). Law: every lock/text/capability edited in panel is the same one
the Telegram gate enforces; panel «connected bot» list = pairing K1-K5 source; a panel change the bot does
not honour is written wrong on the bot side and corrected there.
Vote: admit 11-1.

## member — ممبر

Coordination: subjects `svc.v1.creator.catalog`, `svc.v1.member.check`, `svc.v1.member.link.create`;
capabilities membership-check, private-invite-links, attribution; signed events member-join + ad-membership.
Member is infrastructure for guardian/uploader/promo/giveaway membership walls: backend-to-backend exception
applies in full (member laws + platform laws + consumer bot's law). Entitlement fail-closed closes paid
features only; free membership check continues. Orders: C-WIRE, C-CACHE, C-PRICE, C-PANELDIST, C-SIGN (ads
settlement on member counts forbidden until signing is live). Own laws (LAW-BOT-MEMBER-01..06, admitted): 01
member/requested/absent/unknown, unknown never passes; 02 channel only while bot is admin, loss/recovery =
one message each; 03 answers only its own channels, pairing key required, never speaks in channels; 04 cache
TTLs, 20 calls/s class limit, 429 = unknown, counts kept 400 days; 05 HMAC pairing link, resolver fallback +
circuit breaker; 06 wiring, private-link attribution only for links the bot itself stored (group leak +
forged manual-link attribution P0 closed), rate cap on membership checks.

Panel: 8 pages [P39-P46] (list in record). No sales/finance section may be invented for member. Stats page
shows explicit off-state (Alert) when counting is off; channel list in panel = channels the bot will answer
for; admin loss shown in panel and Telegram with the same state.
Vote: admit 10-2.

## promo — تبلیغات مشتری

Coordination: subjects `svc.v1.creator.catalog`, `svc.v1.ads.instance`, `svc.v1.member.check`; capabilities
customer-ads, attribution-caps, reports; signed ad-view + ad-membership. Promo manages the **customer's
own** ads; it is not platform ads and holds no escrow (belonging decision 4). Platform slots come first in
its button order because the free/paid slot contract belongs to platform ads; attribution via member signed
join. Orders: C-WIRE, C-CACHE, C-PRICE, C-PANELDIST, C-SIGN; real-money customer ads forbidden until signed
attribution is live. Own laws (LAW-BOT-PROMO-01..06, admitted): 01 customer's own ad manager; 02 shared
schedule package, consumer pulls plan every 60 s, 7-day `valid_until`; 03 max 5 buttons after locks,
platform slots first; 04 named invite attribution via member, views not counted as joins; 05 optimistic
version conflict on edit, admins-only wizard (group management page, wizard step-skip, premium check on
foreign channel P0s closed); 06 wiring, banner jobs `SKIP LOCKED`, idempotent.

Panel: 17 pages [P47-P63] (list in record). Law: panel daily plan = the plan the consumer pulls; compose
preview = exact Telegram message/buttons (max 5, platform first); a campaign stopped in panel stops in bot.
Vote: admit 9-3.

## uploader — آپلودر

Coordination: subjects `svc.v1.creator.catalog`, `svc.v1.ads.instance`, `svc.v1.member.check`; capabilities
file-codes, guardian-gate, customer-sales-kit-payments; signed ad-view + ad-membership. Platform money out;
customer's own sales only via `kit/payments` (belonging decision 6, card text referred). Guardian pairing:
membership in exactly one place. Orders: C-WIRE, C-CACHE, C-PRICE, C-SIGN, C-UPBACKUP (below); second full
clean test run still owed, proof before sale. Own laws (LAW-BOT-UPLOADER-01..06, admitted): 01 one delivery
gate, security/money/guardian locks fail-closed, only the platform-ad sponsor slot may fail open in the
limited form (expired sponsor slot removed, no invalid settlement), no group delivery (forwarded-button
group delivery P0 closed); 02 forced RLS `instance_id`; 03 money per belonging decision 6; 04 AES-256-GCM
secrets, no `UPLOADER_ENCRYPTION_KEY` = no boot (guardian key never stored plain), code guessing capped,
secret never stays in chat; 05 guardian pairing one-place membership; 06 wiring, full user/money backup
still missing = C-UPBACKUP (build it or owner explicitly accepts restore limits in writing; silence is not
acceptance).

Panel: 27 pages [P1-P27] (count corrected 2026-12-31, was 29; list in record). Law: code/slot/link pages
mirror the one delivery gate; payments/wallet pages show kit/payments truth, never a second ledger; backup
page states exactly what restore does not bring back until C-UPBACKUP closes.
Vote: admit 11-1.

## vpn — فروش VPN

Coordination: subjects `svc.v1.creator.catalog`, `svc.v1.ads.instance`; capabilities panel-sales,
customer-sales-kit-payments, renewal; signed ad-view only. Customer sales via `kit/payments`; platform
subscription via botpay. Upstream panels are the customer's own infrastructure behind one driver — platform
never holds upstream credentials in backup or Nil scope. Orders: C-WIRE, C-CACHE, C-PRICE, C-PANELDIST,
C-SIGN, C-VPNLIVE, C-VPNTEST (below). Own laws (LAW-BOT-VPN-01..11, admitted): 01 clean-room only
(LAW-SOURCE-01); 02 own panels behind one driver, unhealthy panel never sold, new 3x-ui/Hiddify not sold
until live approval on owner's test panel = C-VPNLIVE (approved old panels may continue); 03 one payment =
at most one config, failure = full refund; 04 wallet never negative, audited admin money, own sales kit; 05
my-services renew/extra/location, reminders, grace removal; 06 backup restore empty-store only, allow-list
tables/columns (foreign table e.g. `api_tokens` rejects whole restore), one transaction, `instance_id` from
connection not file, panel credentials excluded and re-entered after restore; 07 wiring signed ads.view
only; 08 real customer panels: written TLS/http exception with certificate pinning, SSRF destination guard, subscription token hash+sealed, backup identifier allow-list, per-instance identity with no shared secret; 09 display host in configs and subscription, server-forced 127.0.0.1:1, never alone or auto-picked; 10 the phone subscription is always built by us, never the panel link or body raw, and a config gone from its panel is quarantined then deleted; 11 the customer name of a real line comes from its chosen real host, rename-only where connection fields are not certain, neutral name with owner warning where the name is not certain, never the panel name where a real host exists. Bot+sales test packages timed out at 600 s = C-VPNTEST (full clean run before sale).
### LAW-BOT-VPN-08 — پنل واقعی مشتری، استثنای TLS و http، SSRF، توکن اشتراک و هویت نمونه — Real customer panels, TLS/http exception, SSRF, subscription token and instance identity
- Keywords: استثنای TLS پنل مشتری، گواهی خودامضا، pin اثر انگشت، SSRF مقصد داخلی، توکن اشتراک hash sealed، هویت نمونه VPN | customer panel TLS exception, self-signed certificate pin, SSRF internal destination, subscription token hash sealed, VPN instance identity
- Scope: The VPN bot, its panel drivers, the public subscription page, and the shared `kit/outgoing` path it dials through.
- Rule (EN): A customer panel is reached over https with full certificate verification by default; a certificate error never falls back to insecure or http by itself. http and a self-signed certificate are two separate, explicit, per-panel choices of the instance owner, default off, never global, environmental or inherited from another panel, bound to that panel and host, cleared when the address changes, recorded in audit (who, when, which panel and host), shown as a permanent insecure badge in the panel list, and warned about in fa/en in direct mode as well as through the outgoing server. A self-signed certificate is pinned by SHA-256 leaf fingerprint on first use; a changed or expired certificate is refused until the owner re-accepts, and the exception never applies to another host; the subscription feed may use it only on the panel host or the owner-entered subscription host under the same pin, and a first-use fingerprint is captured only from the panel host itself. Turning the choice off restores full verification at once and clears the pin, so re-acceptance is toggling it on again; a pin that cannot be stored refuses the connection. The residual risk is written plainly: on http, or before the first pin, a man in the middle can read or forge the panel credential; a valid certificate is the right fix. Consent to http or insecure TLS is never consent to an internal destination: direct dials resolve once, refuse the whole connection if any answer is loopback, private, link-local, metadata, CGNAT, documentation, translation, multicast or unspecified, and dial only a validated address, so DNS rebinding is closed; the only exception is an explicit CIDR list set by the host alone, empty by default, loud in the log, never from a database or customer setting. Through the outgoing proxy the proxy refuses internal destinations. Redirects stay on the same host and port (default-port http to https upgrade excepted), never https to http, so a login form or API-key header is never replayed elsewhere. The public subscription token is 192 random bits, looked up by SHA-256 hash, shown only from a sealed copy bound to instance and service, rotated and revoked atomically, rate-limited with a uniform 404, and never in a backup; legacy plaintext is backfilled to hash and sealed and nulled, and the plaintext column is dropped once every instance reports zero plaintext rows. Backup export identifiers come only from the allow-list, enforced at query build, each identifier quoted. This bot's identity is its own instance credential from the host environment with forced RLS and the platform public key; no shared platform secret enters its code path under any name, proven by a self-testing source scan of the bot and its outgoing kit, and the bus is reached only through the shared plan-type kit with a per-instance NKey, and per-instance uniqueness of host credentials is a deployment check, not something the scan claims.
- Explanation: Real customer panels (3x-ui, Marzban and kin) often have self-signed certificates or plain http; closing them entirely breaks the customer, and accepting anything silently breaks the security law. The written exception with pinning, audit and warning is the middle the court approved; sale stays closed until the remaining P0 items (live panel approval C-VPNLIVE, panel dist, full clean test run C-VPNTEST) close.
- Exception: Only as written in this law, with court approver (VPN court 2026-12-31, conditional approval of all 5 items), compensating controls above, and review when a panel address or certificate changes or at the next VPN court, whichever comes first.
- Test: Negative tests for self-signed refused by default, first-use pin reported, changed certificate refused, redirect to another host and https-to-http refused, internal and mixed-DNS destinations refused with a distinct error, host CIDR exception explicit and malformed fails closed, token hash lookup with sealed display and legacy migration to zero plaintext, backup identifiers outside the allow-list refused, and the shared-secret scan catching a planted violation.

### LAW-BOT-VPN-09 — هاست نمایشی در کانفیگ و ساب — Display host in configs and subscription
- Keywords: هاست نمایشی، هاست دمو، کانفیگ نمایشی، رفرش ساب، VLESS لوکال | display host, demo host, display config, subscription refresh, local VLESS
- Scope: The VPN bot, its hosts section, customer configs, subscription feed, subscription page, bot messages, Mini App and Clash output.
- Rule (EN): A display host is created only by an explicit owner action in the hosts section. The server forces its address to 127.0.0.1 and port to 1 and clears every other connection field, whatever the panel or API sent; a display host can never be edited into a real host, nor a real host into a display one. Its line is a VLESS link with a fixed made-up id that carries no customer credential and is accepted by no inbound, so no real traffic passes through it. The name says plainly that it is display-only and may carry account variables, expanded from the account truth at each fetch, so refreshing the subscription shows current values with English digits. A display host is served beside real lines in the bot message, the subscription page config list, the subscription feed and Clash alike; it is never the only line, never replaces a real line, and never joins a Clash automatic group. Switching it off or deleting it removes it from the next refresh of every output. The owner is warned at creation that anyone holding the subscription link can read the values in its name.
- Explanation: The owner puts demo hosts in the hosts section and they were visible only in the web preview, never in the customer's configs, because a host only rewrote a real panel line and display lines were filtered out of the config list. This law makes the display host a line of its own in every config output while keeping it unable to connect.
- Exception: None. Court: VPN court 2026-12-31, conditional approval 10-2; the owner's direction that several display hosts may exist stands, each with its own id.
- Test: A display host appears beside the real line in configs, feed, page and Clash and not in the automatic group; a tampered save with a real address or port is forced back to 127.0.0.1:1; type conversion is refused; with no real line it is not served; changing used volume or expiry changes its name on the next fetch; no real credential appears in its link.

### LAW-BOT-VPN-10 — ساب گوشی ساخته ما و حذف کانفیگ غایب از پنل — The phone subscription is ours, and a config gone from its panel is deleted
- Keywords: ساب گوشی، لینک خام پنل، بدنه خام پنل، کانفیگ دیگر در پنل نیست، حذف کانفیگ غایب | phone subscription, raw panel link, raw panel body, gone from the panel, delete missing config
- Scope: The VPN bot, its subscription page and feed, bot and Mini App delivery, Clash output, panel config sync and the configs section of the admin panel.
- Rule (EN): What a customer receives is always built by this bot: the composed sub list first, then the account lines with our hosts and display lines applied, then our own filtered list of the account lines with the replacement address. The panel's own subscription link is internal only and is never handed to a customer, on a card, in a QR code or as a last resort; without our page domain the customer gets the configs themselves. The panel's subscription body and its ready Clash profile are never passed through as they came: the feed and the Clash profile are built from our final lines, and a failure to read our hosts, sub or panel record fails closed with a temporary error, never by serving the panel raw. A config a panel no longer lists is quarantined at the first complete sync that misses it (out of sale and out of subs, shown as gone from the panel) and deleted at the second consecutive complete sync that still misses it, in the same transaction, with its hosts, sub items and service links cascading; an empty or incomplete inventory marks and deletes nothing, and deleting a config never deletes a customer account, so a serving customer keeps connecting from our built list.
- Explanation: On the phone the owner saw the panel's own list instead of the sub, hosts and display lines he had put in, because every fallback handed over the panel link or passed its body through; and a config deleted in its panel stayed forever with a "gone from the panel" label because sync only marked it. This law closes both fallbacks and makes the label a temporary quarantine before deletion, guarded so one bad panel answer cannot empty the shop or cut a customer.
- Exception: None. Court: VPN court 2026-12-31, approval 12-0 with the guards written in the rule.
- Test: In every combination of composed sub, hosts, display host and none, with and without our page domain, and with a healthy, broken or Clash-answering panel, no customer output carries the panel subscription link or its raw body; a config missing from two consecutive complete syncs is deleted with its hosts and sub items, an empty or incomplete sync deletes and marks nothing, and a serving customer still receives our built list afterwards.

### LAW-BOT-VPN-11 — نام مشتری خط واقعی — The customer name of a real line
- Keywords: نام سرویس، تغییر نام هاست، اسم پنل، نام خنثی، rename-only | service name, host rename, panel name, neutral name, rename only
- Scope: The VPN bot, its hosts and subs sections, customer configs, subscription feed and page, bot and Mini App delivery, and Clash output.
- Rule (EN): A real line's customer name comes from its chosen, enabled real host and is the same in the configs, the subscription and Clash; a display host beside a real line never replaces that line's name. Where a real host exists but applying its connection fields is not certain, including a line that cannot be tied to one inbound and an opaque line (wireguard, wg, socks, socks5, ssr), only the name changes (rename-only: fragment, VMess ps, or validated SSR remarks) and no connection field is guessed or changed; server variables never leak the panel's name or address into that name. If the name itself is not certain, because the possible inbounds disagree or one of them has no real host, the panel's name is dropped for a neutral name and the owner is warned to fix the inbound details, without cutting the real line. A sub item without a host and a service without an enabled real host are knowingly the panel's line with the panel's name, and the UI says so plainly; another host's name never stands on them. The serving fallback follows this same law and never hands the customer the panel's raw name or body; a failure to read the hosts fails closed, never a silent fallback to the panel.
- Explanation: The owner renamed a service's host and the display hosts were right, but the real line still carried the panel's name in the output, because unbound lines, opaque lines and the serving fallback kept the panel line as it came. This law makes the owner's name the one truth of the real line while refusing to guess connection fields.
- Exception: None. Court: VPN court 2026-12-31, paths 2, 3 and 4 approved 12-0, paths 1 and 5 not defects in themselves with UI transparency required 10-2.
- Test: Every path with URI, VMess, SS and opaque lines, tied and untied inbounds, agreeing and disagreeing host names, a disabled or status-bound host, the serving fallback, and a Persian name carrying # and a newline; in rename-only the line before and after differs only in its name, the panel's name appears in no output, and Clash names stay unique by numbering, never by restoring the panel's name.

Panel: 26 pages [P64-P89] (list in record). Law: upstream panel health in panel = sellable state in Telegram
(unhealthy = not sold, both sides same minute); plan price in panel = price in bot = kit/payments charge;
restore page states credential exclusion before the destructive confirm.
Vote: admit 10-2.

## New bots group A (bot-wiring-new-a, shared local kit)

Shared kit `platform/kit` (payments, NATS v1 + negative ACL, seed price 0, panel auth HMAC, scoped Nil). No
cache (C-CACHE all 5); panel MOCK (C-PANELDIST); each main must call `ValidateStartup` (C-WIRE).

## channel-post — مدیریت کانال

Coordination: subjects `channelpost.channel.connected`, `channelpost.post.published`, `botpay.plan.get`,
`ads.bot_status_check`; seed tiers free (ads on free) / pro / business, price 0. Paid customer takes caps
from botpay entitlement tier, never local stored plan (prior P0 closed). Ads only via
`ads.bot_status_check`, no free label forgery. Envelope versioned for post.published. Orders: C-WIRE,
C-CACHE, C-PRICE, C-PANELDIST, C-ANON. Own laws (LAW-BOT-CHANNELPOST-01..06, admitted): 01 subscription/
free-ads, no intermediary; 02 entitlement caps fail-closed to free; 03 publishing integrity, per-destination
idempotent, classified errors; 04 schedule/recurrence/auto-delete, 6-hour missed window; 05 channel health,
per-action admins, honest stats; 06 forced RLS, panel fail-closed, subject allowlist, duplicate anonymous
inbox = C-ANON (module replaces it).

Panel: 8 pages [Q1-Q8] (list in record). Law: compose preview = published message; queue page = real
schedule incl. missed-window state; inbox page shows no sender identity ever (module law binds host panel
too).
Vote: admit 11-1.

## paid-subscription — اشتراک کانال خصوصی

Coordination: subjects `paidsub.subscription.activated`, `paidsub.subscription.expired`,
`kit.payments.open`, `botpay.plan.get`; tiers free/pro/business price 0. Money direct to channel owner via
kit/payments only; intermediary/commission design abolished in doc and refused in seed. Orders: C-WIRE,
C-CACHE, C-PRICE, C-PANELDIST, C-RLS, C-PAIDDISC (below). Own laws (LAW-BOT-PAIDSUB-01..07, admitted): 01
money direct to owner, sales fail-closed; 02 member-list Bot API limitation disclosed fa/en everywhere sold
— seed + README done, console/store text still must carry it = C-PAIDDISC (web side, same work as price); 03
invite link bound to buyer, one-time, 30 min; 04 lifecycle trial/reminders/grace/renewal/late-payment
refund; 05 channel health gate; 06 tier caps, capacity, owner discounts; 07 tenant/panel/store/subjects,
in-memory store = C-RLS.

Panel: 6 pages [Q9-Q14] (list in record), Bot API limitation shown with Alert, same words as Telegram sale
text. Law: plan price/discount in panel = charge in bot; subscriber expiry in panel = kick/grace state in
bot; no panel action promises a member list the Bot API cannot give.
Vote: admit 10-2.

## giveaway — قرعه‌کشی دعوت

Coordination: subjects `giveaway.campaign.published`, `giveaway.campaign.drawn`, `kit.payments.open`,
`kit.membership.check`; tiers free/pro/business price 0. Membership wall via kit/member check fail-closed;
prize money never touches platform (organizer's own); legal responsibility disclosure in seed fa/en. Orders:
C-WIRE, C-CACHE, C-PRICE, C-PANELDIST, C-GIVELEGAL (below). Own laws (LAW-BOT-GIVEAWAY-01..08, admitted): 01
free entry, organizer prize, legal disclosure, legal review of draw in owner's market still owed =
C-GIVELEGAL (no networked demo/sale before it); 02 rules lock after publish; 03 membership wall fail-closed;
04 invite points 72-hour final, 168-hour revoke; 05 commit-reveal auditable draw; 06 claim 72 hours,
alternates; 07 anti-fraud review queue; 08 caps, fail-closed entry (no `GIVEAWAY_DEMO=1` + no secrets =
explicit exit 1, webhook secret token, panel token from env), forced-RLS schema, signed callbacks.

Panel: 7 pages [Q15-Q21] (list in record). Law: locked rules in panel = rules shown at entry; audit bundle
proves the exact draw Telegram announced; flag review in panel changes entry state in bot, never silently.
Vote: admit 11-1.

## shop-support — فروشگاه و پشتیبانی

Coordination: subjects `shop.order.created`, `shop.order.paid`, `shop.ticket.opened`, `kit.payments.open`,
`botpay.plan.get`; tiers free/pro/business price 0. Order money direct to seller via kit/payments; Nil
scoped to shop instance+ticket context. Orders: C-WIRE, C-CACHE, C-PRICE, C-PANELDIST, C-RLS, C-SHOPENC,
C-SHOPBASE (below). Own laws (LAW-BOT-SHOPSUPPORT-01..07, admitted): 01 order money direct to seller, no
held/escrow state; 02 order idempotency, price from DB, never callback; 03 digital stock once, manual
delivery, stock encryption still owed = C-SHOPENC; 04 channel import only with ownership + approval, no
invented price; 05 support ticket lifecycle; 06 Stars digital gate closed by default until owner decides
(court proposal: only with seller's own Stars account; proposal, not owner law); 07 caps from backend plan,
RLS commented out = C-RLS, whether this local build becomes the official shop base is the owner's decision =
C-SHOPBASE (decide, then one shop truth; two shop codebases selling = written wrong).

Panel: 8 pages [Q42-Q49] (list in record). Law: product price in panel = DB price charged in bot; ticket
state in panel = state user sees in Telegram; voice invoice never issued from unconfirmed transcription.
Vote: admit 9-3.

## anonymous-chat — صندوق پیام ناشناس (module only)

Coordination: subjects `anoninbox.message.received`, `anoninbox.report.filed`, `kit.payments.open`,
`botpay.plan.get`; seed kind=module, hosts channel-post + shop-support; `ValidateStartup` refuses
standalone/wrong host. Entitlement belongs to the host bot's instance; Nil scope is the host's, and
events/panel carry no text and no sender identity. It has no own catalog sale, no own panel domain. Orders:
C-WIRE, C-CACHE, C-PANELDIST, C-ANON, C-RLS, C-ANONREV (below). Own laws (LAW-BOT-ANONCHAT-01..07,
admitted): 01 module only, standalone forbidden, real install inside chosen host still owed = C-ANON; 02
sender identity never leaks (HMAC only); 03 text-only filtered fresh relay; 04 personal link
expiry/rotation, hash only stored; 05 silent block, report snapshot encrypted 30 days, retention caps,
heavy-report reviewer must be named by owner = C-ANONREV; 06 quota/rate limit, ads never inside
conversation; 07 panel slice + events carry no text/identity, production store = C-RLS.

Panel: 5 pages [Q37-Q41] **inside the host's panel** (list in record), judged against the host bot's
Telegram inbox only. Law: panel never stores/shows message text beyond the encrypted report snapshot rule;
block in panel = silent block in bot; link rotation in panel kills old link in bot at once.
Vote: admit 10-2.

## New bots group B (bot-wiring-new-b)

Per-bot `internal/wiring`: signed envelope 5-minute expiry, scoped Nil, seed `NeedsRealPrice=true`,
`Sellable=false`. Panel MOCK (C-PANELDIST); live backend/provider not connected (C-WIRE).

## ai-credit — هوش مصنوعی اعتباری

Coordination: BotKind `ai_credit`; provider key central ai-gateway only, never in customer container;
entitlement botpay fail-closed before provider call; catalog ai-free/ai-single/ai-bulk `Sellable=false`.
Production guard: outside explicit demo, mock binary does not boot; production refused until real central
gateway + botpay + Postgres ledger connected. Orders: C-WIRE, C-CACHE, C-PRICE, C-PANELDIST, C-RLS. Own laws
(LAW-BOT-AICREDIT-01..08, admitted): 01 credit is not money, pack sale disabled; 02 three tiers never
convertible, free = light only; 03 reserve-before-call, idempotent settle/refund, 90-day expiry, persistent
local ledger (atomic JSON snapshot 0600, restart keeps balance/idempotency/exact-lot refund, corrupt
snapshot fail-closed) — local contract, production = Postgres conditional debit + RLS (C-RLS form); 04 caps
before spend; 05 central provider key, production guard; 06 per-user cache (gateway form = C-CACHE), content
filter, edit/new-message contract, ad label removed from free user text fa/en; 07 panel bound to instance;
08 wiring signed envelope, scoped Nil, seed unsellable.

Panel: 5 pages [Q22-Q26] (list in record). Law: ledger page = exact lots the bot reserves/settles; manual
grant in panel appears in bot balance with reason; kill switch in panel stops provider calls in bot
immediately.
Vote: admit 11-1.

## digital-shop — فروشگاه کالای دیجیتال

Coordination: BotKind `digital_shop`; seed catalog off, `PriceVerified=false`; supplier interface
fail-closed when unconnected (no fake supplier); panel sample on 127.0.0.1 only. Orders: C-WIRE, C-CACHE,
C-PRICE, C-PANELDIST, C-DIGSUP (below). Own laws (LAW-BOT-DIGITALSHOP-01..08, admitted): 01 buyer pays owner
directly, no escrow/commission; 02 placeholder price not sellable (NeedsPrice SKU: not in sellable catalog,
no quote, no order); 03 quote locks price 90 seconds; 04 delivery only after confirmed payment, idempotent;
05 refund first, then close: refund error = `manual_review` + retryable `RetryRefund`, never closed
`failed_refunded` (exactly-once); 06 delivery secret shown once, masked; 07 caps + supplier boundary
fail-closed, real supplier (Stars/premium at least) + small-amount live test + Telegram rules check =
C-DIGSUP, virtual-number decision owner's; 08 wiring/panel/Nil, English digits in titles/money fa.

Panel: 4 pages [Q33-Q36] (list in record). Law: SKU off/unverified in panel = unquotable in bot; order
detail shows the 90-second locked price the buyer saw; delivery secret never re-shown in panel after once.
Vote: admit 12-0.

## downloader — دانلودر

Coordination: BotKind `downloader`; resolver is central over NATS per-instance
(`internal/resolver/central.go` imports wiring; sends source+shortcode only, instance mismatch refused),
daily cap central, `Disabled` default: `ErrLegalNotApproved` fail-closed until owner accepts legal risk in
writing; seed Pro/VIP sample `Sellable=false`. Orders: C-WIRE, C-CACHE, C-PRICE, C-PANELDIST, C-DOWNLEGAL
(below). Own laws (LAW-BOT-DOWNLOADER-01..08, admitted): 01 public links only, user URL never fetched
directly, SSRF guard; 02 legal gate: resolver disabled until owner accepts Instagram/copyright risk =
C-DOWNLEGAL (explicit informed owner decision; no resolver connected before it); 03 quota
reserve/commit/release, cache half; 04 priority queue, in-flight dedupe; 05 two-layer cache (gateway form =
C-CACHE), takedown clears both layers; 06 in-bot subscription via kit/botpay, free ads mandatory; 07
delivery/UX contract, English digits everywhere (Persian digit conversion removed); 08 wiring/panel/events,
seed unsellable.

Panel: 6 pages [Q27-Q32] (list in record). Law: quota in panel = quota enforced in bot
(reserve/commit/release visible); takedown in panel clears both cache layers and the bot stops delivering;
free-gate state in panel = ads gate user meets in bot.
Vote: admit 9-3.

## music-bot — موسیقی

Coordination: BotKind `music_bot`; voice search central TinyASR over NATS per-instance
(`internal/voice/stt_central.go` imports wiring), default unconnected fail-closed, no Whisper/model in
customer container; sale connection forbidden until baseprog auth/quota P0s close = C-MUSICSTT. No
PlanSource/Central/Store = fail-closed. Seed free/pro/business `Sellable=false`. Orders: C-WIRE, C-CACHE,
C-PRICE, C-PANELDIST, C-MUSICSTT, C-MUSICLIC. Own laws (LAW-BOT-MUSICBOT-01..08, admitted): 01 central +
private archives, private isolated, private wins ties; 02 provenance gate source/licence/reviewer/status,
central ingest = pending_review invisible, approve only with complete provenance, withdraw in one place,
sample seed sample-only never published, real central source/licence + pre-publish reviewer = C-MUSICLIC; 03
plan quotas/quality/private caps fail-closed, quality above plan never delivered, empty list never panics;
04 delivery token one-time user-bound, file_id per instance; 05 voice search central TinyASR only
(C-MUSICSTT); 06 viral feature set + per-instance RLS tables; 07 panel locked to instance: expiring
per-instance token all routes (none/expired = 401), CSRF on POST (none = 403), demo only `MUSIC_DEMO=1` on
127.0.0.1:8080, production refused; 08 wiring, kit/payments only, seed unsellable.

Panel: 7 pages [Q49-Q55] (list in record). Central archive page belongs to platform management, not the
customer's bot panel; customer sees only approved central results in bot. Law: private archive page =
exactly what that instance's users can find; quality cap in panel = delivered quality in bot; STT off in
panel = voice button honestly off in bot, never fake transcription.
Vote: admit 10-2.

## pvme — پی‌وی من

Owner order 2026-12-31: two-way private relay bot (PV me) for a restricted account / channel ads and sales
contact; research first, Mini App WebView Open button inside chat like Telegram chat. No jury vote recorded;
admitted by owner order. Coordination: subjects `svc.v1.pvme.relay`, `kit.payments.open`, `botpay.plan.get`;
capabilities relay, owner-console, mini-app, labels, search; entitlement from credential, instance_id never
from submitted field; subscription only via kit/payments + botpay, owner never money intermediary; seed
Sellable=false, PriceSet=false. Orders: C-CACHE, C-PRICE, C-RLS, C-SIGN, C-WIRE. Own laws
(LAW-BOT-PVME-01..08, admitted by owner order): 01 two-way private relay, customer sees only own chat and
owner sees all chats with user context and history; 02 owner reply routing only by stored message mapping,
forged or stale reply never routes to another customer; 03 Mini App owner console like Telegram chat opened
by Open/web_app button, initData HMAC validated on server, initDataUnsafe never trusted, session bound to
validated user; 04 ban, mute, labels, notes, pin, unread, search and history exist in bot and Mini App
together, one truth; 05 anti-flood and abuse limits fail-closed, banned or blocked user receives nothing and
is marked unreachable; 06 edit, delete, reaction and media sync through the same mapping, no customer
identity or text leaks to another customer; 07 fa/en texts, English digits, beginner-safe, navigation edits
same message; 08 platform wiring, everything shared comes from the shared platform files (kit, kit/payments,
botpay/wallet, webkit, cache gateway, daftar, wiring), if a shared file is missing build it once shared for
the whole platform and all bots, only the PVME-specific part lives in this bot, never own copies or
duplicated code for any shared capability (LAW-BOTADMIN-01, LAW-PAY-01), cache gateway and tenant isolation
at live wiring, seed unsellable until owner price.

Panel: 5 pages [Q56-Q60] (list in record), judged against this bot's Telegram relay only. Law: Mini App
thread is the same truth as bot relay; reply in Mini App reaches the same customer; ban in Mini App stops
bot relay at once; customer Mini App view, if opened, shows only own chat.

## Court verdict (14 judged bots; PVME by owner order, above)

- **Chief judge:** the 98 per-bot laws (guardian 6, member 6, promo 6, uploader 6, vpn 7, channel-post 6,
  paid-subscription 7, giveaway 8, shop-support 7, anonymous-chat 7, ai-credit 8, digital-shop 8, downloader
  8, music-bot 8) are admitted from draft to approved, with the common and per-bot correction orders above.
  No item is a "gap": each missing side is written wrong, has an owner (platform/bot/owner decision), a
  correction and a proof.
- **Backend judge:** coordination contract sound; sale forbidden for every bot until its C-WIRE/C-PRICE and
  bot-specific orders close with live evidence. Backend-to-backend: platform laws + bot laws together
  (member and ads consumers especially).
- **Frontend judge:** panel structure per bot approved (registry, no invented destinations, demo/wiring
  labels, shadcn components installed and build green in panel copy); MOCK pages and unbuilt dist are
  correction orders, not sale readiness; phone visual proof still owed per LAW-PANEL-01.
- **Bot judge:** Telegram behaviour per bot approved under LAW-BOTUI-01/DIGITS-01; forgeable/stale callback
  P0s found in existing bots are closed with tests; new bots' entry points fail closed.
- **Jury:** per-bot votes above; aggregate admit 144-24 of 168 (14 x 12), dissent recorded in
  `bots-court-record.md`, none erased.
- **Not fixed in code, with reason:** live wiring/cache/prices/suppliers/legal gates need owner decisions,
  credentials, server and real providers — faking them locally would violate LAW-NOSKIP-01. Nothing pushed;
  news bot untouched in the drawer. The card-in-kit conflict (belonging decision 6) is referred to the chief
  judge/owner, not silently kept.

## Detail Files

- `bots-court-record.md` — sources actually read, evidence limits, court composition, shared wiring by
  group, each bot's full panel page list, test counts, jury dissent and judge replies, and the verdict parts the main file
  does not carry. Open with `muse.read` when checking evidence, panel pages, or a dissent for any bot above; the laws
  and orders themselves are in this file.
