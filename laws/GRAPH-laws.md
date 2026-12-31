# قانون‌ها — جزئیات گراف مرکزی

318 قانون (517 گره، 5258 یال). متن معتبر هر قانون در LAWS*.md است.

| قانون | عنوان | وضعیت |
|---|---|---|
| LAW-ADS-01 | LAW-GROWTH-01, LAW-MONEY-01, LAW-PAY-01 | draft |
| LAW-ADS-LINK-01 | One shared campaign link, attribution by signed click intent | draft |
| LAW-ADS-REG-01 | Queued cycle part 3: per-instance ads key registry and signed settlement | approved |
| LAW-AGENT-01 | container quota/isolation) is absorbed here | draft |
| LAW-AGENT-REG-01 | Hard agent registration | registered |
| LAW-API-01 | LAW-SYNC-01 and LAW-WEBPROJ-02 — Shared contract wired to every handler, CSP enforced, closed proxy destinatio | approved |
| LAW-BACKUP-01 | Backup and restore for every bot and service | registered |
| LAW-BACKUP-02 | Expiry backup and automatic restore on renewal | registered |
| LAW-BASEPROG-01 | baseprog is shared by all the owner's projects, under the same contract | approved |
| LAW-BOT-ADS-01 | advertiser/publisher sides, hub-only approval | draft |
| LAW-BOT-ADS-02 | LAW-SIGN-01, LAW-MONEY-01 | draft |
| LAW-BOT-ADS-03 | pay-per-member price×category×retention, free owner share | draft |
| LAW-BOT-ADS-04 | daily settlement earned-minus-paid, crash-safe | draft |
| LAW-BOT-ADS-05 | slots free/paid, signed answer, forgery gap (real money forbidden until per-instance signing | draft |
| LAW-BOT-ADS-06 | trust score, held settlement, operator-only | draft |
| LAW-BOT-ADS-07 | view campaigns price per 100, anti-forgery rules in LAWS-ADS.md | draft |
| LAW-BOT-AICREDIT-01 | credit is not money, pack sale disabled | admitted |
| LAW-BOT-AICREDIT-02 | three tiers never convertible, free = light only | admitted |
| LAW-BOT-AICREDIT-03 | reserve-before-call, idempotent settle/refund, 90-day expiry, persistent local ledger (atomic JSON snapshot 06 | admitted |
| LAW-BOT-AICREDIT-04 | caps before spend | admitted |
| LAW-BOT-AICREDIT-05 | central provider key, production guard | admitted |
| LAW-BOT-AICREDIT-06 | per-user cache (gateway form = C-CACHE), content filter, edit/new-message contract, ad label removed from free | admitted |
| LAW-BOT-AICREDIT-07 | panel bound to instance | admitted |
| LAW-BOT-AICREDIT-08 | wiring signed envelope, scoped Nil, seed unsellable | admitted |
| LAW-BOT-ANONCHAT-01 | module only, standalone forbidden, real install inside chosen host still owed = C-ANON | admitted |
| LAW-BOT-ANONCHAT-02 | sender identity never leaks (HMAC only | admitted |
| LAW-BOT-ANONCHAT-03 | text-only filtered fresh relay | admitted |
| LAW-BOT-ANONCHAT-04 | personal link expiry/rotation, hash only stored | admitted |
| LAW-BOT-ANONCHAT-05 | silent block, report snapshot encrypted 30 days, retention caps, heavy-report reviewer must be named by owner  | admitted |
| LAW-BOT-ANONCHAT-06 | quota/rate limit, ads never inside conversation | admitted |
| LAW-BOT-ANONCHAT-07 | panel slice + events carry no text/identity, production store = C-RLS | admitted |
| LAW-BOT-CHANNELPOST-01 | subscription/ free-ads, no intermediary | admitted |
| LAW-BOT-CHANNELPOST-02 | entitlement caps fail-closed to free | admitted |
| LAW-BOT-CHANNELPOST-03 | publishing integrity, per-destination idempotent, classified errors | admitted |
| LAW-BOT-CHANNELPOST-04 | schedule/recurrence/auto-delete, 6-hour missed window | admitted |
| LAW-BOT-CHANNELPOST-05 | channel health, per-action admins, honest stats | admitted |
| LAW-BOT-CHANNELPOST-06 | forced RLS, panel fail-closed, subject allowlist, duplicate anonymous inbox = C-ANON (module replaces it | admitted |
| LAW-BOT-CREATOR-01 | rented products chain Product→Version→Plan→Purchase→Subscription→Instance→Placement | draft |
| LAW-BOT-CREATOR-02 | plan price never edited in place (DB trigger | draft |
| LAW-BOT-CREATOR-03 | two-phase hold→provision→capture, deterministic saga keys | draft |
| LAW-BOT-CREATOR-04 | subscription lifecycle renew/cancel/resume/grace, notices 7/3/1 | draft |
| LAW-BOT-CREATOR-05 | creation per LAW-CREATE-01, one bot = one live instance, progress % gap | draft |
| LAW-BOT-CREATOR-06 | one-time panel entry, sealed token, token message deleted | draft |
| LAW-BOT-CREATOR-07 | packages/switches listed, web multi-month/discount + domain bot-side gaps | draft |
| LAW-BOT-DIGITALSHOP-01 | buyer pays owner directly, no escrow/commission | admitted |
| LAW-BOT-DIGITALSHOP-02 | placeholder price not sellable (NeedsPrice SKU: not in sellable catalog, no quote, no order | admitted |
| LAW-BOT-DIGITALSHOP-03 | quote locks price 90 seconds | admitted |
| LAW-BOT-DIGITALSHOP-04 | delivery only after confirmed payment, idempotent | admitted |
| LAW-BOT-DIGITALSHOP-05 | refund first, then close: refund error = `manual_review` + retryable `RetryRefund`, never closed `failed_refun | admitted |
| LAW-BOT-DIGITALSHOP-06 | delivery secret shown once, masked | admitted |
| LAW-BOT-DIGITALSHOP-07 | caps + supplier boundary fail-closed, real supplier (Stars/premium at least) + small-amount live test + Telegr | admitted |
| LAW-BOT-DIGITALSHOP-08 | wiring/panel/Nil, English digits in titles/money fa | admitted |
| LAW-BOT-DOWNLOADER-01 | public links only, user URL never fetched directly, SSRF guard | admitted |
| LAW-BOT-DOWNLOADER-02 | legal gate: resolver disabled until owner accepts Instagram/copyright risk = C-DOWNLEGAL (explicit informed ow | admitted |
| LAW-BOT-DOWNLOADER-03 | quota reserve/commit/release, cache half | admitted |
| LAW-BOT-DOWNLOADER-04 | priority queue, in-flight dedupe | admitted |
| LAW-BOT-DOWNLOADER-05 | two-layer cache (gateway form = C-CACHE), takedown clears both layers | admitted |
| LAW-BOT-DOWNLOADER-06 | in-bot subscription via kit/botpay, free ads mandatory | admitted |
| LAW-BOT-DOWNLOADER-07 | delivery/UX contract, English digits everywhere (Persian digit conversion removed | admitted |
| LAW-BOT-DOWNLOADER-08 | wiring/panel/events, seed unsellable | admitted |
| LAW-BOT-GIVEAWAY-01 | free entry, organizer prize, legal disclosure, legal review of draw in owner's market still owed = C-GIVELEGAL | admitted |
| LAW-BOT-GIVEAWAY-02 | rules lock after publish | admitted |
| LAW-BOT-GIVEAWAY-03 | membership wall fail-closed | admitted |
| LAW-BOT-GIVEAWAY-04 | invite points 72-hour final, 168-hour revoke | admitted |
| LAW-BOT-GIVEAWAY-05 | commit-reveal auditable draw | admitted |
| LAW-BOT-GIVEAWAY-06 | claim 72 hours, alternates | admitted |
| LAW-BOT-GIVEAWAY-07 | anti-fraud review queue | admitted |
| LAW-BOT-GIVEAWAY-08 | caps, fail-closed entry (no `GIVEAWAY_DEMO=1` + no secrets = explicit exit 1, webhook secret token, panel toke | admitted |
| LAW-BOT-GUARDIAN-01 | optional separate product, uploader unchanged without it | admitted |
| LAW-BOT-GUARDIAN-02 | signed one-time user-bound ticket, key grants passage only, never identity or money | admitted |
| LAW-BOT-GUARDIAN-03 | pairing K1-K5 from own bot list only | admitted |
| LAW-BOT-GUARDIAN-04 | membership checked in exactly one place, atomic switch of source | admitted |
| LAW-BOT-GUARDIAN-05 | robot check unforgeable (forged «ربات نیستم» callback P0 closed, verified is permanent, code guessing capped,  | admitted |
| LAW-BOT-GUARDIAN-06 | wiring per common contract, scoped Nil | admitted |
| LAW-BOT-MEMBER-01 | LAW-BOT-MEMBER-02, LAW-BOT-MEMBER-06 | admitted |
| LAW-BOT-MEMBER-02 | LAW-BOT-MEMBER-06 | admitted |
| LAW-BOT-MEMBER-03 | answers only its own channels, pairing key required, never speaks in channels | admitted |
| LAW-BOT-MEMBER-04 | cache TTLs, 20 calls/s class limit, 429 = unknown, counts kept 400 days | admitted |
| LAW-BOT-MEMBER-05 | HMAC pairing link, resolver fallback + circuit breaker | admitted |
| LAW-BOT-MEMBER-06 | wiring, private-link attribution only for links the bot itself stored (group leak + forged manual-link attribu | admitted |
| LAW-BOT-MUSICBOT-01 | central + private archives, private isolated, private wins ties | admitted |
| LAW-BOT-MUSICBOT-02 | provenance gate source/licence/reviewer/status, central ingest = pending_review invisible, approve only with c | admitted |
| LAW-BOT-MUSICBOT-03 | plan quotas/quality/private caps fail-closed, quality above plan never delivered, empty list never panics | admitted |
| LAW-BOT-MUSICBOT-04 | delivery token one-time user-bound, file_id per instance | admitted |
| LAW-BOT-MUSICBOT-05 | voice search central TinyASR only (C-MUSICSTT | admitted |
| LAW-BOT-MUSICBOT-06 | viral feature set + per-instance RLS tables | admitted |
| LAW-BOT-MUSICBOT-07 | panel locked to instance: expiring per-instance token all routes (none/expired = 401), CSRF on POST (none = 40 | admitted |
| LAW-BOT-MUSICBOT-08 | wiring, kit/payments only, seed unsellable | admitted |
| LAW-BOT-PAIDSUB-01 | money direct to owner, sales fail-closed | admitted |
| LAW-BOT-PAIDSUB-02 | member-list Bot API limitation disclosed fa/en everywhere sold — seed + README done, console/store text still  | admitted |
| LAW-BOT-PAIDSUB-03 | invite link bound to buyer, one-time, 30 min | admitted |
| LAW-BOT-PAIDSUB-04 | lifecycle trial/reminders/grace/renewal/late-payment refund | admitted |
| LAW-BOT-PAIDSUB-05 | channel health gate | admitted |
| LAW-BOT-PAIDSUB-06 | tier caps, capacity, owner discounts | admitted |
| LAW-BOT-PAIDSUB-07 | tenant/panel/store/subjects, in-memory store = C-RLS | admitted |
| LAW-BOT-PROMO-01 | customer's own ad manager | admitted |
| LAW-BOT-PROMO-02 | shared schedule package, consumer pulls plan every 60 s, 7-day `valid_until` | admitted |
| LAW-BOT-PROMO-03 | max 5 buttons after locks, platform slots first | admitted |
| LAW-BOT-PROMO-04 | LAW-SIGN-01, LAW-NATS-09, LAW-FRAUD-01 | admitted |
| LAW-BOT-PROMO-05 | optimistic version conflict on edit, admins-only wizard (group management page, wizard step-skip, premium chec | admitted |
| LAW-BOT-PROMO-06 | wiring, banner jobs `SKIP LOCKED`, idempotent | admitted |
| LAW-BOT-PVME-01 | two-way private relay, customer sees only own chat and owner sees all chats with user context and history | admitted |
| LAW-BOT-PVME-02 | owner reply routing only by stored message mapping, forged or stale reply never routes to another customer | admitted |
| LAW-BOT-PVME-03 | Mini App owner console like Telegram chat opened by Open/web_app button, initData HMAC validated on server, in | admitted |
| LAW-BOT-PVME-04 | ban, mute, labels, notes, pin, unread, search and history exist in bot and Mini App together, one truth | admitted |
| LAW-BOT-PVME-05 | anti-flood and abuse limits fail-closed, banned or blocked user receives nothing and is marked unreachable | admitted |
| LAW-BOT-PVME-06 | edit, delete, reaction and media sync through the same mapping, no customer identity or text leaks to another  | admitted |
| LAW-BOT-PVME-07 | fa/en texts, English digits, beginner-safe, navigation edits same message | admitted |
| LAW-BOT-PVME-08 | platform wiring, everything shared comes from the shared platform files (kit, kit/payments, botpay/wallet, web | admitted |
| LAW-BOT-SHOPSUPPORT-01 | order money direct to seller, no held/escrow state | admitted |
| LAW-BOT-SHOPSUPPORT-02 | order idempotency, price from DB, never callback | admitted |
| LAW-BOT-SHOPSUPPORT-03 | digital stock once, manual delivery, stock encryption still owed = C-SHOPENC | admitted |
| LAW-BOT-SHOPSUPPORT-04 | channel import only with ownership + approval, no invented price | admitted |
| LAW-BOT-SHOPSUPPORT-05 | support ticket lifecycle | admitted |
| LAW-BOT-SHOPSUPPORT-06 | Stars digital gate closed by default until owner decides (court proposal: only with seller's own Stars account | admitted |
| LAW-BOT-SHOPSUPPORT-07 | caps from backend plan, RLS commented out = C-RLS, whether this local build becomes the official shop base is  | admitted |
| LAW-BOT-UPLOADER-01 | one delivery gate, security/money/guardian locks fail-closed, only the platform-ad sponsor slot may fail open  | admitted |
| LAW-BOT-UPLOADER-02 | forced RLS `instance_id` | admitted |
| LAW-BOT-UPLOADER-03 | money per belonging decision 6 | admitted |
| LAW-BOT-UPLOADER-04 | AES-256-GCM secrets, no `UPLOADER_ENCRYPTION_KEY` = no boot (guardian key never stored plain), code guessing c | admitted |
| LAW-BOT-UPLOADER-05 | guardian pairing one-place membership | admitted |
| LAW-BOT-UPLOADER-06 | wiring, full user/money backup still missing = C-UPBACKUP (build it or owner explicitly accepts restore limits | admitted |
| LAW-BOT-VPN-01 | clean-room only (LAW-SOURCE-01 | admitted |
| LAW-BOT-VPN-02 | own panels behind one driver, unhealthy panel never sold, new 3x-ui/Hiddify not sold until live approval on ow | admitted |
| LAW-BOT-VPN-03 | one payment = at most one config, failure = full refund | admitted |
| LAW-BOT-VPN-04 | wallet never negative, audited admin money, own sales kit | admitted |
| LAW-BOT-VPN-05 | my-services renew/extra/location, reminders, grace removal | admitted |
| LAW-BOT-VPN-06 | backup restore empty-store only, allow-list tables/columns (foreign table e.g | admitted |
| LAW-BOT-VPN-07 | wiring signed ads.view only | admitted |
| LAW-BOT-VPN-08 | پنل واقعی مشتری، استثنای TLS و http، SSRF، توکن اشتراک و هویت نمونه — Real customer panels, TLS/http exception | admitted |
| LAW-BOT-VPN-09 | هاست نمایشی در کانفیگ و ساب — Display host in configs and subscription | admitted |
| LAW-BOT-WALLET-01 | ledger only money truth, user balance never negative | draft |
| LAW-BOT-WALLET-02 | only outside-money accounts may go negative, treasury cap undecided | draft |
| LAW-BOT-WALLET-03 | debit policy per service, bot roles refused on money subjects, legacy pay.* gap | draft |
| LAW-BOT-WALLET-04 | external:* source-only | draft |
| LAW-BOT-WALLET-05 | P2P TON only, caps in walletd, idempotent | draft |
| LAW-BOT-WALLET-06 | withdrawal request+operator approval, no server private key | draft |
| LAW-BOT-WALLET-07 | limits read from wallet.limits, debit message, top-up address+memo, web debit gap | draft |
| LAW-BOTADMIN-01 | Standard Telegram bot admin panel, same shape for all bots | approved |
| LAW-BOTUI-01 | Telegram text and buttons | approved |
| LAW-CACHE-01 | Dragonfly cache from the beginning | approved |
| LAW-CATALOG-01 | Owner price catalog, one PriceSet, TON rate from baseprog | registered |
| LAW-CATALOG-02 | Previous-bot user extraction section in every creation journey | registered |
| LAW-CI-01 | LAW-RUN-01 and LAW-LEGACY-01 — One supported Go line everywhere, one CI, twin panel endgame (amendment | approved |
| LAW-CREATE-01 | Bot creation and user extraction | registered |
| LAW-CRM-01 | Customer CRM: buyable add-on and included in VIP/higher plan | registered |
| LAW-DAFTAR-01 | Daftarخانه: one append-only registry for every action | approved |
| LAW-DBSEC-01 | بررسی امنیتی دیتابیس قبل از تحویل — Database security review before delivery | registered |
| LAW-DBSEC-02 | تزریق SQL و جدایی مستاجر — SQL injection tenant isolation | registered |
| LAW-DBSEC-03 | کمترین دسترسی و جدا بودن نقش‌ها — Least privilege and separate roles | registered |
| LAW-DBSEC-04 | secret و رمزنگاری و ماسک داده — Secrets, encryption and data masking | registered |
| LAW-DBSEC-05 | درستی داده، پول و سهمیه — Data integrity, money and quota | registered |
| LAW-DBSEC-06 | migration و backup و عملکرد امن — Safe migration, backup and performance | registered |
| LAW-DEBIT-01 | LAW-TENANT-01, LAW-WEBPROJ-03 | draft |
| LAW-DIGITS-01 | English digits | registered |
| LAW-DRAWER-01 | News bot in the drawer | registered |
| LAW-EDGE-01 | Main server address is never visible | approved |
| LAW-EDGE-02 | Certificate only on creator's explicit yes | approved |
| LAW-EDGE-03 | Customer domain lifecycle, same in web and Creator bot | approved |
| LAW-EDGE-04 | Closed SUB/payment list, enforced on both ends | approved |
| LAW-EDGE-05 | Requests out leave from an edge, never from the main server | approved |
| LAW-EDGE-06 | Fleet is managed from the main panel only, operator, audited | approved |
| LAW-EDGE-07 | Shared certificate storage | approved |
| LAW-EDGE-08 | Edge health is monitored | approved |
| LAW-EDGE-09 | CDN owner, quota and revocation | approved |
| LAW-EXTCONN-01 | امنیت اتصال خارجی، هر گونه بدون استثنا — External connection security, every kind without exception | registered |
| LAW-EXTCONN-02 | وب‌هوک و SSRF و احراز اتصال — Webhook SSRF and connection authentication | registered |
| LAW-EXTCONN-03 | قطع و خطا و سقف اتصال خارجی — External connection failure and limits | registered |
| LAW-FE-A11Y-01 | Motion contract covers CSS, loops and an on-page pause (amendment | approved |
| LAW-FE-CACHE-01 | Browser storage holds no secret and no second truth | approved |
| LAW-FE-CARD-01 | Spacious cards, full single-line labels, truncation only for user data | approved |
| LAW-FE-CONFIRM-01 | Amount-bearing confirmation for money and destructive actions | approved |
| LAW-FE-DEMO-01 | and LAW-BOTUI-01 — Demo never reaches production | approved |
| LAW-FE-I18N-01 | LAW-DIGITS-01 and LAW-FE-A11Y-01 — One number and date format path, closed digits gate, accessible forms and s | approved |
| LAW-FE-PERF-01 | and LAW-BOTUI-01 — Local INP, LCP and CLS measurement before code splitting, web and bot deep-link contract (a | approved |
| LAW-FE-ROUTE-01 | No-refresh navigation with scroll and draft preserved | approved |
| LAW-FE-STATE-01 | Every page has honest loading, empty, error and stale states | approved |
| LAW-FE-SUPPORT-01 | and LAW-PRIVACY-01 — Real ticket attachments, consistent help, versioned consent receipts and per-bot legal ev | approved |
| LAW-FILEPKG-01 | استاندارد فایل و package، کل کد در یک فایل نه — File and package standard, not all code in one file | registered |
| LAW-FILEPKG-02 | کد تکراری ممنوع، بخش مشترک package مشترک — No duplicate code, shared part as a shared package | registered |
| LAW-FILEPKG-03 | وابستگی یک‌طرفه و مرز روشن package — One-way dependencies and clear package boundaries | registered |
| LAW-FILEPKG-04 | تست کنار همان بخش و کامنت لازم — Tests beside the part, comments where needed | registered |
| LAW-FRAUD-01 | speed, amount and cost caps for all 4 group B bots | approved |
| LAW-GAME-01 | Shared game kit, never per-game duplicate code | registered |
| LAW-GAME-02 | Server-authoritative game state | registered |
| LAW-GAME-03 | Social deduction group game pattern | registered |
| LAW-GAME-04 | Persistent city/RPG pattern | registered |
| LAW-GAME-05 | Idle/merge/tycoon loop, no tap-to-earn promise | registered |
| LAW-GAME-06 | Game money: subscription and Stars items only | registered |
| LAW-GAME-07 | Referral and quest engine with fraud caps | registered |
| LAW-GAME-08 | LAW-GAME-08 | registered |
| LAW-GEN-01 | اول قانون، بعد کار — Law first, then work | registered |
| LAW-GEN-02 | یک قانون مشترک برای همه بخش‌ها — One shared law for all parts | registered |
| LAW-GEN-03 | بدون گپ — No gap | registered |
| LAW-GEN-04 | فایل و ماژول مشترک — Shared file and module | registered |
| LAW-GEN-05 | منشی قبل از دادگاه — Secretaries before the court | registered |
| LAW-GEN-06 | دادگاه و اعمال همان چرخه — Court and same-cycle application | registered |
| LAW-GEN-07 | بازرس بعد از هر بخش — Inspector after every part | registered |
| LAW-GEN-08 | گراف مرکزی — Central graph | registered |
| LAW-GEN-09 | دامنه هر بخش — Scope of every part | registered |
| LAW-GEN-10 | مثال قانون نیست — An example is not a law | registered |
| LAW-GEN-11 | مدرک، نه ادعا — Evidence, not claims | registered |
| LAW-GEN-12 | امنیت و داده — Security and data | registered |
| LAW-GEN-13 | نمونه دیگران — Other people's samples | registered |
| LAW-GEN-14 | گزارش مرحله‌ای — Stage reports | registered |
| LAW-GEN-15 | قوانین و توضیحات انگلیسی، گزارش به زبان کاربر — Laws and explanations in English, reports in the user language | registered |
| LAW-GEN-16 | سطح مرکزی دو بخش: قوانین و کد — Central level in two parts: laws and code | registered |
| LAW-GRAPH-01 | Central graph first, for every project | approved |
| LAW-GROWTH-01 | Subscription growth only | approved |
| LAW-IDEMP-01 | and LAW-FRAUD-01 — idempotency fingerprint | approved |
| LAW-LEDGER-01 | Double-entry integer ledger is the only money truth | approved |
| LAW-LEGACY-01 | Legacy removal has a date, a counter and a removal proof | approved |
| LAW-MIGRATE-01 | LAW-API-01 and LAW-CACHE-01 — Migration engine hardening, connection budget and keyset, end of direct Redis (a | approved |
| LAW-MONEY-01 | Subscription only, no intermediary | registered |
| LAW-MONITOR-01 | One monitoring truth: monitord | approved |
| LAW-NATS-01 | roles.go is the single truth | approved |
| LAW-NATS-02 | One NKey per role, per-server agent, private inbox, queued responders | approved |
| LAW-NATS-03 | Bot roles never hold admin or money-approval subjects | approved |
| LAW-NATS-04 | Shared product role is a known weakness | approved |
| LAW-NATS-05 | Legacy pay.* is closed and being removed | approved |
| LAW-NATS-06 | Versioned contracts, caller + idempotency, errors envelope | approved |
| LAW-NATS-07 | Seeds are secrets | approved |
| LAW-NATS-08 | Least privilege per role, named exceptions only | approved |
| LAW-NATS-09 | Every NATS message is a signed envelope | approved |
| LAW-NATSACL-01 | LAW-QUEUE-01 and LAW-SIGN-01 — Generated subject list, durable outbox, shared-secret counter and kid rotation  | approved |
| LAW-NFT-01 | Edition cap and permanent serials | registered |
| LAW-NFT-02 | Trade and commission through shared payments only | registered |
| LAW-NFT-03 | Monthly maintenance fee, separate | registered |
| LAW-NFT-04 | Transfer stops old instance, starts new owner | registered |
| LAW-NFT-05 | License documented, not enforced yet | registered |
| LAW-NFT-06 | Panel owner controls, PriceSet=false until set | registered |
| LAW-NFT-07 | Update broadcast and per-edition admin notice | registered |
| LAW-NIL-01 | One panel token, versioned sealing, no plaintext secret in snapshots | draft |
| LAW-NOSKIP-01 | Read everything, skip nothing, fix differences on the spot | approved |
| LAW-OBS-01 | LAW-BACKUP-01 and LAW-TEST-01 — Bounded concurrency, hot-path numbers, trace on the real path, readiness and r | approved |
| LAW-PANEL-01 | Panel design | approved |
| LAW-PANELGEN-01 | کامپوننت واقعی، نه لایه نام‌گذاری — Real components, not a naming layer | registered |
| LAW-PANELGEN-02 | انیمیشن با Motion برای همه — Motion animation for everyone | registered |
| LAW-PANELGEN-03 | صفحه کامل نه پاپ‌آپ — Full page not popup | registered |
| LAW-PANELGEN-04 | بدون رفرش و پرش اسکرول — No refresh scroll jump | registered |
| LAW-PANELGEN-05 | کلیک فضای خالی ناوبری ندارد — Empty-space click does not navigate | registered |
| LAW-PANELGEN-06 | برچسب کامل و تک‌خطی، بدون بریدگی — Complete single-line labels, no truncation | registered |
| LAW-PANELGEN-07 | کارت جادار و دکمه هم‌اندازه — Spacious cards and equal buttons | registered |
| LAW-PANELGEN-08 | منوی کناری دسته‌بندی‌شده درختی — Categorized tree sidebar | registered |
| LAW-PANELGEN-09 | آیکون و فونت داخلی و پایدار — Internal stable icons and fonts | registered |
| LAW-PANELGEN-10 | جستجو و فیلتر چسبان و قابل سوایپ — Sticky searchable filter row | registered |
| LAW-PANELGEN-11 | اکشن ردیف در منوی سه‌نقطه — Row actions in a three-dot menu | registered |
| LAW-PANELGEN-12 | جدول دسکتاپ واقعی و کارت موبایل — Real desktop table, mobile cards | registered |
| LAW-PANELGEN-13 | چیدمان واقعی هر اندازه — Real layout for each size | registered |
| LAW-PANELGEN-14 | راست‌چین و چپ‌چین، رقم انگلیسی، چندزبانه — RTL, LTR, English digits, multilingual | registered |
| LAW-PANELGEN-15 | توکن معنایی روشن و تیره — Semantic light and dark tokens | registered |
| LAW-PANELGEN-16 | حالت‌های کامل با راه بازیابی — Complete states with recovery | registered |
| LAW-PANELGEN-17 | تایید پیامد و دکمه قدیمی — Consequence confirmation and stale actions | registered |
| LAW-PANELGEN-18 | ماسک داده حساس — Mask sensitive data | registered |
| LAW-PANELGEN-19 | داده نمایشی وارد حالت عادی نمی‌شود — Demo data never enters normal mode | registered |
| LAW-PANELGEN-20 | سطح شناور و پاپ‌آپ روی محتوا نمی‌نشیند — Floating surfaces never cover content | registered |
| LAW-PANELGEN-21 | داشبورد مرکز تصمیم — Dashboard as decision center | registered |
| LAW-PANELGEN-22 | دامنه جدا، زبان دیداری یکی — Separate domains, one visual language | registered |
| LAW-PANELGEN-23 | سیستم طراحی مشترک یک بار — Shared design system, built once | registered |
| LAW-PANELGEN-24 | دسترس‌پذیری، عملکرد و سفر کامل — Accessibility, performance and full journey | registered |
| LAW-PANELGEN-25 | نشست و امنیت مرورگر پنل — Panel session and browser security | registered |
| LAW-PAY-01 | One shared payment path | approved |
| LAW-PRIVACY-01 | and LAW-WEBPROJ-06 — Real tenant deletion and browser-storage purge on logout (amendment | approved |
| LAW-PRODUCT-01 | LAW-GROWTH-01, LAW-FE-SUPPORT-01 and LAW-PRIVACY-01 — Activation surface, anonymous events, honest demo suppor | approved |
| LAW-QUEUE-01 | and LAW-WEBHOOK-01 — update inbox, event outbox, durable downloader queue | approved |
| LAW-RESEARCH-01 | Secretaries research, court decides, executive builds, inspector approves | registered |
| LAW-RESEARCH-02 | Bot census: 18 bots, NFT is a model, games are outside | approved |
| LAW-RESEARCH-03 | Mini App decision per bot, never global | approved |
| LAW-RESEARCH-04 | Core truth fixes: en, real progress, search, packages, fees | approved |
| LAW-RESEARCH-05 | Money and registry order before any real money | approved |
| LAW-RESEARCH-06 | baseprog connection gate, no fake dependency | approved |
| LAW-RESEARCH-07 | Group A rulings: shared inbox, P1 fixes, legal gate | approved |
| LAW-RESEARCH-08 | Existing bots and PVME: bundles, backup, driver gate | approved |
| LAW-RESEARCH-09 | Group B order and external-dependency gates | approved |
| LAW-RESEARCH-10 | Support, Nil, entitlement and expiry backup instantiation | approved |
| LAW-RESEARCH-11 | NFT production blockers before any market | approved |
| LAW-RESEARCH-12 | Games order, one social rule set, no money promise | approved |
| LAW-RESEARCH-13 | Applied means evidence, inspector gate, honest status | approved |
| LAW-RUN-01 | One reference tree | approved |
| LAW-SEC-01 | هکر دفاعی همیشه حاضر — Always-on defensive hacker | registered |
| LAW-SEC-02 | تست منفی امنیتی و دروازه P0 — Security negative tests and the P0 gate | registered |
| LAW-SERVER-01 | Creator decides, agent executes | approved |
| LAW-SERVER-02 | Placement is deterministic arithmetic, a proposal not a promise | approved |
| LAW-SERVER-03 | Heartbeat is the truth | approved |
| LAW-SERVER-04 | Fixed container template | approved |
| LAW-SERVER-05 | Images are pinned by digest | approved |
| LAW-SERVER-06 | Upgrade is stop-first with health gate, rollback, and journal | approved |
| LAW-SERVER-07 | Server management is operator web | approved |
| LAW-SERVER-08 | Monitor observes and alerts | approved |
| LAW-SIGN-01 | Identity on both ends of every connection, no derived shared secret (amendment | approved |
| LAW-SOURCE-01 | Inspiration only | registered |
| LAW-SUBSCRIPTION-01 | LAW-WEBPROJ-04 and LAW-WEBPROJ-06 — PriceSet in the panel, end of sample prices on the real path, one console  | approved |
| LAW-SYNC-01 | One truth across web, platform, and bots | registered |
| LAW-TENANT-01 | Instance isolation | approved |
| LAW-TENANT-02 | Two Postgres domains: platform single-node, bots cluster per region | registered |
| LAW-TEST-01 | LAW-CI-01 and LAW-GRAPH-01 — Behaviour tests, generated counts, machine review (amendment | approved |
| LAW-TGACC-01 | Fixed account classes, ownership, isolation | registered |
| LAW-TGACC-02 | Login secrets only pass through | registered |
| LAW-TGACC-03 | Raw Telegram session never leaves baseprog tgaccounts | registered |
| LAW-TGACC-04 | Session system: signed capability, chosen TTL, own key | registered |
| LAW-TGACC-05 | Bounded actions, ready policies, easy use | registered |
| LAW-TGACC-06 | Flood, rate, health, quarantine | registered |
| LAW-TGACC-07 | Daftar audit complete, no secret, no private text | registered |
| LAW-TGACC-08 | Lifecycle and one-time panel redesign | registered |
| LAW-TGACC-09 | Timed watch subscription, signed correlation code | registered |
| LAW-TGACC-10 | Telegram accounts belong to baseprog | registered |
| LAW-TOKEN-01 | and LAW-NIL-01 — one panel token | approved |
| LAW-TRAFFIC-01 | Account traffic balance, one global fixed TON price | registered |
| LAW-UNUSED-01 | کد استفاده‌نشده و بی‌قانون — Unused and unlawed code | registered |
| LAW-WEBHOOK-01 | LAW-BOTUI-01 and LAW-FE-CARD-01 — Bot API 10.5 compatibility contract, one text and button budget scan, motion | approved |
| LAW-WEBPROJ-01 | One reference tree | approved |
| LAW-WEBPROJ-02 | Hub proxy: identity is signed per instance, internal address never leaks | approved |
| LAW-WEBPROJ-03 | Login: Telegram widget or one-time link | approved |
| LAW-WEBPROJ-04 | Normal mode is real API | approved |
| LAW-WEBPROJ-05 | English digits, fa/en RTL, no refresh, full pages, phone first | approved |
| LAW-WEBPROJ-06 | Operator pages and customer pages obey the same one-truth rule | approved |
| LAW-WEBPROJ-07 | Support and Nil in the panel are scoped, never an extraction path | approved |
| LAW-WEBPROJ-08 | Build is embedded, guarded, and verified before it is called done | approved |
| LAW-WEBSEC-01 | Panel web/API security contract | approved |
