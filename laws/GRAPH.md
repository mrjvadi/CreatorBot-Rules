# گراف مرکزی پلتفرم (LAW-GRAPH-01)

هر پروژه اول این گراف را می‌خواند؛ skill و قانون یک‌بار مرکزی اضافه می‌شود،
برای هر پروژه دوباره اضافه نمی‌شود. بازسازی: `python3 graph_build.py` —
بررسی ناسازگاری: `python3 graph_build.py --check`

- گره‌ها: 521 (skill: 38، قانون: 322، دادگاه: 7، بخش: 8، ربات: 18، وب: 0، ارجاع: 0، فناوری: 50، ایده: 20، نوع گزارش: 58)
- یال‌ها: 5311 (bot_bot: 58، bot_governing_law: 398، bot_related_law: 58، bot_section: 108، bot_skill: 249، court_section: 27، court_skill: 7، exception: 56، idea_law: 58، law_bot: 131، law_law: 863، law_section: 1134، law_skill: 1761، report_law: 161، skill_mentions_skill: 22، skill_section: 99، technology_law: 121)
- منابع: `~/workspace/custom-skills`، `~/workspace/your_files/platform-skills`، `~/workspace/custom-skills/platform_laws/LAWS*.md`

## بخش‌ها

| بخش | skillها | قانون‌ها |
|---|---|---|
| عامل (agent) | 7 | 59 |
| بک‌اند (backend) | 14 | 285 |
| ربات (bot) | 12 | 264 |
| لبه (edge) | 6 | 60 |
| فرانت‌اند (frontend) | 22 | 158 |
| ناتس (nats) | 7 | 94 |
| پنل (panel) | 24 | 175 |
| دفترخانه (registry) | 7 | 39 |

## دادگاه‌ها

| دادگاه | skill | بخش‌ها |
|---|---|---|
| دادگاه بک‌اند | platform_backend_jury | agent, backend, edge, nats |
| دادگاه ربات | platform_bot_jury | bot, panel |
| دادگاه کش و gateway | platform_cache_gateway | backend, bot |
| دادگاه ارشد قوانین | platform_laws | agent, backend, bot, edge, frontend, nats, panel, registry |
| دادگاه فرانت | platform_frontend_jury | frontend, panel |
| دادگاه پروژه 24 ساعته | project_court_24h | agent, backend, bot, edge, frontend, nats, panel, registry |
| دادگاه متن و دکمه تلگرام | telegram_text_button_jury | bot |

## ربات‌ها

| ربات | نام فارسی | قانون‌ها | وضعیت | subjectها | capabilityها | دستورهای اصلاحی | صفحه پنل |
|---|---|---|---|---|---|---|---|
| ads | تبلیغات پلتفرم | 7 | draft | svc.v1.ads.instance, ads.bot_status_check | campaigns, publisher, slots, settlement | C-SIGN | web campaigns+publisher+reports |
| ai-credit | هوش مصنوعی اعتباری | 8 | admitted |  |  | C-CACHE, C-PANELDIST, C-PRICE, C-RLS, C-SIGN, C-WIRE | Q22-Q26 (5 pages) |
| anonymous-chat | صندوق پیام ناشناس | 7 | admitted | anoninbox.message.received, anoninbox.report.filed, botpay.plan.get, kit.payments.open |  | C-ANON, C-ANONREV, C-CACHE, C-PANELDIST, C-PRICE, C-RLS, C-SIGN, C-WIRE | Q37-Q41 (5 pages) |
| channel-post | مدیریت کانال | 6 | admitted | ads.bot_status_check, botpay.plan.get, channelpost.channel.connected, channelpost.post.published |  | C-ANON, C-CACHE, C-PANELDIST, C-PRICE, C-RLS, C-SIGN, C-WIRE | Q1-Q8 (8 pages) |
| creator | کریتور | 7 | draft | svc.v1.creator.catalog | store, packages, managed-bots, user-extraction, panel-login | C-DEBIT | 36 bot screens |
| digital-shop | فروشگاه کالای دیجیتال | 8 | admitted |  |  | C-CACHE, C-DIGSUP, C-PANELDIST, C-PRICE, C-RLS, C-SIGN, C-WIRE | Q33-Q36 (4 pages) |
| downloader | دانلودر | 8 | admitted |  |  | C-CACHE, C-DOWNLEGAL, C-PANELDIST, C-PRICE, C-RLS, C-SIGN, C-WIRE | Q27-Q32 (6 pages) |
| giveaway | قرعه‌کشی دعوت | 8 | admitted | giveaway.campaign.drawn, giveaway.campaign.published, kit.membership.check, kit.payments.open |  | C-CACHE, C-GIVELEGAL, C-PANELDIST, C-PRICE, C-RLS, C-SIGN, C-WIRE | Q15-Q21 (7 pages) |
| guardian | محافظ | 6 | admitted | svc.v1.ads.instance, svc.v1.creator.catalog, svc.v1.member.check | join-wall, robot-check, ads-wall | C-CACHE, C-PANELDIST, C-PRICE, C-RLS, C-SIGN, C-WIRE | P28-P38 (11 pages) |
| member | ممبر | 6 | admitted | svc.v1.creator.catalog, svc.v1.member.check, svc.v1.member.link.create | membership-check, private-invite-links, attribution | C-CACHE, C-PANELDIST, C-PRICE, C-RLS, C-SIGN, C-WIRE | P39-P46 (8 pages) |
| music-bot | موسیقی | 8 | admitted |  |  | C-CACHE, C-MUSICLIC, C-MUSICSTT, C-PANELDIST, C-PRICE, C-RLS, C-SIGN, C-WIRE | Q49-Q55 (7 pages) |
| paid-subscription | اشتراک کانال خصوصی | 7 | admitted | botpay.plan.get, kit.payments.open, paidsub.subscription.activated, paidsub.subscription.expired |  | C-CACHE, C-PAIDDISC, C-PANELDIST, C-PRICE, C-RLS, C-SIGN, C-WIRE | Q9-Q14 (6 pages) |
| promo | تبلیغات مشتری | 6 | admitted | svc.v1.ads.instance, svc.v1.creator.catalog, svc.v1.member.check | customer-ads, attribution-caps, reports | C-CACHE, C-PANELDIST, C-PRICE, C-RLS, C-SIGN, C-WIRE | P47-P63 (17 pages) |
| pvme | پی‌وی من | 8 | admitted | botpay.plan.get, kit.payments.open, svc.v1.pvme.relay | relay, owner-console, mini-app, labels, search | C-CACHE, C-PANELDIST, C-PRICE, C-RLS, C-SIGN, C-WIRE | Q56-Q60 (5 pages) |
| shop-support | فروشگاه و پشتیبانی | 7 | admitted | botpay.plan.get, kit.payments.open, shop.order.created, shop.order.paid, shop.ticket.opened |  | C-CACHE, C-PANELDIST, C-PRICE, C-RLS, C-SHOPBASE, C-SHOPENC, C-SIGN, C-WIRE | Q42-Q49 (8 pages) |
| uploader | آپلودر | 6 | admitted | svc.v1.ads.instance, svc.v1.creator.catalog, svc.v1.member.check | file-codes, guardian-gate, customer-sales-kit-payments | C-CACHE, C-PANELDIST, C-PRICE, C-RLS, C-SIGN, C-UPBACKUP, C-WIRE | P1-P27 (27 pages) |
| vpn | فروش VPN | 11 | admitted | svc.v1.ads.instance, svc.v1.creator.catalog | panel-sales, customer-sales-kit-payments, renewal | C-CACHE, C-PANELDIST, C-PRICE, C-RLS, C-SIGN, C-VPNLIVE, C-VPNTEST, C-WIRE | P64-P89 (26 pages) |
| wallet | کیف پول | 7 | draft | wallet.limits, botpay.plan.get | ledger, topup, withdraw, p2p, debit-message | C-DEBIT | web topup+history |

## skillها

| skill | بخش‌ها | قانون‌ها | منبع |
|---|---|---|---|
| backend_operations_reliability | agent, backend, edge | 42 | ~/workspace/custom-skills/backend_operations_reliability/SKILL.md |
| backend_security_tenancy | agent, backend, edge, nats | 103 | ~/workspace/custom-skills/backend_security_tenancy/SKILL.md |
| batch_external_downloads |  | 0 | ~/workspace/custom-skills/batch_external_downloads/SKILL.md |
| code_graph | backend, registry | 7 | ~/workspace/custom-skills/code_graph/SKILL.md |
| design_system | frontend, panel | 44 | ~/workspace/custom-skills/design_system/SKILL.md |
| frontend_design_ux | frontend, panel | 44 | ~/workspace/custom-skills/frontend_design_ux/SKILL.md |
| frontend_performance | frontend, panel | 43 | ~/workspace/custom-skills/frontend_performance/SKILL.md |
| go_service_architecture | backend, bot, nats | 60 | ~/workspace/custom-skills/go_service_architecture/SKILL.md |
| graphify | registry | 2 | ~/workspace/custom-skills/graphify/SKILL.md |
| i18n_rtl | bot, frontend, panel | 44 | ~/workspace/custom-skills/i18n_rtl/SKILL.md |
| identify_film_from_plot — بیرون از پلتفرم: شناسایی فیلم، بیرون از پلتفرم | registry | 0 | ~/workspace/custom-skills/identify_film_from_plot/SKILL.md |
| impeccable | frontend, panel | 44 | ~/workspace/custom-skills/impeccable/SKILL.md |
| inspo_references | frontend, panel | 45 | ~/workspace/custom-skills/inspo_references/SKILL.md |
| interaction_testing | frontend, panel | 45 | ~/workspace/custom-skills/interaction_testing/SKILL.md |
| landingfolio_references | frontend, panel | 45 | ~/workspace/custom-skills/landingfolio_references/SKILL.md |
| mobbin_references | frontend, panel | 45 | ~/workspace/custom-skills/mobbin_references/SKILL.md |
| motion_animation | frontend, panel | 44 | ~/workspace/custom-skills/motion_animation/SKILL.md |
| nats_contracts_acl | agent, backend, nats | 44 | ~/workspace/custom-skills/nats_contracts_acl/SKILL.md |
| open_ui_references | frontend, panel | 45 | ~/workspace/custom-skills/open_ui_references/SKILL.md |
| payments_wallet_ledger | backend, bot | 73 | ~/workspace/custom-skills/payments_wallet_ledger/SKILL.md |
| platform_backend_jury | agent, backend, edge, nats | 2 | ~/workspace/custom-skills/platform_backend_jury/SKILL.md<br>~/workspace/your_files/platform-skills/platform-backend-jury-SKILL.md |
| platform_bot_jury | bot, panel | 144 | ~/workspace/custom-skills/platform_bot_jury/SKILL.md<br>~/workspace/your_files/platform-skills/platform-bot-jury-SKILL.md |
| platform_cache_gateway | backend, bot | 6 | ~/workspace/your_files/platform-skills/platform-cache-gateway-SKILL.md |
| platform_frontend_jury | frontend, panel | 74 | ~/workspace/custom-skills/platform_frontend_jury/SKILL.md<br>~/workspace/your_files/platform-skills/platform-frontend-jury-SKILL.md |
| platform_laws | agent, backend, bot, edge, frontend, nats, panel, registry | 101 | ~/workspace/custom-skills/platform_laws/SKILL.md |
| postgres_tenant_data | backend | 22 | ~/workspace/custom-skills/postgres_tenant_data/SKILL.md |
| project_court_24h | agent, backend, bot, edge, frontend, nats, panel, registry | 31 | ~/workspace/custom-skills/project_court_24h/SKILL.md |
| rtl_mobile_ux | bot, frontend, panel | 45 | ~/workspace/custom-skills/rtl_mobile_ux/SKILL.md |
| shadcn | frontend, panel | 45 | ~/workspace/custom-skills/shadcn/SKILL.md |
| shadcn_ui | frontend, panel | 64 | ~/workspace/custom-skills/shadcn_ui/SKILL.md |
| tailwind_css_ui | frontend, panel | 44 | ~/workspace/custom-skills/tailwind_css_ui/SKILL.md |
| telegram_bot_admin_panel | backend, bot, frontend, panel | 18 | ~/workspace/custom-skills/telegram_bot_admin_panel/SKILL.md |
| telegram_bot_backend | backend, bot, panel | 173 | ~/workspace/custom-skills/telegram_bot_backend/SKILL.md |
| telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry | 40 | ~/workspace/custom-skills/telegram_bot_research_secretaries/SKILL.md |
| telegram_text_button_jury | bot | 46 | ~/workspace/custom-skills/telegram_text_button_jury/SKILL.md |
| verify_real_motion_in_generated_video — بیرون از پلتفرم: ویدیو/یوتیوب، بیرون از پلتفرم | registry | 0 | ~/workspace/custom-skills/verify_real_motion_in_generated_video/SKILL.md |
| verify_web_prototype_on_phone | frontend, panel | 44 | ~/workspace/custom-skills/verify_web_prototype_on_phone/SKILL.md |
| web_accessibility | frontend, panel | 43 | ~/workspace/custom-skills/web_accessibility/SKILL.md |

## قانون‌ها

| قانون | عنوان | وضعیت | skillها | بخش‌ها | قانون‌های مرتبط |
|---|---|---|---|---|---|
| LAW-ADS-01 | LAW-GROWTH-01, LAW-MONEY-01, LAW-PAY-01 | draft | backend_security_tenancy, payments_wallet_ledger, telegram_bot_backend | backend, bot, frontend, panel |  |
| LAW-ADS-LINK-01 | One shared campaign link, attribution by signed click intent | draft | backend_security_tenancy, payments_wallet_ledger, telegram_bot_backend | backend, bot, frontend, panel | LAW-ADS-REG-01, LAW-BOT-MEMBER-01, LAW-BOT-MEMBER-02, LAW-BOT-MEMBER-06, LAW-BOT-PROMO-04, LAW-DAFTAR-01, LAW-FRAUD-01, LAW-IDEMP-01, LAW-MONEY-01, LAW-NATS-09, LAW-NOSKIP-01, LAW-PAY-01, LAW-SIGN-01, LAW-SYNC-01 |
| LAW-ADS-REG-01 | Queued cycle part 3: per-instance ads key registry and signed settlement | approved | backend_security_tenancy, payments_wallet_ledger, telegram_bot_backend | backend, bot, frontend, panel | LAW-ADS-01, LAW-BOT-ADS-02, LAW-DAFTAR-01, LAW-FRAUD-01, LAW-MONEY-01, LAW-NOSKIP-01, LAW-SIGN-01, LAW-TENANT-01, LAW-TEST-01 |
| LAW-AGENT-01 | container quota/isolation) is absorbed here | draft | backend_operations_reliability, backend_security_tenancy | agent, backend |  |
| LAW-AGENT-REG-01 | Hard agent registration | registered | backend_operations_reliability, backend_security_tenancy | agent, backend |  |
| LAW-API-01 | LAW-SYNC-01 and LAW-WEBPROJ-02 — Shared contract wired to every handler, CSP enforced, closed proxy destinatio | approved | backend_operations_reliability, go_service_architecture, platform_laws | backend, bot, frontend, panel | LAW-BACKUP-01, LAW-BOTUI-01, LAW-CACHE-01, LAW-CI-01, LAW-DAFTAR-01, LAW-EDGE-09, LAW-FE-DEMO-01, LAW-MONEY-01, LAW-NATS-02, LAW-NOSKIP-01, LAW-OBS-01, LAW-PANEL-01, LAW-QUEUE-01, LAW-RUN-01, LAW-SYNC-01, LAW-TENANT-01, LAW-TEST-01, LAW-TOKEN-01, LAW-WEBPROJ-02, LAW-WEBPROJ-08 |
| LAW-BACKUP-01 | Backup and restore for every bot and service | registered | backend_operations_reliability, backend_security_tenancy, postgres_tenant_data | backend, bot, frontend, panel | LAW-BOT-VPN-06, LAW-DAFTAR-01, LAW-NOSKIP-01, LAW-SYNC-01 |
| LAW-BACKUP-02 | Expiry backup and automatic restore on renewal | registered | backend_operations_reliability, backend_security_tenancy, postgres_tenant_data | backend, bot, frontend, panel | LAW-BACKUP-01, LAW-BOTADMIN-01, LAW-DAFTAR-01, LAW-SYNC-01, LAW-TENANT-01 |
| LAW-BASEPROG-01 | baseprog is shared by all the owner's projects, under the same contract | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture, nats_contracts_acl, platform_laws | agent, backend, edge, nats, panel | LAW-API-01, LAW-CACHE-01, LAW-CATALOG-01, LAW-DRAWER-01, LAW-EDGE-09, LAW-GRAPH-01, LAW-NATS-01, LAW-NATS-03, LAW-NATS-08, LAW-NOSKIP-01, LAW-OBS-01, LAW-RUN-01, LAW-SYNC-01, LAW-TENANT-01, LAW-TGACC-10, LAW-TOKEN-01 |
| LAW-BOT-ADS-01 | advertiser/publisher sides, hub-only approval | draft | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-ADS-02 | LAW-SIGN-01, LAW-MONEY-01 | draft | backend_security_tenancy, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-ADS-03 | pay-per-member price×category×retention, free owner share | draft | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01, LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-ADS-04 | daily settlement earned-minus-paid, crash-safe | draft | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-ADS-05 | slots free/paid, signed answer, forgery gap (real money forbidden until per-instance signing | draft | go_service_architecture, nats_contracts_acl, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot, nats | LAW-MONEY-01, LAW-PAY-01, LAW-SYNC-01 |
| LAW-BOT-ADS-06 | trust score, held settlement, operator-only | draft | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-ADS-07 | view campaigns price per 100, anti-forgery rules in LAWS-ADS.md | draft | backend_security_tenancy, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-AICREDIT-01 | credit is not money, pack sale disabled | admitted | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-AICREDIT-02 | three tiers never convertible, free = light only | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-AICREDIT-03 | reserve-before-call, idempotent settle/refund, 90-day expiry, persistent local ledger (atomic JSON snapshot 06 | admitted | backend_security_tenancy, payments_wallet_ledger, platform_bot_jury, postgres_tenant_data, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01, LAW-TENANT-01 |
| LAW-BOT-AICREDIT-04 | caps before spend | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-AICREDIT-05 | central provider key, production guard | admitted | backend_security_tenancy, platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-AICREDIT-06 | per-user cache (gateway form = C-CACHE), content filter, edit/new-message contract, ad label removed from free | admitted | platform_bot_jury, platform_cache_gateway, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-CACHE-01, LAW-DIGITS-01 |
| LAW-BOT-AICREDIT-07 | panel bound to instance | admitted | platform_bot_jury, platform_frontend_jury, shadcn_ui, telegram_bot_backend | backend, bot, frontend, panel | LAW-DIGITS-01, LAW-PANEL-01 |
| LAW-BOT-AICREDIT-08 | wiring signed envelope, scoped Nil, seed unsellable | admitted | go_service_architecture, nats_contracts_acl, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot, nats | LAW-MONEY-01, LAW-PAY-01, LAW-SYNC-01 |
| LAW-BOT-ANONCHAT-01 | module only, standalone forbidden, real install inside chosen host still owed = C-ANON | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-ANONCHAT-02 | sender identity never leaks (HMAC only | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-ANONCHAT-03 | text-only filtered fresh relay | admitted | platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-ANONCHAT-04 | personal link expiry/rotation, hash only stored | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-ANONCHAT-05 | silent block, report snapshot encrypted 30 days, retention caps, heavy-report reviewer must be named by owner  | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-ANONCHAT-06 | quota/rate limit, ads never inside conversation | admitted | backend_operations_reliability, backend_security_tenancy, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01 |
| LAW-BOT-ANONCHAT-07 | panel slice + events carry no text/identity, production store = C-RLS | admitted | backend_security_tenancy, platform_bot_jury, platform_frontend_jury, postgres_tenant_data, shadcn_ui, telegram_bot_backend, telegram_text_button_jury | backend, bot, frontend, panel | LAW-BOTUI-01, LAW-DIGITS-01, LAW-PANEL-01, LAW-TENANT-01 |
| LAW-BOT-CHANNELPOST-01 | subscription/ free-ads, no intermediary | admitted | backend_security_tenancy, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-CHANNELPOST-02 | entitlement caps fail-closed to free | admitted | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-CHANNELPOST-03 | publishing integrity, per-destination idempotent, classified errors | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-CHANNELPOST-04 | schedule/recurrence/auto-delete, 6-hour missed window | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-CHANNELPOST-05 | channel health, per-action admins, honest stats | admitted | backend_operations_reliability, platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-CHANNELPOST-06 | forced RLS, panel fail-closed, subject allowlist, duplicate anonymous inbox = C-ANON (module replaces it | admitted | backend_security_tenancy, go_service_architecture, nats_contracts_acl, platform_bot_jury, platform_frontend_jury, postgres_tenant_data, shadcn_ui, telegram_bot_backend | backend, bot, frontend, nats, panel | LAW-DIGITS-01, LAW-PANEL-01, LAW-SYNC-01, LAW-TENANT-01 |
| LAW-BOT-CREATOR-01 | rented products chain Product→Version→Plan→Purchase→Subscription→Instance→Placement | draft | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-CREATOR-02 | plan price never edited in place (DB trigger | draft | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-CREATOR-03 | two-phase hold→provision→capture, deterministic saga keys | draft | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-CREATOR-04 | subscription lifecycle renew/cancel/resume/grace, notices 7/3/1 | draft | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-CREATOR-05 | creation per LAW-CREATE-01, one bot = one live instance, progress % gap | draft | platform_bot_jury, telegram_bot_backend | backend, bot | LAW-CREATE-01 |
| LAW-BOT-CREATOR-06 | one-time panel entry, sealed token, token message deleted | draft | backend_security_tenancy, platform_bot_jury, platform_frontend_jury, shadcn_ui, telegram_bot_backend, telegram_text_button_jury | backend, bot, frontend, panel | LAW-BOTUI-01, LAW-DIGITS-01, LAW-PANEL-01 |
| LAW-BOT-CREATOR-07 | packages/switches listed, web multi-month/discount + domain bot-side gaps | draft | platform_bot_jury, platform_frontend_jury, shadcn_ui, telegram_bot_backend | backend, bot, frontend, panel | LAW-DIGITS-01, LAW-PANEL-01 |
| LAW-BOT-DIGITALSHOP-01 | buyer pays owner directly, no escrow/commission | admitted | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-DIGITALSHOP-02 | placeholder price not sellable (NeedsPrice SKU: not in sellable catalog, no quote, no order | admitted | go_service_architecture, nats_contracts_acl, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot, nats | LAW-MONEY-01, LAW-PAY-01, LAW-SYNC-01 |
| LAW-BOT-DIGITALSHOP-03 | quote locks price 90 seconds | admitted | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-DIGITALSHOP-04 | delivery only after confirmed payment, idempotent | admitted | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01, LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-DIGITALSHOP-05 | refund first, then close: refund error = `manual_review` + retryable `RetryRefund`, never closed `failed_refun | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-DIGITALSHOP-06 | delivery secret shown once, masked | admitted | backend_security_tenancy, platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-DIGITALSHOP-07 | caps + supplier boundary fail-closed, real supplier (Stars/premium at least) + small-amount live test + Telegr | admitted | platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-DIGITALSHOP-08 | wiring/panel/Nil, English digits in titles/money fa | admitted | go_service_architecture, nats_contracts_acl, payments_wallet_ledger, platform_bot_jury, platform_frontend_jury, shadcn_ui, telegram_bot_backend | backend, bot, frontend, nats, panel | LAW-DIGITS-01, LAW-MONEY-01, LAW-PANEL-01, LAW-PAY-01, LAW-SYNC-01 |
| LAW-BOT-DOWNLOADER-01 | public links only, user URL never fetched directly, SSRF guard | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-DOWNLOADER-02 | legal gate: resolver disabled until owner accepts Instagram/copyright risk = C-DOWNLEGAL (explicit informed ow | admitted | platform_bot_jury, platform_laws, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01, LAW-SOURCE-01 |
| LAW-BOT-DOWNLOADER-03 | quota reserve/commit/release, cache half | admitted | backend_operations_reliability, platform_bot_jury, platform_cache_gateway, telegram_bot_backend | backend, bot | LAW-CACHE-01 |
| LAW-BOT-DOWNLOADER-04 | priority queue, in-flight dedupe | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-DOWNLOADER-05 | two-layer cache (gateway form = C-CACHE), takedown clears both layers | admitted | platform_bot_jury, platform_cache_gateway, telegram_bot_backend | backend, bot | LAW-CACHE-01 |
| LAW-BOT-DOWNLOADER-06 | in-bot subscription via kit/botpay, free ads mandatory | admitted | backend_security_tenancy, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-DOWNLOADER-07 | delivery/UX contract, English digits everywhere (Persian digit conversion removed | admitted | platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-DOWNLOADER-08 | wiring/panel/events, seed unsellable | admitted | go_service_architecture, nats_contracts_acl, platform_bot_jury, platform_frontend_jury, shadcn_ui, telegram_bot_backend | backend, bot, frontend, nats, panel | LAW-DIGITS-01, LAW-PANEL-01, LAW-SYNC-01 |
| LAW-BOT-GIVEAWAY-01 | free entry, organizer prize, legal disclosure, legal review of draw in owner's market still owed = C-GIVELEGAL | admitted | platform_bot_jury, platform_laws, telegram_bot_backend | backend, bot | LAW-SOURCE-01 |
| LAW-BOT-GIVEAWAY-02 | rules lock after publish | admitted | platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-GIVEAWAY-03 | membership wall fail-closed | admitted | platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-GIVEAWAY-04 | invite points 72-hour final, 168-hour revoke | admitted | platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-GIVEAWAY-05 | commit-reveal auditable draw | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-GIVEAWAY-06 | claim 72 hours, alternates | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-GIVEAWAY-07 | anti-fraud review queue | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-GIVEAWAY-08 | caps, fail-closed entry (no `GIVEAWAY_DEMO=1` + no secrets = explicit exit 1, webhook secret token, panel toke | admitted | backend_security_tenancy, go_service_architecture, nats_contracts_acl, platform_bot_jury, platform_frontend_jury, postgres_tenant_data, shadcn_ui, telegram_bot_backend | backend, bot, frontend, nats, panel | LAW-DIGITS-01, LAW-PANEL-01, LAW-SYNC-01, LAW-TENANT-01 |
| LAW-BOT-GUARDIAN-01 | optional separate product, uploader unchanged without it | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-GUARDIAN-02 | signed one-time user-bound ticket, key grants passage only, never identity or money | admitted | backend_security_tenancy, go_service_architecture, nats_contracts_acl, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot, nats | LAW-BOTUI-01, LAW-DIGITS-01, LAW-MONEY-01, LAW-PAY-01, LAW-SYNC-01 |
| LAW-BOT-GUARDIAN-03 | pairing K1-K5 from own bot list only | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-GUARDIAN-04 | membership checked in exactly one place, atomic switch of source | admitted | platform_bot_jury, platform_laws, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01, LAW-SOURCE-01 |
| LAW-BOT-GUARDIAN-05 | robot check unforgeable (forged «ربات نیستم» callback P0 closed, verified is permanent, code guessing capped,  | admitted | backend_security_tenancy, platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-GUARDIAN-06 | wiring per common contract, scoped Nil | admitted | go_service_architecture, nats_contracts_acl, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot, nats | LAW-MONEY-01, LAW-PAY-01, LAW-SYNC-01 |
| LAW-BOT-MEMBER-01 | LAW-BOT-MEMBER-02, LAW-BOT-MEMBER-06 | admitted | platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-MEMBER-02 | LAW-BOT-MEMBER-06 | admitted | platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-MEMBER-03 | answers only its own channels, pairing key required, never speaks in channels | admitted | backend_security_tenancy, platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-MEMBER-04 | cache TTLs, 20 calls/s class limit, 429 = unknown, counts kept 400 days | admitted | platform_bot_jury, platform_cache_gateway, telegram_bot_backend | backend, bot | LAW-CACHE-01 |
| LAW-BOT-MEMBER-05 | HMAC pairing link, resolver fallback + circuit breaker | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-MEMBER-06 | wiring, private-link attribution only for links the bot itself stored (group leak + forged manual-link attribu | admitted | backend_security_tenancy, go_service_architecture, nats_contracts_acl, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot, nats | LAW-BOTUI-01, LAW-DIGITS-01, LAW-MONEY-01, LAW-SYNC-01 |
| LAW-BOT-MUSICBOT-01 | central + private archives, private isolated, private wins ties | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-MUSICBOT-02 | provenance gate source/licence/reviewer/status, central ingest = pending_review invisible, approve only with c | admitted | platform_bot_jury, platform_laws, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01, LAW-SOURCE-01 |
| LAW-BOT-MUSICBOT-03 | plan quotas/quality/private caps fail-closed, quality above plan never delivered, empty list never panics | admitted | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-MUSICBOT-04 | delivery token one-time user-bound, file_id per instance | admitted | backend_security_tenancy, platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-MUSICBOT-05 | voice search central TinyASR only (C-MUSICSTT | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-MUSICBOT-06 | viral feature set + per-instance RLS tables | admitted | backend_security_tenancy, platform_bot_jury, postgres_tenant_data, telegram_bot_backend | backend, bot | LAW-TENANT-01 |
| LAW-BOT-MUSICBOT-07 | panel locked to instance: expiring per-instance token all routes (none/expired = 401), CSRF on POST (none = 40 | admitted | backend_security_tenancy, platform_bot_jury, platform_frontend_jury, shadcn_ui, telegram_bot_backend, telegram_text_button_jury | backend, bot, frontend, panel | LAW-BOTUI-01, LAW-DIGITS-01, LAW-PANEL-01 |
| LAW-BOT-MUSICBOT-08 | wiring, kit/payments only, seed unsellable | admitted | go_service_architecture, nats_contracts_acl, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot, nats | LAW-MONEY-01, LAW-PAY-01, LAW-SYNC-01 |
| LAW-BOT-PAIDSUB-01 | money direct to owner, sales fail-closed | admitted | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-PAIDSUB-02 | member-list Bot API limitation disclosed fa/en everywhere sold — seed + README done, console/store text still  | admitted | payments_wallet_ledger, platform_bot_jury, platform_frontend_jury, shadcn_ui, telegram_bot_backend, telegram_text_button_jury | backend, bot, frontend, panel | LAW-BOTUI-01, LAW-DIGITS-01, LAW-MONEY-01, LAW-PANEL-01, LAW-PAY-01 |
| LAW-BOT-PAIDSUB-03 | invite link bound to buyer, one-time, 30 min | admitted | platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-PAIDSUB-04 | lifecycle trial/reminders/grace/renewal/late-payment refund | admitted | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-PAIDSUB-05 | channel health gate | admitted | backend_operations_reliability, platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-PAIDSUB-06 | tier caps, capacity, owner discounts | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-PAIDSUB-07 | tenant/panel/store/subjects, in-memory store = C-RLS | admitted | backend_security_tenancy, platform_bot_jury, platform_frontend_jury, postgres_tenant_data, shadcn_ui, telegram_bot_backend | backend, bot, frontend, panel | LAW-DIGITS-01, LAW-PANEL-01, LAW-TENANT-01 |
| LAW-BOT-PROMO-01 | customer's own ad manager | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-PROMO-02 | shared schedule package, consumer pulls plan every 60 s, 7-day `valid_until` | admitted | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-PROMO-03 | max 5 buttons after locks, platform slots first | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-PROMO-04 | LAW-SIGN-01, LAW-NATS-09, LAW-FRAUD-01 | admitted | backend_security_tenancy, go_service_architecture, nats_contracts_acl, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot, nats | LAW-BOTUI-01, LAW-DIGITS-01, LAW-MONEY-01, LAW-SYNC-01 |
| LAW-BOT-PROMO-05 | optimistic version conflict on edit, admins-only wizard (group management page, wizard step-skip, premium chec | admitted | platform_bot_jury, platform_frontend_jury, shadcn_ui, telegram_bot_backend, telegram_text_button_jury | backend, bot, frontend, panel | LAW-BOTUI-01, LAW-DIGITS-01, LAW-PANEL-01 |
| LAW-BOT-PROMO-06 | wiring, banner jobs `SKIP LOCKED`, idempotent | admitted | backend_security_tenancy, go_service_architecture, nats_contracts_acl, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot, nats | LAW-MONEY-01, LAW-SYNC-01 |
| LAW-BOT-PVME-01 | two-way private relay, customer sees only own chat and owner sees all chats with user context and history | admitted | platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-PVME-02 | owner reply routing only by stored message mapping, forged or stale reply never routes to another customer | admitted | platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-PVME-03 | Mini App owner console like Telegram chat opened by Open/web_app button, initData HMAC validated on server, in | admitted | platform_bot_jury, platform_frontend_jury, shadcn_ui, telegram_bot_backend, telegram_text_button_jury | backend, bot, frontend, panel | LAW-BOTUI-01, LAW-DIGITS-01, LAW-PANEL-01 |
| LAW-BOT-PVME-04 | ban, mute, labels, notes, pin, unread, search and history exist in bot and Mini App together, one truth | admitted | platform_bot_jury, platform_frontend_jury, shadcn_ui, telegram_bot_admin_panel, telegram_bot_backend, telegram_text_button_jury | backend, bot, frontend, panel | LAW-BOTUI-01, LAW-DIGITS-01, LAW-PANEL-01 |
| LAW-BOT-PVME-05 | anti-flood and abuse limits fail-closed, banned or blocked user receives nothing and is marked unreachable | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-PVME-06 | edit, delete, reaction and media sync through the same mapping, no customer identity or text leaks to another  | admitted | platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-PVME-07 | fa/en texts, English digits, beginner-safe, navigation edits same message | admitted | platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-PVME-08 | platform wiring, everything shared comes from the shared platform files (kit, kit/payments, botpay/wallet, web | admitted | backend_security_tenancy, go_service_architecture, nats_contracts_acl, payments_wallet_ledger, platform_bot_jury, platform_cache_gateway, platform_frontend_jury, shadcn_ui, telegram_bot_backend | backend, bot, frontend, nats, panel, registry | LAW-BOTADMIN-01, LAW-CACHE-01, LAW-DAFTAR-01, LAW-DIGITS-01, LAW-MONEY-01, LAW-PANEL-01, LAW-PAY-01, LAW-SYNC-01 |
| LAW-BOT-SHOPSUPPORT-01 | order money direct to seller, no held/escrow state | admitted | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-SHOPSUPPORT-02 | order idempotency, price from DB, never callback | admitted | backend_security_tenancy, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-SHOPSUPPORT-03 | digital stock once, manual delivery, stock encryption still owed = C-SHOPENC | admitted | platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-SHOPSUPPORT-04 | channel import only with ownership + approval, no invented price | admitted | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01, LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-SHOPSUPPORT-05 | support ticket lifecycle | admitted | platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-SHOPSUPPORT-06 | Stars digital gate closed by default until owner decides (court proposal: only with seller's own Stars account | admitted | platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-SHOPSUPPORT-07 | caps from backend plan, RLS commented out = C-RLS, whether this local build becomes the official shop base is  | admitted | backend_security_tenancy, payments_wallet_ledger, platform_bot_jury, postgres_tenant_data, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01, LAW-TENANT-01 |
| LAW-BOT-UPLOADER-01 | one delivery gate, security/money/guardian locks fail-closed, only the platform-ad sponsor slot may fail open  | admitted | backend_security_tenancy, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01, LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-UPLOADER-02 | forced RLS `instance_id` | admitted | backend_security_tenancy, platform_bot_jury, postgres_tenant_data, telegram_bot_backend | backend, bot | LAW-TENANT-01 |
| LAW-BOT-UPLOADER-03 | money per belonging decision 6 | admitted | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01, LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-UPLOADER-04 | AES-256-GCM secrets, no `UPLOADER_ENCRYPTION_KEY` = no boot (guardian key never stored plain), code guessing c | admitted | backend_operations_reliability, backend_security_tenancy, platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-UPLOADER-05 | guardian pairing one-place membership | admitted | platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | backend, bot | LAW-BOTUI-01, LAW-DIGITS-01 |
| LAW-BOT-UPLOADER-06 | wiring, full user/money backup still missing = C-UPBACKUP (build it or owner explicitly accepts restore limits | admitted | backend_operations_reliability, go_service_architecture, nats_contracts_acl, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot, nats | LAW-MONEY-01, LAW-PAY-01, LAW-SYNC-01 |
| LAW-BOT-VPN-01 | clean-room only (LAW-SOURCE-01 | admitted | platform_bot_jury, platform_laws, telegram_bot_backend | backend, bot | LAW-SOURCE-01 |
| LAW-BOT-VPN-02 | own panels behind one driver, unhealthy panel never sold, new 3x-ui/Hiddify not sold until live approval on ow | admitted | platform_bot_jury, platform_frontend_jury, shadcn_ui, telegram_bot_backend | backend, bot, frontend, panel | LAW-DIGITS-01, LAW-PANEL-01 |
| LAW-BOT-VPN-03 | one payment = at most one config, failure = full refund | admitted | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-VPN-04 | wallet never negative, audited admin money, own sales kit | admitted | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-VPN-05 | my-services renew/extra/location, reminders, grace removal | admitted | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-VPN-06 | backup restore empty-store only, allow-list tables/columns (foreign table e.g | admitted | backend_operations_reliability, backend_security_tenancy, platform_bot_jury, platform_frontend_jury, postgres_tenant_data, shadcn_ui, telegram_bot_backend | backend, bot, frontend, panel | LAW-DIGITS-01, LAW-PANEL-01, LAW-TENANT-01 |
| LAW-BOT-VPN-07 | wiring signed ads.view only | admitted | backend_security_tenancy, go_service_architecture, nats_contracts_acl, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot, nats | LAW-MONEY-01, LAW-SYNC-01 |
| LAW-BOT-VPN-08 | پنل واقعی مشتری، استثنای TLS و http، SSRF، توکن اشتراک و هویت نمونه — Real customer panels, TLS/http exception | admitted | backend_operations_reliability, backend_security_tenancy, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-VPN-09 | هاست نمایشی در کانفیگ و ساب — Display host in configs and subscription | admitted | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-VPN-10 | ساب گوشی ساخته ما و حذف کانفیگ غایب از پنل — The phone subscription is ours, and a config gone from its panel  | admitted | payments_wallet_ledger, platform_bot_jury, platform_frontend_jury, shadcn_ui, telegram_bot_backend | backend, bot, frontend, panel | LAW-DIGITS-01, LAW-MONEY-01, LAW-PANEL-01, LAW-PAY-01 |
| LAW-BOT-VPN-11 | نام مشتری خط واقعی — The customer name of a real line | admitted | payments_wallet_ledger, platform_bot_jury, platform_frontend_jury, shadcn_ui, telegram_bot_backend | backend, bot, frontend, panel | LAW-DIGITS-01, LAW-MONEY-01, LAW-PANEL-01, LAW-PAY-01 |
| LAW-BOT-WALLET-01 | ledger only money truth, user balance never negative | draft | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-WALLET-02 | only outside-money accounts may go negative, treasury cap undecided | draft | backend_security_tenancy, payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-WALLET-03 | debit policy per service, bot roles refused on money subjects, legacy pay.* gap | draft | payments_wallet_ledger, platform_bot_jury, telegram_bot_backend | backend, bot | LAW-MONEY-01, LAW-PAY-01 |
| LAW-BOT-WALLET-04 | external:* source-only | draft | platform_bot_jury, platform_laws, telegram_bot_backend | backend, bot | LAW-SOURCE-01 |
| LAW-BOT-WALLET-05 | P2P TON only, caps in walletd, idempotent | draft | platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-WALLET-06 | withdrawal request+operator approval, no server private key | draft | backend_security_tenancy, platform_bot_jury, telegram_bot_backend | backend, bot |  |
| LAW-BOT-WALLET-07 | limits read from wallet.limits, debit message, top-up address+memo, web debit gap | draft | payments_wallet_ledger, platform_bot_jury, platform_frontend_jury, shadcn_ui, telegram_bot_backend, telegram_text_button_jury | backend, bot, frontend, panel | LAW-BOTUI-01, LAW-DIGITS-01, LAW-MONEY-01, LAW-PANEL-01, LAW-PAY-01 |
| LAW-BOTADMIN-01 | Standard Telegram bot admin panel, same shape for all bots | approved | platform_bot_jury, telegram_bot_admin_panel, telegram_bot_backend, telegram_bot_research_secretaries, telegram_text_button_jury | backend, bot, frontend, panel | LAW-BACKUP-01, LAW-BOT-PVME-04, LAW-BOTUI-01, LAW-DAFTAR-01, LAW-DIGITS-01, LAW-DRAWER-01, LAW-GRAPH-01, LAW-MONEY-01, LAW-NFT-02, LAW-NOSKIP-01, LAW-PANEL-01, LAW-PAY-01, LAW-QUEUE-01, LAW-SOURCE-01, LAW-SYNC-01, LAW-TENANT-01 |
| LAW-BOTUI-01 | Telegram text and buttons | approved | platform_bot_jury, telegram_bot_backend, telegram_text_button_jury | bot | LAW-BOTADMIN-01, LAW-CACHE-01, LAW-CREATE-01, LAW-DIGITS-01, LAW-FE-CACHE-01, LAW-FE-I18N-01, LAW-IDEMP-01, LAW-NOSKIP-01, LAW-PAY-01, LAW-PRIVACY-01, LAW-PRODUCT-01, LAW-SOURCE-01, LAW-SYNC-01, LAW-TENANT-01, LAW-TEST-01, LAW-TOKEN-01, LAW-WEBHOOK-01 |
| LAW-CACHE-01 | Dragonfly cache from the beginning | approved | backend_operations_reliability, go_service_architecture, platform_cache_gateway | backend, bot, panel | LAW-BASEPROG-01, LAW-FRAUD-01, LAW-MONEY-01, LAW-NOSKIP-01, LAW-OBS-01, LAW-PRIVACY-01, LAW-SUBSCRIPTION-01, LAW-TENANT-01, LAW-TENANT-02, LAW-TEST-01 |
| LAW-CATALOG-01 | Owner price catalog, one PriceSet, TON rate from baseprog | registered | payments_wallet_ledger, platform_frontend_jury, platform_laws, telegram_bot_backend | backend, bot, frontend, panel | LAW-BASEPROG-01 |
| LAW-CATALOG-02 | Previous-bot user extraction section in every creation journey | registered | payments_wallet_ledger, platform_frontend_jury, platform_laws, telegram_bot_backend | backend, bot, frontend, panel | LAW-SYNC-01 |
| LAW-CI-01 | LAW-RUN-01 and LAW-LEGACY-01 — One supported Go line everywhere, one CI, twin panel endgame (amendment | approved | backend_operations_reliability, platform_laws | backend, bot, frontend, panel, registry | LAW-BASEPROG-01, LAW-DIGITS-01, LAW-FE-PERF-01, LAW-GRAPH-01, LAW-LEGACY-01, LAW-NOSKIP-01, LAW-PANEL-01, LAW-RUN-01, LAW-SERVER-05, LAW-SOURCE-01, LAW-SYNC-01, LAW-TEST-01, LAW-WEBPROJ-01, LAW-WEBPROJ-08 |
| LAW-CREATE-01 | Bot creation and user extraction | registered | go_service_architecture, platform_bot_jury, telegram_bot_backend | backend, bot, frontend |  |
| LAW-CRM-01 | Customer CRM: buyable add-on and included in VIP/higher plan | registered | payments_wallet_ledger, platform_frontend_jury, platform_laws, telegram_bot_backend | backend, bot, frontend, panel | LAW-CATALOG-01, LAW-SYNC-01 |
| LAW-DAFTAR-01 | Daftarخانه: one append-only registry for every action | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture, platform_laws | backend, bot, frontend, panel, registry | LAW-ADS-01, LAW-BOT-WALLET-01, LAW-DEBIT-01, LAW-FRAUD-01, LAW-IDEMP-01, LAW-LEDGER-01, LAW-MONEY-01, LAW-OBS-01, LAW-PANEL-01, LAW-PAY-01, LAW-SYNC-01, LAW-TENANT-01, LAW-WEBPROJ-03, LAW-WEBPROJ-06 |
| LAW-DBSEC-01 | بررسی امنیتی دیتابیس قبل از تحویل — Database security review before delivery | registered | backend_security_tenancy, platform_laws, postgres_tenant_data | backend, bot |  |
| LAW-DBSEC-02 | تزریق SQL و جدایی مستاجر — SQL injection tenant isolation | registered | backend_security_tenancy, platform_laws, postgres_tenant_data | backend, bot |  |
| LAW-DBSEC-03 | کمترین دسترسی و جدا بودن نقش‌ها — Least privilege and separate roles | registered | backend_security_tenancy, platform_laws, postgres_tenant_data | backend, bot |  |
| LAW-DBSEC-04 | secret و رمزنگاری و ماسک داده — Secrets, encryption and data masking | registered | backend_security_tenancy, platform_laws, postgres_tenant_data | backend, bot |  |
| LAW-DBSEC-05 | درستی داده، پول و سهمیه — Data integrity, money and quota | registered | backend_security_tenancy, platform_laws, postgres_tenant_data | backend, bot |  |
| LAW-DBSEC-06 | migration و backup و عملکرد امن — Safe migration, backup and performance | registered | backend_security_tenancy, platform_laws, postgres_tenant_data | backend, bot |  |
| LAW-DEBIT-01 | LAW-TENANT-01, LAW-WEBPROJ-03 | draft | payments_wallet_ledger | backend, bot, frontend |  |
| LAW-DIGITS-01 | English digits | registered | i18n_rtl, platform_frontend_jury, rtl_mobile_ux, telegram_text_button_jury | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-DRAWER-01 | News bot in the drawer | registered | platform_laws, telegram_bot_backend | backend, bot, panel |  |
| LAW-EDGE-01 | Main server address is never visible | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture | backend, bot, edge, panel |  |
| LAW-EDGE-02 | Certificate only on creator's explicit yes | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture | backend, bot, edge, panel |  |
| LAW-EDGE-03 | Customer domain lifecycle, same in web and Creator bot | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture | backend, bot, edge, panel | LAW-EDGE-06, LAW-NOSKIP-01 |
| LAW-EDGE-04 | Closed SUB/payment list, enforced on both ends | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture | backend, bot, edge, panel | LAW-NOSKIP-01 |
| LAW-EDGE-05 | Requests out leave from an edge, never from the main server | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture | backend, bot, edge, panel |  |
| LAW-EDGE-06 | Fleet is managed from the main panel only, operator, audited | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture | backend, bot, edge, panel |  |
| LAW-EDGE-07 | Shared certificate storage | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture | backend, bot, edge, panel |  |
| LAW-EDGE-08 | Edge health is monitored | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture | backend, bot, edge, panel | LAW-NATS-08 |
| LAW-EDGE-09 | CDN owner, quota and revocation | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture | backend, bot, edge, panel | LAW-BASEPROG-01, LAW-BOT-VPN-02, LAW-EDGE-01, LAW-EDGE-05, LAW-FRAUD-01, LAW-NOSKIP-01, LAW-PRIVACY-01, LAW-SERVER-04, LAW-TENANT-01, LAW-TOKEN-01 |
| LAW-EXTCONN-01 | امنیت اتصال خارجی، هر گونه بدون استثنا — External connection security, every kind without exception | registered | backend_security_tenancy, go_service_architecture, platform_laws | backend, bot, edge, nats |  |
| LAW-EXTCONN-02 | وب‌هوک و SSRF و احراز اتصال — Webhook SSRF and connection authentication | registered | backend_security_tenancy, go_service_architecture, platform_laws | backend, bot, edge, nats |  |
| LAW-EXTCONN-03 | قطع و خطا و سقف اتصال خارجی — External connection failure and limits | registered | backend_security_tenancy, go_service_architecture, platform_laws | backend, bot, edge, nats |  |
| LAW-FE-A11Y-01 | Motion contract covers CSS, loops and an on-page pause (amendment | approved | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel | LAW-DIGITS-01, LAW-FE-ROUTE-01, LAW-PANEL-01 |
| LAW-FE-CACHE-01 | Browser storage holds no secret and no second truth | approved | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel | LAW-CACHE-01, LAW-SYNC-01 |
| LAW-FE-CARD-01 | Spacious cards, full single-line labels, truncation only for user data | approved | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-FE-CONFIRM-01 | Amount-bearing confirmation for money and destructive actions | approved | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel | LAW-BOTUI-01 |
| LAW-FE-DEMO-01 | and LAW-BOTUI-01 — Demo never reaches production | approved | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel | LAW-BOTUI-01, LAW-FRAUD-01, LAW-IDEMP-01, LAW-SIGN-01, LAW-TEST-01, LAW-TOKEN-01, LAW-WEBHOOK-01 |
| LAW-FE-I18N-01 | LAW-DIGITS-01 and LAW-FE-A11Y-01 — One number and date format path, closed digits gate, accessible forms and s | approved | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel | LAW-BOTUI-01, LAW-CREATE-01, LAW-DIGITS-01, LAW-FE-A11Y-01, LAW-PANEL-01, LAW-SYNC-01 |
| LAW-FE-PERF-01 | and LAW-BOTUI-01 — Local INP, LCP and CLS measurement before code splitting, web and bot deep-link contract (a | approved | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel | LAW-BOTUI-01, LAW-FE-STATE-01, LAW-PANEL-01, LAW-PAY-01, LAW-PRIVACY-01, LAW-PRODUCT-01, LAW-RUN-01, LAW-SYNC-01, LAW-TENANT-01, LAW-WEBPROJ-08 |
| LAW-FE-ROUTE-01 | No-refresh navigation with scroll and draft preserved | approved | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-FE-STATE-01 | Every page has honest loading, empty, error and stale states | approved | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel | LAW-CREATE-01 |
| LAW-FE-SUPPORT-01 | and LAW-PRIVACY-01 — Real ticket attachments, consistent help, versioned consent receipts and per-bot legal ev | approved | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel | LAW-BOTUI-01, LAW-DAFTAR-01, LAW-FE-STATE-01, LAW-MONEY-01, LAW-PAY-01, LAW-PRIVACY-01, LAW-SUBSCRIPTION-01, LAW-TENANT-01 |
| LAW-FILEPKG-01 | استاندارد فایل و package، کل کد در یک فایل نه — File and package standard, not all code in one file | registered | code_graph, go_service_architecture, platform_laws | backend, bot, frontend, panel |  |
| LAW-FILEPKG-02 | کد تکراری ممنوع، بخش مشترک package مشترک — No duplicate code, shared part as a shared package | registered | code_graph, go_service_architecture, platform_laws | backend, bot, frontend, panel |  |
| LAW-FILEPKG-03 | وابستگی یک‌طرفه و مرز روشن package — One-way dependencies and clear package boundaries | registered | code_graph, go_service_architecture, platform_laws | backend, bot, frontend, panel |  |
| LAW-FILEPKG-04 | تست کنار همان بخش و کامنت لازم — Tests beside the part, comments where needed | registered | code_graph, go_service_architecture, platform_laws | backend, bot, frontend, panel |  |
| LAW-FRAUD-01 | speed, amount and cost caps for all 4 group B bots | approved | backend_security_tenancy, payments_wallet_ledger, platform_laws | backend, bot, frontend, nats, panel | LAW-ADS-01, LAW-BOT-GIVEAWAY-07, LAW-BOT-SHOPSUPPORT-02, LAW-BOT-SHOPSUPPORT-03, LAW-DAFTAR-01, LAW-DIGITS-01, LAW-GROWTH-01, LAW-MONEY-01, LAW-PAY-01, LAW-PRODUCT-01, LAW-SIGN-01, LAW-TENANT-01 |
| LAW-GAME-01 | Shared game kit, never per-game duplicate code | registered | platform_bot_jury, platform_laws, telegram_bot_admin_panel, telegram_bot_backend, telegram_bot_research_secretaries | backend, bot, frontend, nats, panel | LAW-BOTADMIN-01 |
| LAW-GAME-02 | Server-authoritative game state | registered | platform_bot_jury, platform_laws, telegram_bot_admin_panel, telegram_bot_backend, telegram_bot_research_secretaries | backend, bot, frontend, nats, panel |  |
| LAW-GAME-03 | Social deduction group game pattern | registered | platform_bot_jury, platform_laws, telegram_bot_admin_panel, telegram_bot_backend, telegram_bot_research_secretaries | backend, bot, frontend, nats, panel | LAW-BOTADMIN-01 |
| LAW-GAME-04 | Persistent city/RPG pattern | registered | platform_bot_jury, platform_laws, telegram_bot_admin_panel, telegram_bot_backend, telegram_bot_research_secretaries | backend, bot, frontend, nats, panel | LAW-TENANT-02 |
| LAW-GAME-05 | Idle/merge/tycoon loop, no tap-to-earn promise | registered | platform_bot_jury, platform_laws, telegram_bot_admin_panel, telegram_bot_backend, telegram_bot_research_secretaries | backend, bot, frontend, nats, panel |  |
| LAW-GAME-06 | Game money: subscription and Stars items only | registered | platform_bot_jury, platform_laws, telegram_bot_admin_panel, telegram_bot_backend, telegram_bot_research_secretaries | backend, bot, frontend, nats, panel | LAW-MONEY-01 |
| LAW-GAME-07 | Referral and quest engine with fraud caps | registered | platform_bot_jury, platform_laws, telegram_bot_admin_panel, telegram_bot_backend, telegram_bot_research_secretaries | backend, bot, frontend, nats, panel |  |
| LAW-GAME-08 | LAW-GAME-08 | registered | platform_bot_jury, platform_laws, telegram_bot_admin_panel, telegram_bot_backend, telegram_bot_research_secretaries | backend, bot, frontend, nats, panel |  |
| LAW-GEN-01 | اول قانون، بعد کار — Law first, then work | registered | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-GEN-02 | یک قانون مشترک برای همه بخش‌ها — One shared law for all parts | registered | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-GEN-03 | بدون گپ — No gap | registered | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-GEN-04 | فایل و ماژول مشترک — Shared file and module | registered | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry | LAW-FILEPKG-01, LAW-FILEPKG-04 |
| LAW-GEN-05 | منشی قبل از دادگاه — Secretaries before the court | registered | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-GEN-06 | دادگاه و اعمال همان چرخه — Court and same-cycle application | registered | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-GEN-07 | بازرس بعد از هر بخش — Inspector after every part | registered | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-GEN-08 | گراف مرکزی — Central graph | registered | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-GEN-09 | دامنه هر بخش — Scope of every part | registered | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry | LAW-PANELGEN-01, LAW-PANELGEN-25 |
| LAW-GEN-10 | مثال قانون نیست — An example is not a law | registered | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-GEN-11 | مدرک، نه ادعا — Evidence, not claims | registered | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-GEN-12 | امنیت و داده — Security and data | registered | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-GEN-13 | نمونه دیگران — Other people's samples | registered | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-GEN-14 | گزارش مرحله‌ای — Stage reports | registered | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-GEN-15 | قوانین و توضیحات انگلیسی، گزارش به زبان کاربر — Laws and explanations in English, reports in the user language | registered | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-GEN-16 | سطح مرکزی دو بخش: قوانین و کد — Central level in two parts: laws and code | registered | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-GRAPH-01 | Central graph first, for every project | approved | code_graph, graphify, platform_laws, project_court_24h | agent, backend, bot, edge, frontend, nats, panel, registry | LAW-API-01, LAW-BASEPROG-01, LAW-CACHE-01, LAW-CI-01, LAW-DIGITS-01, LAW-EDGE-01, LAW-FE-A11Y-01, LAW-FE-CONFIRM-01, LAW-FE-PERF-01, LAW-FE-SUPPORT-01, LAW-LEDGER-01, LAW-LEGACY-01, LAW-MONEY-01, LAW-NATS-01, LAW-NOSKIP-01, LAW-OBS-01, LAW-PANEL-01, LAW-PRODUCT-01, LAW-RUN-01, LAW-SOURCE-01, LAW-SYNC-01, LAW-TENANT-01, LAW-TEST-01, LAW-WEBHOOK-01 |
| LAW-GROWTH-01 | Subscription growth only | approved | payments_wallet_ledger, platform_laws | backend, bot, frontend, panel |  |
| LAW-IDEMP-01 | and LAW-FRAUD-01 — idempotency fingerprint | approved | go_service_architecture, payments_wallet_ledger, postgres_tenant_data | backend, bot | LAW-BOTUI-01, LAW-FRAUD-01, LAW-OBS-01, LAW-PRIVACY-01, LAW-QUEUE-01, LAW-TENANT-01 |
| LAW-LEDGER-01 | Double-entry integer ledger is the only money truth | approved | payments_wallet_ledger | backend, bot |  |
| LAW-LEGACY-01 | Legacy removal has a date, a counter and a removal proof | approved | backend_operations_reliability, backend_security_tenancy | backend, bot, nats | LAW-RUN-01 |
| LAW-MIGRATE-01 | LAW-API-01 and LAW-CACHE-01 — Migration engine hardening, connection budget and keyset, end of direct Redis (a | approved | backend_operations_reliability, postgres_tenant_data | backend, bot | LAW-API-01, LAW-BACKUP-01, LAW-CACHE-01, LAW-OBS-01, LAW-RUN-01, LAW-TENANT-01 |
| LAW-MONEY-01 | Subscription only, no intermediary | registered | payments_wallet_ledger, platform_laws, telegram_bot_research_secretaries | backend, bot, frontend, panel | LAW-NFT-01 |
| LAW-MONITOR-01 | One monitoring truth: monitord | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture, nats_contracts_acl, platform_laws | agent, backend, edge, nats, panel | LAW-API-01, LAW-LEGACY-01, LAW-NATS-01, LAW-NATS-02, LAW-NATS-08, LAW-NATS-09, LAW-NOSKIP-01, LAW-OBS-01, LAW-PRIVACY-01, LAW-QUEUE-01, LAW-SERVER-07, LAW-SERVER-08, LAW-SYNC-01, LAW-TEST-01 |
| LAW-MONITOR-02 | پیام خوانا و گزارش ورود — Readable monitoring messages, and every panel login reported | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture, nats_contracts_acl, platform_laws | agent, backend, edge, nats, panel | LAW-DIGITS-01, LAW-MONITOR-01, LAW-NATS-01, LAW-NATS-02, LAW-OBS-01, LAW-PRIVACY-01, LAW-TEST-01 |
| LAW-NATS-01 | roles.go is the single truth | approved | backend_security_tenancy, go_service_architecture, nats_contracts_acl | agent, backend, bot, nats |  |
| LAW-NATS-02 | One NKey per role, per-server agent, private inbox, queued responders | approved | backend_security_tenancy, go_service_architecture, nats_contracts_acl | agent, backend, bot, nats |  |
| LAW-NATS-03 | Bot roles never hold admin or money-approval subjects | approved | backend_security_tenancy, go_service_architecture, nats_contracts_acl | agent, backend, bot, nats | LAW-NOSKIP-01 |
| LAW-NATS-04 | Shared product role is a known weakness | approved | backend_security_tenancy, go_service_architecture, nats_contracts_acl | agent, backend, bot, nats | LAW-BOT-ADS-05 |
| LAW-NATS-05 | Legacy pay.* is closed and being removed | approved | backend_security_tenancy, go_service_architecture, nats_contracts_acl | agent, backend, bot, nats | LAW-PAY-01 |
| LAW-NATS-06 | Versioned contracts, caller + idempotency, errors envelope | approved | backend_security_tenancy, go_service_architecture, nats_contracts_acl | agent, backend, bot, nats |  |
| LAW-NATS-07 | Seeds are secrets | approved | backend_security_tenancy, go_service_architecture, nats_contracts_acl | agent, backend, bot, nats | LAW-NATS-04 |
| LAW-NATS-08 | Least privilege per role, named exceptions only | approved | backend_security_tenancy, go_service_architecture, nats_contracts_acl | agent, backend, bot, nats | LAW-EDGE-08, LAW-SERVER-08 |
| LAW-NATS-09 | Every NATS message is a signed envelope | approved | backend_security_tenancy, go_service_architecture, nats_contracts_acl | agent, backend, bot, nats | LAW-NATS-01, LAW-NATS-02, LAW-NATS-04, LAW-SIGN-01 |
| LAW-NATSACL-01 | LAW-QUEUE-01 and LAW-SIGN-01 — Generated subject list, durable outbox, shared-secret counter and kid rotation  | approved | backend_security_tenancy, nats_contracts_acl | backend, nats | LAW-DAFTAR-01, LAW-GRAPH-01, LAW-IDEMP-01, LAW-LEGACY-01, LAW-NATS-01, LAW-NATS-02, LAW-PAY-01, LAW-QUEUE-01, LAW-SIGN-01, LAW-SYNC-01, LAW-TENANT-01, LAW-TOKEN-01, LAW-WEBHOOK-01, LAW-WEBPROJ-02 |
| LAW-NFT-01 | Edition cap and permanent serials | registered | payments_wallet_ledger, platform_laws, telegram_bot_admin_panel, telegram_bot_backend | backend, bot, frontend, panel |  |
| LAW-NFT-02 | Trade and commission through shared payments only | registered | payments_wallet_ledger, platform_laws, telegram_bot_admin_panel, telegram_bot_backend | backend, bot, frontend, panel | LAW-BOTADMIN-01, LAW-MONEY-01, LAW-PAY-01 |
| LAW-NFT-03 | Monthly maintenance fee, separate | registered | payments_wallet_ledger, platform_laws, telegram_bot_admin_panel, telegram_bot_backend | backend, bot, frontend, panel |  |
| LAW-NFT-04 | Transfer stops old instance, starts new owner | registered | payments_wallet_ledger, platform_laws, telegram_bot_admin_panel, telegram_bot_backend | backend, bot, frontend, panel |  |
| LAW-NFT-05 | License documented, not enforced yet | registered | payments_wallet_ledger, platform_laws, telegram_bot_admin_panel, telegram_bot_backend | backend, bot, frontend, panel |  |
| LAW-NFT-06 | Panel owner controls, PriceSet=false until set | registered | payments_wallet_ledger, platform_laws, telegram_bot_admin_panel, telegram_bot_backend | backend, bot, frontend, panel | LAW-PANEL-01, LAW-SYNC-01 |
| LAW-NFT-07 | Update broadcast and per-edition admin notice | registered | payments_wallet_ledger, platform_laws, telegram_bot_admin_panel, telegram_bot_backend | backend, bot, frontend, panel |  |
| LAW-NIL-01 | One panel token, versioned sealing, no plaintext secret in snapshots | draft | backend_security_tenancy, platform_frontend_jury | backend, bot, frontend, panel |  |
| LAW-NOSKIP-01 | Read everything, skip nothing, fix differences on the spot | approved | platform_backend_jury, platform_bot_jury, platform_frontend_jury, platform_laws, project_court_24h | backend, bot, frontend, nats, panel | LAW-BOTUI-01, LAW-CI-01, LAW-DIGITS-01, LAW-FE-PERF-01, LAW-GRAPH-01, LAW-MONEY-01, LAW-OBS-01, LAW-PRODUCT-01, LAW-RUN-01, LAW-SOURCE-01, LAW-SUBSCRIPTION-01, LAW-SYNC-01, LAW-TENANT-01, LAW-TEST-01 |
| LAW-OBS-01 | LAW-BACKUP-01 and LAW-TEST-01 — Bounded concurrency, hot-path numbers, trace on the real path, readiness and r | approved | backend_operations_reliability | agent, backend, bot | LAW-BACKUP-01, LAW-CACHE-01, LAW-DAFTAR-01, LAW-FE-PERF-01, LAW-IDEMP-01, LAW-NOSKIP-01, LAW-PANEL-01, LAW-PRIVACY-01, LAW-QUEUE-01, LAW-RUN-01, LAW-TENANT-01, LAW-TEST-01 |
| LAW-PANEL-01 | Panel design | approved | design_system, frontend_design_ux, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone | frontend, panel | LAW-API-01, LAW-BOTUI-01, LAW-CI-01, LAW-CREATE-01, LAW-DIGITS-01, LAW-FE-A11Y-01, LAW-FE-CACHE-01, LAW-FE-CARD-01, LAW-FE-CONFIRM-01, LAW-FE-DEMO-01, LAW-FE-I18N-01, LAW-FE-PERF-01, LAW-FE-ROUTE-01, LAW-FE-STATE-01, LAW-MONEY-01, LAW-NOSKIP-01, LAW-PAY-01, LAW-PRIVACY-01, LAW-RUN-01, LAW-SOURCE-01, LAW-SYNC-01, LAW-TENANT-01, LAW-TEST-01 |
| LAW-PANELGEN-01 | کامپوننت واقعی، نه لایه نام‌گذاری — Real components, not a naming layer | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-02 | انیمیشن با Motion برای همه — Motion animation for everyone | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-03 | صفحه کامل نه پاپ‌آپ — Full page not popup | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-04 | بدون رفرش و پرش اسکرول — No refresh scroll jump | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-05 | کلیک فضای خالی ناوبری ندارد — Empty-space click does not navigate | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-06 | برچسب کامل و تک‌خطی، بدون بریدگی — Complete single-line labels, no truncation | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-07 | کارت جادار و دکمه هم‌اندازه — Spacious cards and equal buttons | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-08 | منوی کناری دسته‌بندی‌شده درختی — Categorized tree sidebar | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-09 | آیکون و فونت داخلی و پایدار — Internal stable icons and fonts | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-10 | جستجو و فیلتر چسبان و قابل سوایپ — Sticky searchable filter row | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-11 | اکشن ردیف در منوی سه‌نقطه — Row actions in a three-dot menu | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-12 | جدول دسکتاپ واقعی و کارت موبایل — Real desktop table, mobile cards | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-13 | چیدمان واقعی هر اندازه — Real layout for each size | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-14 | راست‌چین و چپ‌چین، رقم انگلیسی، چندزبانه — RTL, LTR, English digits, multilingual | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-15 | توکن معنایی روشن و تیره — Semantic light and dark tokens | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-16 | حالت‌های کامل با راه بازیابی — Complete states with recovery | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-17 | تایید پیامد و دکمه قدیمی — Consequence confirmation and stale actions | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-18 | ماسک داده حساس — Mask sensitive data | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-19 | داده نمایشی وارد حالت عادی نمی‌شود — Demo data never enters normal mode | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-20 | سطح شناور و پاپ‌آپ روی محتوا نمی‌نشیند — Floating surfaces never cover content | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-21 | داشبورد مرکز تصمیم — Dashboard as decision center | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-22 | دامنه جدا، زبان دیداری یکی — Separate domains, one visual language | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-23 | سیستم طراحی مشترک یک بار — Shared design system, built once | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-24 | دسترس‌پذیری، عملکرد و سفر کامل — Accessibility, performance and full journey | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PANELGEN-25 | نشست و امنیت مرورگر پنل — Panel session and browser security | registered | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | frontend, panel |  |
| LAW-PAY-01 | One shared payment path | approved | payments_wallet_ledger, platform_laws, telegram_bot_admin_panel, telegram_bot_backend | backend, bot, frontend | LAW-BOT-PAIDSUB-01, LAW-BOT-PAIDSUB-04, LAW-BOT-SHOPSUPPORT-01, LAW-BOT-SHOPSUPPORT-06, LAW-DIGITS-01, LAW-GRAPH-01, LAW-IDEMP-01, LAW-LEDGER-01, LAW-MONEY-01, LAW-NOSKIP-01, LAW-QUEUE-01, LAW-SOURCE-01, LAW-SUBSCRIPTION-01, LAW-SYNC-01 |
| LAW-PRIVACY-01 | and LAW-WEBPROJ-06 — Real tenant deletion and browser-storage purge on logout (amendment | approved | backend_security_tenancy, platform_laws, telegram_bot_backend | backend, bot, frontend, panel | LAW-BACKUP-01, LAW-CACHE-01, LAW-DAFTAR-01, LAW-FE-CACHE-01, LAW-FE-STATE-01, LAW-GRAPH-01, LAW-IDEMP-01, LAW-LEDGER-01, LAW-MONEY-01, LAW-NIL-01, LAW-NOSKIP-01, LAW-OBS-01, LAW-PANEL-01, LAW-PAY-01, LAW-QUEUE-01, LAW-TENANT-01, LAW-TOKEN-01, LAW-WEBPROJ-06, LAW-WEBPROJ-07 |
| LAW-PRODUCT-01 | LAW-GROWTH-01, LAW-FE-SUPPORT-01 and LAW-PRIVACY-01 — Activation surface, anonymous events, honest demo suppor | approved | platform_frontend_jury, platform_laws, telegram_bot_backend | backend, bot, frontend, panel | LAW-BOTUI-01, LAW-CREATE-01, LAW-DAFTAR-01, LAW-DIGITS-01, LAW-FE-CONFIRM-01, LAW-FE-DEMO-01, LAW-FE-STATE-01, LAW-FE-SUPPORT-01, LAW-FRAUD-01, LAW-GROWTH-01, LAW-MONEY-01, LAW-NOSKIP-01, LAW-PANEL-01, LAW-PRIVACY-01, LAW-SOURCE-01, LAW-SUBSCRIPTION-01, LAW-SYNC-01, LAW-TENANT-01 |
| LAW-QUEUE-01 | and LAW-WEBHOOK-01 — update inbox, event outbox, durable downloader queue | approved | go_service_architecture, nats_contracts_acl, payments_wallet_ledger | backend, bot, nats | LAW-DAFTAR-01, LAW-IDEMP-01, LAW-NATS-02, LAW-PAY-01, LAW-PRIVACY-01, LAW-WEBHOOK-01 |
| LAW-RESEARCH-01 | Secretaries research, court decides, executive builds, inspector approves | registered | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-RESEARCH-02 | Bot census: 18 bots, NFT is a model, games are outside | approved | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-RESEARCH-03 | Mini App decision per bot, never global | approved | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry | LAW-RESEARCH-11 |
| LAW-RESEARCH-04 | Core truth fixes: en, real progress, search, packages, fees | approved | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry | LAW-CREATE-01, LAW-NOSKIP-01, LAW-SYNC-01 |
| LAW-RESEARCH-05 | Money and registry order before any real money | approved | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry | LAW-DAFTAR-01, LAW-NATS-09 |
| LAW-RESEARCH-06 | baseprog connection gate, no fake dependency | approved | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry | LAW-BASEPROG-01, LAW-CACHE-01, LAW-DIGITS-01, LAW-DRAWER-01 |
| LAW-RESEARCH-07 | Group A rulings: shared inbox, P1 fixes, legal gate | approved | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry | LAW-RESEARCH-03 |
| LAW-RESEARCH-08 | Existing bots and PVME: bundles, backup, driver gate | approved | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-RESEARCH-09 | Group B order and external-dependency gates | approved | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry | LAW-MONEY-01 |
| LAW-RESEARCH-10 | Support, Nil, entitlement and expiry backup instantiation | approved | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry | LAW-BACKUP-01, LAW-BACKUP-02 |
| LAW-RESEARCH-11 | NFT production blockers before any market | approved | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry | LAW-PANEL-01 |
| LAW-RESEARCH-12 | Games order, one social rule set, no money promise | approved | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry | LAW-GAME-06, LAW-RESEARCH-03 |
| LAW-RESEARCH-13 | Applied means evidence, inspector gate, honest status | approved | platform_laws, project_court_24h, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-RUN-01 | One reference tree | approved | backend_operations_reliability, go_service_architecture, platform_laws | agent, backend, bot, edge, frontend, nats, panel, registry | LAW-BOTUI-01, LAW-CI-01, LAW-FE-PERF-01, LAW-GRAPH-01, LAW-LEGACY-01, LAW-NOSKIP-01, LAW-PAY-01, LAW-SIGN-01, LAW-SYNC-01, LAW-TEST-01, LAW-WEBPROJ-01 |
| LAW-SEC-01 | هکر دفاعی همیشه حاضر — Always-on defensive hacker | registered | backend_security_tenancy, platform_laws | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-SEC-02 | تست منفی امنیتی و دروازه P0 — Security negative tests and the P0 gate | registered | backend_security_tenancy, platform_laws | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-SERVER-01 | Creator decides, agent executes | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture | agent, backend, edge, panel |  |
| LAW-SERVER-02 | Placement is deterministic arithmetic, a proposal not a promise | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture | agent, backend, edge, panel |  |
| LAW-SERVER-03 | Heartbeat is the truth | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture | agent, backend, edge, panel |  |
| LAW-SERVER-04 | Fixed container template | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture | agent, backend, edge, panel |  |
| LAW-SERVER-05 | Images are pinned by digest | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture | agent, backend, edge, panel | LAW-BACKUP-01, LAW-CI-01, LAW-DAFTAR-01, LAW-PRIVACY-01, LAW-RUN-01, LAW-SERVER-02, LAW-SOURCE-01, LAW-WEBPROJ-01, LAW-WEBPROJ-06, LAW-WEBPROJ-07, LAW-WEBPROJ-08 |
| LAW-SERVER-06 | Upgrade is stop-first with health gate, rollback, and journal | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture | agent, backend, edge, panel |  |
| LAW-SERVER-07 | Server management is operator web | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture | agent, backend, edge, panel | LAW-NATS-03, LAW-SYNC-01 |
| LAW-SERVER-08 | Monitor observes and alerts | approved | backend_operations_reliability, backend_security_tenancy, go_service_architecture | agent, backend, edge, panel |  |
| LAW-SIGN-01 | Identity on both ends of every connection, no derived shared secret (amendment | approved | backend_security_tenancy, nats_contracts_acl | backend, bot, nats | LAW-LEGACY-01, LAW-MONEY-01, LAW-NATS-01, LAW-NATS-04, LAW-TENANT-01, LAW-TOKEN-01 |
| LAW-SOURCE-01 | Inspiration only | registered | code_graph, graphify, inspo_references, landingfolio_references, mobbin_references, open_ui_references, platform_laws, shadcn, telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry |  |
| LAW-SUBSCRIPTION-01 | LAW-WEBPROJ-04 and LAW-WEBPROJ-06 — PriceSet in the panel, end of sample prices on the real path, one console  | approved | payments_wallet_ledger, platform_laws, telegram_bot_backend | backend, bot, frontend, panel | LAW-BASEPROG-01, LAW-BOT-PAIDSUB-06, LAW-BOTUI-01, LAW-FRAUD-01, LAW-GROWTH-01, LAW-IDEMP-01, LAW-LEDGER-01, LAW-MONEY-01, LAW-NOSKIP-01, LAW-PAY-01, LAW-PRIVACY-01, LAW-PRODUCT-01, LAW-SOURCE-01, LAW-SYNC-01, LAW-TENANT-01, LAW-WEBPROJ-01, LAW-WEBPROJ-04, LAW-WEBPROJ-06, LAW-WEBPROJ-07 |
| LAW-SYNC-01 | One truth across web, platform, and bots | registered | platform_backend_jury, platform_bot_jury, platform_frontend_jury, platform_laws | backend, bot, frontend, panel |  |
| LAW-TENANT-01 | Instance isolation | approved | backend_security_tenancy, nats_contracts_acl, postgres_tenant_data | backend, bot, frontend, nats | LAW-API-01, LAW-BACKUP-01, LAW-BASEPROG-01, LAW-CACHE-01, LAW-DAFTAR-01, LAW-FE-CACHE-01, LAW-FE-STATE-01, LAW-IDEMP-01, LAW-LEDGER-01, LAW-MIGRATE-01, LAW-MONEY-01, LAW-NOSKIP-01, LAW-OBS-01, LAW-PANEL-01, LAW-PAY-01, LAW-PRIVACY-01, LAW-RUN-01, LAW-SYNC-01, LAW-TEST-01, LAW-WEBPROJ-02, LAW-WEBPROJ-06 |
| LAW-TENANT-02 | Two Postgres domains: platform single-node, bots cluster per region | registered | backend_security_tenancy, nats_contracts_acl, postgres_tenant_data | backend, bot, frontend, nats | LAW-AGENT-REG-01, LAW-BACKUP-01, LAW-BACKUP-02, LAW-CACHE-01, LAW-TENANT-01 |
| LAW-TEST-01 | LAW-CI-01 and LAW-GRAPH-01 — Behaviour tests, generated counts, machine review (amendment | approved | backend_security_tenancy, interaction_testing, platform_laws, postgres_tenant_data | backend, bot, frontend, panel | LAW-BOTUI-01, LAW-CACHE-01, LAW-CI-01, LAW-DIGITS-01, LAW-FE-A11Y-01, LAW-FE-CACHE-01, LAW-FE-CARD-01, LAW-FE-CONFIRM-01, LAW-FE-DEMO-01, LAW-FE-I18N-01, LAW-FE-PERF-01, LAW-FE-STATE-01, LAW-FRAUD-01, LAW-GRAPH-01, LAW-IDEMP-01, LAW-MONEY-01, LAW-NOSKIP-01, LAW-OBS-01, LAW-PANEL-01, LAW-PAY-01, LAW-PRIVACY-01, LAW-RUN-01, LAW-SIGN-01, LAW-SOURCE-01, LAW-SYNC-01, LAW-TENANT-01, LAW-WEBHOOK-01 |
| LAW-TGACC-01 | Fixed account classes, ownership, isolation | registered | backend_security_tenancy, nats_contracts_acl, platform_laws, telegram_bot_backend | backend, bot, frontend, nats, panel | LAW-TGACC-10 |
| LAW-TGACC-02 | Login secrets only pass through | registered | backend_security_tenancy, nats_contracts_acl, platform_laws, telegram_bot_backend | backend, bot, frontend, nats, panel | LAW-TGACC-10 |
| LAW-TGACC-03 | Raw Telegram session never leaves baseprog tgaccounts | registered | backend_security_tenancy, nats_contracts_acl, platform_laws, telegram_bot_backend | backend, bot, frontend, nats, panel | LAW-TGACC-10 |
| LAW-TGACC-04 | Session system: signed capability, chosen TTL, own key | registered | backend_security_tenancy, nats_contracts_acl, platform_laws, telegram_bot_backend | backend, bot, frontend, nats, panel | LAW-TGACC-10 |
| LAW-TGACC-05 | Bounded actions, ready policies, easy use | registered | backend_security_tenancy, nats_contracts_acl, platform_laws, telegram_bot_backend | backend, bot, frontend, nats, panel | LAW-BOTADMIN-01, LAW-TGACC-10 |
| LAW-TGACC-06 | Flood, rate, health, quarantine | registered | backend_security_tenancy, nats_contracts_acl, platform_laws, telegram_bot_backend | backend, bot, frontend, nats, panel | LAW-TGACC-10 |
| LAW-TGACC-07 | Daftar audit complete, no secret, no private text | registered | backend_security_tenancy, nats_contracts_acl, platform_laws, telegram_bot_backend | backend, bot, frontend, nats, panel | LAW-TGACC-10 |
| LAW-TGACC-08 | Lifecycle and one-time panel redesign | registered | backend_security_tenancy, nats_contracts_acl, platform_laws, telegram_bot_backend | backend, bot, frontend, nats, panel | LAW-TGACC-10 |
| LAW-TGACC-09 | Timed watch subscription, signed correlation code | registered | backend_security_tenancy, nats_contracts_acl, platform_laws, telegram_bot_backend | backend, bot, frontend, nats, panel | LAW-TGACC-10 |
| LAW-TGACC-10 | Telegram accounts belong to baseprog | registered | backend_security_tenancy, nats_contracts_acl, platform_laws, telegram_bot_backend | backend, bot, frontend, nats, panel | LAW-BASEPROG-01, LAW-TGACC-01, LAW-TGACC-03, LAW-TGACC-04, LAW-TGACC-08, LAW-TGACC-09 |
| LAW-TOKEN-01 | and LAW-NIL-01 — one panel token | approved | backend_security_tenancy, telegram_bot_backend | backend, bot | LAW-API-01, LAW-BACKUP-01, LAW-BASEPROG-01, LAW-BOT-ANONCHAT-02, LAW-BOT-ANONCHAT-04, LAW-DAFTAR-01, LAW-EDGE-09, LAW-LEDGER-01, LAW-LEGACY-01, LAW-NATS-07, LAW-NIL-01, LAW-PRIVACY-01, LAW-SIGN-01 |
| LAW-TRAFFIC-01 | Account traffic balance, one global fixed TON price | registered | backend_operations_reliability, nats_contracts_acl, payments_wallet_ledger, platform_frontend_jury, platform_laws, telegram_bot_backend | backend, bot, frontend, nats, panel |  |
| LAW-UNUSED-01 | کد استفاده‌نشده و بی‌قانون — Unused and unlawed code | registered | backend_operations_reliability, code_graph, platform_laws | agent, backend, bot, edge, frontend, nats, panel, registry | LAW-GEN-16 |
| LAW-WEBHOOK-01 | LAW-BOTUI-01 and LAW-FE-CARD-01 — Bot API 10.5 compatibility contract, one text and button budget scan, motion | approved | backend_security_tenancy, telegram_bot_backend | backend, bot, edge | LAW-BOTUI-01, LAW-CREATE-01, LAW-DIGITS-01, LAW-FE-A11Y-01, LAW-FE-CARD-01, LAW-FE-CONFIRM-01, LAW-FE-I18N-01, LAW-FE-PERF-01, LAW-FE-ROUTE-01, LAW-IDEMP-01, LAW-MONEY-01, LAW-NOSKIP-01, LAW-OBS-01, LAW-PANEL-01, LAW-PAY-01, LAW-PRIVACY-01, LAW-QUEUE-01, LAW-SOURCE-01, LAW-SYNC-01, LAW-TEST-01 |
| LAW-WEBPROJ-01 | One reference tree | approved | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | backend, frontend, panel | LAW-NOSKIP-01 |
| LAW-WEBPROJ-02 | Hub proxy: identity is signed per instance, internal address never leaks | approved | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | backend, frontend, panel | LAW-EDGE-02, LAW-NOSKIP-01 |
| LAW-WEBPROJ-03 | Login: Telegram widget or one-time link | approved | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | backend, frontend, panel | LAW-ADS-01, LAW-DAFTAR-01, LAW-DEBIT-01, LAW-DIGITS-01, LAW-FRAUD-01, LAW-GRAPH-01, LAW-IDEMP-01, LAW-LEDGER-01, LAW-LEGACY-01, LAW-MONEY-01, LAW-NOSKIP-01, LAW-OBS-01, LAW-PANEL-01, LAW-PAY-01, LAW-SUBSCRIPTION-01, LAW-SYNC-01, LAW-TENANT-01, LAW-TOKEN-01, LAW-WEBPROJ-04, LAW-WEBPROJ-06 |
| LAW-WEBPROJ-04 | Normal mode is real API | approved | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | backend, frontend, panel | LAW-SYNC-01 |
| LAW-WEBPROJ-05 | English digits, fa/en RTL, no refresh, full pages, phone first | approved | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | backend, frontend, panel | LAW-DIGITS-01, LAW-PANEL-01 |
| LAW-WEBPROJ-06 | Operator pages and customer pages obey the same one-truth rule | approved | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | backend, frontend, panel | LAW-EDGE-06, LAW-NATS-03, LAW-NOSKIP-01, LAW-SERVER-07, LAW-SERVER-08 |
| LAW-WEBPROJ-07 | Support and Nil in the panel are scoped, never an extraction path | approved | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | backend, frontend, panel | LAW-NATS-08, LAW-WEBPROJ-04 |
| LAW-WEBPROJ-08 | Build is embedded, guarded, and verified before it is called done | approved | design_system, frontend_design_ux, frontend_performance, i18n_rtl, impeccable, inspo_references, interaction_testing, landingfolio_references, mobbin_references, motion_animation, open_ui_references, platform_frontend_jury, rtl_mobile_ux, shadcn, shadcn_ui, tailwind_css_ui, verify_web_prototype_on_phone, web_accessibility | backend, frontend, panel | LAW-DRAWER-01 |
| LAW-WEBSEC-01 | Panel web/API security contract | approved | backend_security_tenancy, go_service_architecture, payments_wallet_ledger, platform_frontend_jury, platform_laws | backend, bot, frontend, panel | LAW-NOSKIP-01 |

## فناوری‌ها

| شناسه | عنوان | وضعیت | قانون‌ها |
|---|---|---|---|
| axe-core | axe-core accessibility gate | trial | LAW-FE-A11Y-01 |
| base-ui-vs-radix | Panel component base Base UI or Radix, owner confirms | hold | LAW-PANEL-01, LAW-RUN-01 |
| bot-api-radar | Machine-readable Bot API radar with owner and review date per entry trial | trial | LAW-BOTUI-01, LAW-CI-01, LAW-GRAPH-01 |
| cache-gateway | Cache gateway as the only cache path | adopt | LAW-CACHE-01, LAW-TENANT-01 |
| container-query | Container query trial for cards in narrow columns beside the breakpoint law | trial | LAW-FE-A11Y-01, LAW-FE-CARD-01, LAW-PANEL-01 |
| core-web-vitals | Core Web Vitals budget LCP, INP, CLS | adopt | LAW-FE-PERF-01 |
| deadcode-u1000 | deadcode and U1000 unused code scan with import boundary rules | trial | LAW-LEGACY-01, LAW-RUN-01, LAW-TEST-01 |
| dragonfly | Dragonfly cache, licence question open | hold | LAW-CACHE-01 |
| envelope-encryption | Envelope encryption with DEK, KEK and key_version | adopt | LAW-PRIVACY-01, LAW-TOKEN-01 |
| expand-contract | Expand-contract migrations, concurrent index | adopt | LAW-MIGRATE-01 |
| fetch-metadata | Browser Fetch Metadata and Sec-Fetch-Site origin defence | adopt | LAW-API-01, LAW-EDGE-09, LAW-WEBPROJ-02 |
| flight-recorder | Go Flight Recorder for last-seconds trace | trial | LAW-OBS-01 |
| go-1-25 | Go 1.25 end of support 2026-08-19, radar hold court cycle 2 | hold | LAW-CI-01, LAW-RUN-01, LAW-TEST-01 |
| go-1-26 | Go 1.26 live line, module-by-module upgrade with benchmark | trial | LAW-CI-01, LAW-RUN-01, LAW-TEST-01 |
| go-1-27 | Go 1.27 live line target, exact patch pin, module by module | trial | LAW-CI-01, LAW-RUN-01, LAW-TEST-01 |
| golangci-lint | golangci-lint with staticcheck and gosec | trial | LAW-CI-01 |
| govulncheck | govulncheck reachable-vulnerability gate | adopt | LAW-CI-01 |
| green-tea-gc | Green Tea GC experiment, benchmark-gated only | trial | LAW-OBS-01, LAW-RUN-01 |
| jetstream | NATS JetStream durable consumer, dedupe, replayable DLQ | adopt | LAW-NATS-02, LAW-QUEUE-01 |
| json-v2 | Go json v2 compatibility trial with benchmark and review date | trial | LAW-API-01, LAW-RUN-01, LAW-TEST-01 |
| k6 | k6 local load test with thresholds, report first | trial | LAW-CACHE-01, LAW-TEST-01 |
| keyset-pagination | Keyset pagination on (created_at, id) | adopt | LAW-API-01, LAW-TENANT-01 |
| local-bot-api-server | Local Bot API server for large file upload held for owner cost decision | hold | LAW-BOTUI-01, LAW-CACHE-01, LAW-TENANT-01 |
| motion-reduced-motion | Motion reducedMotion=user with motion budget | adopt | LAW-FE-A11Y-01, LAW-PANEL-01 |
| mutation-diff | Mutation testing on changed lines of money tenant callback packages | trial | LAW-CI-01, LAW-PAY-01, LAW-TENANT-01, LAW-TEST-01 |
| nkey-per-instance | NKey identity per service and per instance | adopt | LAW-NATS-02, LAW-SIGN-01, LAW-TENANT-01 |
| opentelemetry | OpenTelemetry trace, metric, log with semconv | trial | LAW-OBS-01 |
| pg-trgm | Postgres trigram index trial for normalized music search title artist album | trial | LAW-MIGRATE-01, LAW-OBS-01, LAW-TENANT-01 |
| playwright | Playwright visual regression at 390, 768, 1440 | trial | LAW-FE-A11Y-01, LAW-PANEL-01, LAW-TEST-01 |
| pprof | pprof on internal operator-only endpoint | adopt | LAW-OBS-01 |
| property-rapid | Property testing on integer money idempotency callback parser invariants | trial | LAW-IDEMP-01, LAW-PAY-01, LAW-TEST-01 |
| react-19 | React 19 exact security patch pin on reference panel tree | trial | LAW-FE-PERF-01, LAW-PANEL-01, LAW-RUN-01 |
| react-activity | React Activity trial on one tabbed page, draft and scroll kept | trial | LAW-FE-PERF-01, LAW-FE-ROUTE-01, LAW-FE-STATE-01, LAW-PANEL-01 |
| react-compiler | React Compiler, profile-gated trial only | trial | LAW-FE-PERF-01 |
| renovate | Renovate grouped dependency updates trial with digest pinning | trial | LAW-CI-01, LAW-RUN-01, LAW-SERVER-05 |
| safe-fetcher | One shared safe-fetcher for user URLs, dial-time IP check | adopt | LAW-EDGE-09, LAW-SERVER-04, LAW-TENANT-01 |
| sbom-cosign | SBOM, image digest and cosign signature before install | trial | LAW-CI-01, LAW-RUN-01, LAW-SERVER-05 |
| sbom-provenance | SBOM and provenance bound to the shipped binary digest trial | trial | LAW-CI-01, LAW-RUN-01, LAW-SOURCE-01 |
| singleflight | Singleflight and bounded workers with backpressure | adopt | LAW-CACHE-01, LAW-OBS-01, LAW-TENANT-01 |
| synctest | Fake-clock testing for retry expiry grace and retry_after | trial | LAW-BOTUI-01, LAW-IDEMP-01, LAW-TEST-01 |
| tanstack-query | TanStack Query server state, one low-risk section trial only | trial | LAW-API-01, LAW-FE-PERF-01, LAW-FE-STATE-01 |
| telegram-bot-api-10-5 | Telegram Bot API 10.5 in shared kit client | adopt | LAW-BOTUI-01, LAW-CREATE-01, LAW-WEBHOOK-01 |
| telegram-stars | Telegram Stars for digital goods, owner legal decision open | hold | LAW-MONEY-01, LAW-PAY-01, LAW-PRIVACY-01 |
| transactional-outbox | Transactional outbox and inbox | adopt | LAW-IDEMP-01, LAW-QUEUE-01 |
| uuid-stdlib | Go standard library uuid trial with review date | trial | LAW-RUN-01, LAW-TEST-01 |
| view-transition | View Transition trial for panel page change with motion budget | trial | LAW-FE-A11Y-01, LAW-FE-PERF-01, LAW-PANEL-01 |
| vite-8-rolldown | Vite 8 with Rolldown trial behind panel performance budget | trial | LAW-CI-01, LAW-FE-PERF-01, LAW-PANEL-01 |
| vitest-browser-mode | Vitest browser mode trial for one component test path | trial | LAW-FE-A11Y-01, LAW-PANEL-01, LAW-TEST-01 |
| wcag-2-2 | WCAG 2.2 AA panel standard | adopt | LAW-FE-A11Y-01, LAW-PANEL-01 |
| web-vitals | web-vitals library trial for INP, LCP and CLS with BFCache and visibility edges | trial | LAW-FE-PERF-01, LAW-PANEL-01, LAW-PRIVACY-01 |

## ایده‌ها

| شناسه | عنوان | وضعیت | قانون‌ها |
|---|---|---|---|
| abortable-load-layer | Abortable deduplicating panel request layer with freshness stamp | adopt | LAW-FE-CACHE-01, LAW-FE-STATE-01, LAW-PANEL-01 |
| activation-checklist | Activation checklist 3 to 5 steps, time to first value | adopt | LAW-PRODUCT-01 |
| anonymous-product-events | Closed anonymous product event list with no user text and no raw Telegram id feeding the experiment gate | adopt | LAW-GROWTH-01, LAW-PRIVACY-01, LAW-PRODUCT-01 |
| bounded-worker | Bounded workers, backpressure and deadlines everywhere | adopt | LAW-CACHE-01, LAW-OBS-01, LAW-TENANT-01 |
| cert-fingerprint-pin | Customer VPN panel certificate fingerprint pin with rotation process | trial | LAW-BOT-VPN-02, LAW-EDGE-09, LAW-TOKEN-01 |
| code-review-checklist | Court code-review checklist with evidence per item | adopt | LAW-CI-01, LAW-NOSKIP-01, LAW-PAY-01, LAW-TENANT-01 |
| connection-budget | Per-instance database connection budget | adopt | LAW-TENANT-01 |
| golden-journey | Golden fa and en button journey per bot with fake Telegram server | adopt | LAW-BOTUI-01, LAW-DIGITS-01, LAW-FE-I18N-01, LAW-TEST-01 |
| industry-template-demo | Industry template with labelled live demo instead of cash referral | adopt | LAW-FE-DEMO-01, LAW-GROWTH-01, LAW-PRODUCT-01 |
| mutation-contract | One form mutation contract with stable idempotency key, abort, timeout and field-bound errors | adopt | LAW-API-01, LAW-FE-STATE-01, LAW-IDEMP-01, LAW-PANEL-01 |
| per-chat-ordering | Per-chat ordered parallel update processing with bounded workers | adopt | LAW-IDEMP-01, LAW-OBS-01, LAW-TENANT-01 |
| risk-score | Risk score and rate caps on money and ads paths | trial | LAW-MONEY-01, LAW-PAY-01, LAW-SIGN-01 |
| sale-gate-checklist | Sale gate checklist in the graph, no sale before P0 closure | adopt | LAW-GRAPH-01, LAW-MONEY-01, LAW-RUN-01, LAW-SUBSCRIPTION-01 |
| shared-callback-template | Shared signed callback template in kit with callback data budget | adopt | LAW-BOTUI-01, LAW-SIGN-01, LAW-TEST-01 |
| signed-short-link | Short-lived signed revocable link for public CDN files | adopt | LAW-EDGE-09, LAW-TENANT-01, LAW-TOKEN-01 |
| subscription-experiment-ledger | Subscription growth experiment ledger with control group before any referral | adopt | LAW-FRAUD-01, LAW-GROWTH-01, LAW-MONEY-01 |
| subscription-growth-loop | Subscription growth loop without intermediary | adopt | LAW-GROWTH-01, LAW-MONEY-01 |
| typed-message-catalog | Typed panel message catalog so a missing i18n key fails typecheck | adopt | LAW-DIGITS-01, LAW-FE-I18N-01, LAW-SYNC-01 |
| update-inbox | Durable Telegram update inbox with dedupe before offset acknowledgement | adopt | LAW-IDEMP-01, LAW-QUEUE-01, LAW-WEBHOOK-01 |
| versioned-price-catalog | Versioned immutable price catalog, one PriceSet | adopt | LAW-PAY-01, LAW-SUBSCRIPTION-01 |

## نوع‌های گزارش

| شناسه | عنوان | وضعیت | قانون‌ها |
|---|---|---|---|
| activation-events | Activation funnel aggregate events, no message text | adopt | LAW-PRIVACY-01, LAW-PRODUCT-01 |
| admin-panel-matrix | Admin panel matrix per bot against LAW-BOTADMIN-01 with inspector approval per bot | adopt | LAW-BOTADMIN-01, LAW-BOTUI-01, LAW-DAFTAR-01, LAW-PANEL-01 |
| adr-runbook | Architecture decision record and runbook per section with compiling examples | adopt | LAW-GRAPH-01, LAW-NOSKIP-01, LAW-RUN-01 |
| aria-snapshot | ARIA structural snapshot and axe report at 390, 768, 1440 | adopt | LAW-FE-A11Y-01, LAW-PANEL-01, LAW-TEST-01 |
| bot-api-capability-matrix | Bot API capability matrix per bot with unknown update tolerance | adopt | LAW-BOTUI-01, LAW-CREATE-01, LAW-WEBHOOK-01 |
| bot-journey-parity | Generated web Creator bot journey parity matrix for all 17 bots | adopt | LAW-BOTUI-01, LAW-PRODUCT-01, LAW-SYNC-01 |
| breakpoint-inventory | Generated breakpoint inventory for panel CSS hooks and tablet law | adopt | LAW-FE-A11Y-01, LAW-FE-ROUTE-01, LAW-PANEL-01 |
| bundle-budget | Bundle budget per route group with content hash and local INP measurement | adopt | LAW-FE-PERF-01, LAW-PANEL-01, LAW-RUN-01 |
| code-review | Code review report with checklist evidence | adopt | LAW-CI-01, LAW-NOSKIP-01 |
| compliance-checklist-17-bots | Telegram compliance checklist for all 17 bots | adopt | LAW-PAY-01, LAW-PRIVACY-01 |
| contract-replay | NATS and HTTP contract tests with anonymised recorded update replay | adopt | LAW-API-01, LAW-NATS-01, LAW-TEST-01 |
| daily-reconciliation | Daily ledger reconciliation against botpay and TON | adopt | LAW-LEDGER-01, LAW-PAY-01 |
| design-visual-critique | Visual design critique screenshots 390, 768, 1440 | adopt | LAW-FE-A11Y-01, LAW-FE-CARD-01, LAW-PANEL-01 |
| docs-health | Documentation health: digits, links, governing law header | adopt | LAW-DIGITS-01, LAW-GRAPH-01, LAW-SYNC-01 |
| duplication-count | Duplicate file group count before and after refactor | adopt | LAW-LEGACY-01, LAW-RUN-01, LAW-SYNC-01 |
| endpoint-limits | Endpoint and subject inventory with timeout cap and deadline per entry | adopt | LAW-API-01, LAW-BASEPROG-01, LAW-NATS-06 |
| failure-restore-drill | Failure injection and restore drill with timings | adopt | LAW-BACKUP-01, LAW-OBS-01, LAW-RUN-01 |
| first-value-definition | First-value definition and journey acceptance pack per bot | adopt | LAW-CREATE-01, LAW-PRODUCT-01, LAW-SUBSCRIPTION-01 |
| flaky-test-history | Test result history and flaky quarantine with owner and deadline | adopt | LAW-CI-01, LAW-TEST-01 |
| flood-queue-ledger | Flood and send queue ledger per bot with per-chat and per-instance fairness | adopt | LAW-BOTUI-01, LAW-FRAUD-01, LAW-OBS-01 |
| fraud-caps | Anti-fraud cap breaches and unsigned event rejections | adopt | LAW-DAFTAR-01, LAW-FRAUD-01, LAW-SIGN-01 |
| frontend-contract-adoption | Frontend contract adoption counters: unwired forms, baseline burn-down, outside-i18n text per cycle | adopt | LAW-FE-STATE-01, LAW-PANEL-01, LAW-TEST-01 |
| fuzz-property-targets | Fuzz and property target list per bot with written invariant and crasher ledger | adopt | LAW-FRAUD-01, LAW-TENANT-01, LAW-TEST-01 |
| graph-query-proof | Persian and English graph query proof per cycle | adopt | LAW-GRAPH-01, LAW-NOSKIP-01 |
| growth-experiment | Growth experiment report judged by activation and renewal with control group | adopt | LAW-FRAUD-01, LAW-GROWTH-01, LAW-PRIVACY-01 |
| hot-path-benchmark | Hot-path benchmark before and after | adopt | LAW-OBS-01, LAW-RUN-01 |
| identity-key-inventory | Identity and key inventory per instance role and subject allow-list | adopt | LAW-NATS-01, LAW-SIGN-01, LAW-TOKEN-01 |
| inspector-approval | Inspector approval gate after every applied part with 10 to 15 programmer, penetration and security specialists | adopt | LAW-GRAPH-01, LAW-NOSKIP-01, LAW-TEST-01 |
| intermediary-paths-inventory | Escrow and refund paths outside ads inventory | adopt | LAW-MONEY-01, LAW-SIGN-01 |
| journey-state | Server journey state per instance rendered as checklist and next-step card | adopt | LAW-CREATE-01, LAW-PRODUCT-01, LAW-SUBSCRIPTION-01 |
| known-limitations-release-notes | Known limitations ledger and release notes per bot generated from the laws | adopt | LAW-GRAPH-01, LAW-NOSKIP-01, LAW-SYNC-01 |
| law-diff-coverage | Coverage by governing law and diff never one global percentage | adopt | LAW-CI-01, LAW-NOSKIP-01, LAW-TEST-01 |
| law-test-matrix | Law to proving-test matrix | adopt | LAW-GRAPH-01, LAW-NOSKIP-01, LAW-TEST-01 |
| legal-gate | Per-bot legal gate from server catalog capability terms privacy paysupport refund consent | adopt | LAW-PAY-01, LAW-PRIVACY-01, LAW-SUBSCRIPTION-01 |
| living-mutant | Living mutant report from diff-scoped mutation runs | adopt | LAW-CI-01, LAW-TEST-01 |
| local-load | Local load report with p95 and error rate | adopt | LAW-OBS-01, LAW-TEST-01 |
| migration-witness | Migration witness with duration concurrent index and rollback evidence | adopt | LAW-BACKUP-01, LAW-MIGRATE-01, LAW-RUN-01 |
| money-path-inventory | Money path inventory proving one shared kit payments and botpay path | adopt | LAW-LEDGER-01, LAW-MONEY-01, LAW-PAY-01 |
| panel-motion-inventory | Panel motion inventory transform and opacity only with reduced-motion equivalent | adopt | LAW-FE-A11Y-01, LAW-FE-PERF-01, LAW-PANEL-01 |
| query-plan-measurement | Query plan measurement before RLS policy or index change | adopt | LAW-MIGRATE-01, LAW-OBS-01, LAW-TENANT-01 |
| release-evidence | Release evidence: digest, SBOM, signature, running commit | adopt | LAW-CI-01, LAW-RUN-01, LAW-SERVER-05 |
| rework-witness | Rework witness for cycles 1 to 8: built, wired, route-tested and inspector-approved columns per proposal | adopt | LAW-GRAPH-01, LAW-NOSKIP-01, LAW-TEST-01 |
| rls-matrix | RLS matrix per tenant table | adopt | LAW-TENANT-01, LAW-TEST-01 |
| sale-gate | Sale gate evidence per checklist item | adopt | LAW-GRAPH-01, LAW-SUBSCRIPTION-01 |
| secret-leak-scan | Secret leak scan of config responses list responses and logs each cycle | adopt | LAW-BASEPROG-01, LAW-PRIVACY-01, LAW-TOKEN-01 |
| section-sale-gate | Sale gate evidence per section with owner law and test per item | adopt | LAW-GRAPH-01, LAW-MONEY-01, LAW-RUN-01, LAW-SUBSCRIPTION-01 |
| session-inventory | Panel session inventory with revocation, idle cap and step-up proof | adopt | LAW-DAFTAR-01, LAW-TOKEN-01, LAW-WEBPROJ-03 |
| shell-layout-baseline | Panel shell layout baseline rail content scroll-padding focus return shortcuts | adopt | LAW-FE-A11Y-01, LAW-FE-ROUTE-01, LAW-PANEL-01 |
| skip-ledger-fake-harness | Skip ledger with owner and deadline and shared versioned fake Telegram and TON harness | adopt | LAW-BOTUI-01, LAW-PAY-01, LAW-TEST-01 |
| storage-key-inventory | Browser storage key inventory holding no secret and no second truth | adopt | LAW-BOTUI-01, LAW-FE-CACHE-01, LAW-SYNC-01 |
| subject-acl-equality | Subject and ACL equality proof generated from one list with closed product names | adopt | LAW-NATS-01, LAW-NATSACL-01, LAW-PAY-01 |
| subject-acl-inventory | Subject and ACL inventory, legacy removal count | adopt | LAW-LEGACY-01, LAW-NATS-05, LAW-SIGN-01 |
| support-sla-csat | Support SLA and CSAT report | adopt | LAW-FE-SUPPORT-01 |
| tenant-deletion | Tenant and user deletion proof across services and backup | adopt | LAW-BACKUP-01, LAW-PRIVACY-01 |
| text-button-matrix | Text and button matrix per bot, fa and en keys | adopt | LAW-BOTUI-01, LAW-DIGITS-01, LAW-FE-I18N-01 |
| update-delivery-proof | Update delivery proof: kill restart dedupe and callback answer evidence | adopt | LAW-QUEUE-01, LAW-TEST-01, LAW-WEBHOOK-01 |
| version-reference-matrix | Go version and reference-tree matrix | adopt | LAW-CI-01, LAW-RUN-01 |
| webhook-proof-ledger | Webhook proof ledger per bot secret allowed updates dedupe negative test | adopt | LAW-BOTUI-01, LAW-TENANT-01, LAW-TEST-01, LAW-WEBHOOK-01 |

## وصل قانون به ربات/وب و ارجاع‌ها (graph-app)

| قانون | نوع | مقصد | جا/فایل | یادداشت |
|---|---|---|---|---|
| LAW-BOT-ADS-01 | law_bot | تبلیغات پلتفرم |  |  |
| LAW-BOT-ADS-02 | law_bot | تبلیغات پلتفرم |  |  |
| LAW-BOT-ADS-03 | law_bot | تبلیغات پلتفرم |  |  |
| LAW-BOT-ADS-04 | law_bot | تبلیغات پلتفرم |  |  |
| LAW-BOT-ADS-05 | law_bot | تبلیغات پلتفرم |  |  |
| LAW-BOT-ADS-06 | law_bot | تبلیغات پلتفرم |  |  |
| LAW-BOT-ADS-07 | law_bot | تبلیغات پلتفرم |  |  |
| LAW-BOT-AICREDIT-01 | law_bot | هوش مصنوعی اعتباری |  |  |
| LAW-BOT-AICREDIT-02 | law_bot | هوش مصنوعی اعتباری |  |  |
| LAW-BOT-AICREDIT-03 | law_bot | هوش مصنوعی اعتباری |  |  |
| LAW-BOT-AICREDIT-04 | law_bot | هوش مصنوعی اعتباری |  |  |
| LAW-BOT-AICREDIT-05 | law_bot | هوش مصنوعی اعتباری |  |  |
| LAW-BOT-AICREDIT-06 | law_bot | هوش مصنوعی اعتباری |  |  |
| LAW-BOT-AICREDIT-07 | law_bot | هوش مصنوعی اعتباری |  |  |
| LAW-BOT-AICREDIT-08 | law_bot | هوش مصنوعی اعتباری |  |  |
| LAW-BOT-ANONCHAT-01 | law_bot | صندوق پیام ناشناس |  |  |
| LAW-BOT-ANONCHAT-02 | law_bot | صندوق پیام ناشناس |  |  |
| LAW-BOT-ANONCHAT-03 | law_bot | صندوق پیام ناشناس |  |  |
| LAW-BOT-ANONCHAT-04 | law_bot | صندوق پیام ناشناس |  |  |
| LAW-BOT-ANONCHAT-05 | law_bot | صندوق پیام ناشناس |  |  |
| LAW-BOT-ANONCHAT-06 | law_bot | صندوق پیام ناشناس |  |  |
| LAW-BOT-ANONCHAT-07 | law_bot | صندوق پیام ناشناس |  |  |
| LAW-BOT-CHANNELPOST-01 | law_bot | مدیریت کانال |  |  |
| LAW-BOT-CHANNELPOST-02 | law_bot | مدیریت کانال |  |  |
| LAW-BOT-CHANNELPOST-03 | law_bot | مدیریت کانال |  |  |
| LAW-BOT-CHANNELPOST-04 | law_bot | مدیریت کانال |  |  |
| LAW-BOT-CHANNELPOST-05 | law_bot | مدیریت کانال |  |  |
| LAW-BOT-CHANNELPOST-06 | law_bot | مدیریت کانال |  |  |
| LAW-BOT-CREATOR-01 | law_bot | کریتور |  |  |
| LAW-BOT-CREATOR-02 | law_bot | کریتور |  |  |
| LAW-BOT-CREATOR-03 | law_bot | کریتور |  |  |
| LAW-BOT-CREATOR-04 | law_bot | کریتور |  |  |
| LAW-BOT-CREATOR-05 | law_bot | کریتور |  |  |
| LAW-BOT-CREATOR-06 | law_bot | کریتور |  |  |
| LAW-BOT-CREATOR-07 | law_bot | کریتور |  |  |
| LAW-BOT-DIGITALSHOP-01 | law_bot | فروشگاه کالای دیجیتال |  |  |
| LAW-BOT-DIGITALSHOP-02 | law_bot | فروشگاه کالای دیجیتال |  |  |
| LAW-BOT-DIGITALSHOP-03 | law_bot | فروشگاه کالای دیجیتال |  |  |
| LAW-BOT-DIGITALSHOP-04 | law_bot | فروشگاه کالای دیجیتال |  |  |
| LAW-BOT-DIGITALSHOP-05 | law_bot | فروشگاه کالای دیجیتال |  |  |
| LAW-BOT-DIGITALSHOP-06 | law_bot | فروشگاه کالای دیجیتال |  |  |
| LAW-BOT-DIGITALSHOP-07 | law_bot | فروشگاه کالای دیجیتال |  |  |
| LAW-BOT-DIGITALSHOP-08 | law_bot | فروشگاه کالای دیجیتال |  |  |
| LAW-BOT-DOWNLOADER-01 | law_bot | دانلودر |  |  |
| LAW-BOT-DOWNLOADER-02 | law_bot | دانلودر |  |  |
| LAW-BOT-DOWNLOADER-03 | law_bot | دانلودر |  |  |
| LAW-BOT-DOWNLOADER-04 | law_bot | دانلودر |  |  |
| LAW-BOT-DOWNLOADER-05 | law_bot | دانلودر |  |  |
| LAW-BOT-DOWNLOADER-06 | law_bot | دانلودر |  |  |
| LAW-BOT-DOWNLOADER-07 | law_bot | دانلودر |  |  |
| LAW-BOT-DOWNLOADER-08 | law_bot | دانلودر |  |  |
| LAW-BOT-GIVEAWAY-01 | law_bot | قرعه‌کشی دعوت |  |  |
| LAW-BOT-GIVEAWAY-02 | law_bot | قرعه‌کشی دعوت |  |  |
| LAW-BOT-GIVEAWAY-03 | law_bot | قرعه‌کشی دعوت |  |  |
| LAW-BOT-GIVEAWAY-04 | law_bot | قرعه‌کشی دعوت |  |  |
| LAW-BOT-GIVEAWAY-05 | law_bot | قرعه‌کشی دعوت |  |  |
| LAW-BOT-GIVEAWAY-06 | law_bot | قرعه‌کشی دعوت |  |  |
| LAW-BOT-GIVEAWAY-07 | law_bot | قرعه‌کشی دعوت |  |  |
| LAW-BOT-GIVEAWAY-08 | law_bot | قرعه‌کشی دعوت |  |  |
| LAW-BOT-GUARDIAN-01 | law_bot | محافظ |  |  |
| LAW-BOT-GUARDIAN-02 | law_bot | محافظ |  |  |
| LAW-BOT-GUARDIAN-03 | law_bot | محافظ |  |  |
| LAW-BOT-GUARDIAN-04 | law_bot | محافظ |  |  |
| LAW-BOT-GUARDIAN-05 | law_bot | محافظ |  |  |
| LAW-BOT-GUARDIAN-06 | law_bot | محافظ |  |  |
| LAW-BOT-MEMBER-01 | law_bot | ممبر |  |  |
| LAW-BOT-MEMBER-02 | law_bot | ممبر |  |  |
| LAW-BOT-MEMBER-03 | law_bot | ممبر |  |  |
| LAW-BOT-MEMBER-04 | law_bot | ممبر |  |  |
| LAW-BOT-MEMBER-05 | law_bot | ممبر |  |  |
| LAW-BOT-MEMBER-06 | law_bot | ممبر |  |  |
| LAW-BOT-MUSICBOT-01 | law_bot | موسیقی |  |  |
| LAW-BOT-MUSICBOT-02 | law_bot | موسیقی |  |  |
| LAW-BOT-MUSICBOT-03 | law_bot | موسیقی |  |  |
| LAW-BOT-MUSICBOT-04 | law_bot | موسیقی |  |  |
| LAW-BOT-MUSICBOT-05 | law_bot | موسیقی |  |  |
| LAW-BOT-MUSICBOT-06 | law_bot | موسیقی |  |  |
| LAW-BOT-MUSICBOT-07 | law_bot | موسیقی |  |  |
| LAW-BOT-MUSICBOT-08 | law_bot | موسیقی |  |  |
| LAW-BOT-PAIDSUB-01 | law_bot | اشتراک کانال خصوصی |  |  |
| LAW-BOT-PAIDSUB-02 | law_bot | اشتراک کانال خصوصی |  |  |
| LAW-BOT-PAIDSUB-03 | law_bot | اشتراک کانال خصوصی |  |  |
| LAW-BOT-PAIDSUB-04 | law_bot | اشتراک کانال خصوصی |  |  |
| LAW-BOT-PAIDSUB-05 | law_bot | اشتراک کانال خصوصی |  |  |
| LAW-BOT-PAIDSUB-06 | law_bot | اشتراک کانال خصوصی |  |  |
| LAW-BOT-PAIDSUB-07 | law_bot | اشتراک کانال خصوصی |  |  |
| LAW-BOT-PROMO-01 | law_bot | تبلیغات مشتری |  |  |
| LAW-BOT-PROMO-02 | law_bot | تبلیغات مشتری |  |  |
| LAW-BOT-PROMO-03 | law_bot | تبلیغات مشتری |  |  |
| LAW-BOT-PROMO-04 | law_bot | تبلیغات مشتری |  |  |
| LAW-BOT-PROMO-05 | law_bot | تبلیغات مشتری |  |  |
| LAW-BOT-PROMO-06 | law_bot | تبلیغات مشتری |  |  |
| LAW-BOT-PVME-01 | law_bot | پی‌وی من |  |  |
| LAW-BOT-PVME-02 | law_bot | پی‌وی من |  |  |
| LAW-BOT-PVME-03 | law_bot | پی‌وی من |  |  |
| LAW-BOT-PVME-04 | law_bot | پی‌وی من |  |  |
| LAW-BOT-PVME-05 | law_bot | پی‌وی من |  |  |
| LAW-BOT-PVME-06 | law_bot | پی‌وی من |  |  |
| LAW-BOT-PVME-07 | law_bot | پی‌وی من |  |  |
| LAW-BOT-PVME-08 | law_bot | پی‌وی من |  |  |
| LAW-BOT-SHOPSUPPORT-01 | law_bot | فروشگاه و پشتیبانی |  |  |
| LAW-BOT-SHOPSUPPORT-02 | law_bot | فروشگاه و پشتیبانی |  |  |
| LAW-BOT-SHOPSUPPORT-03 | law_bot | فروشگاه و پشتیبانی |  |  |
| LAW-BOT-SHOPSUPPORT-04 | law_bot | فروشگاه و پشتیبانی |  |  |
| LAW-BOT-SHOPSUPPORT-05 | law_bot | فروشگاه و پشتیبانی |  |  |
| LAW-BOT-SHOPSUPPORT-06 | law_bot | فروشگاه و پشتیبانی |  |  |
| LAW-BOT-SHOPSUPPORT-07 | law_bot | فروشگاه و پشتیبانی |  |  |
| LAW-BOT-UPLOADER-01 | law_bot | آپلودر |  |  |
| LAW-BOT-UPLOADER-02 | law_bot | آپلودر |  |  |
| LAW-BOT-UPLOADER-03 | law_bot | آپلودر |  |  |
| LAW-BOT-UPLOADER-04 | law_bot | آپلودر |  |  |
| LAW-BOT-UPLOADER-05 | law_bot | آپلودر |  |  |
| LAW-BOT-UPLOADER-06 | law_bot | آپلودر |  |  |
| LAW-BOT-VPN-01 | law_bot | فروش VPN |  |  |
| LAW-BOT-VPN-02 | law_bot | فروش VPN |  |  |
| LAW-BOT-VPN-03 | law_bot | فروش VPN |  |  |
| LAW-BOT-VPN-04 | law_bot | فروش VPN |  |  |
| LAW-BOT-VPN-05 | law_bot | فروش VPN |  |  |
| LAW-BOT-VPN-06 | law_bot | فروش VPN |  |  |
| LAW-BOT-VPN-07 | law_bot | فروش VPN |  |  |
| LAW-BOT-VPN-08 | law_bot | فروش VPN |  |  |
| LAW-BOT-VPN-09 | law_bot | فروش VPN |  |  |
| LAW-BOT-VPN-10 | law_bot | فروش VPN |  |  |
| LAW-BOT-VPN-11 | law_bot | فروش VPN |  |  |
| LAW-BOT-WALLET-01 | law_bot | کیف پول |  |  |
| LAW-BOT-WALLET-02 | law_bot | کیف پول |  |  |
| LAW-BOT-WALLET-03 | law_bot | کیف پول |  |  |
| LAW-BOT-WALLET-04 | law_bot | کیف پول |  |  |
| LAW-BOT-WALLET-05 | law_bot | کیف پول |  |  |
| LAW-BOT-WALLET-06 | law_bot | کیف پول |  |  |
| LAW-BOT-WALLET-07 | law_bot | کیف پول |  |  |

## استثناها

- LAW-ADS-REG-01 -> LAW-BOT-ADS-01: intermediary exception is only these two ads event types (LAW-BOT-ADS-02);
- LAW-ADS-REG-01 -> LAW-BOT-ADS-02: intermediary exception is only these two ads event types (LAW-BOT-ADS-02);
- LAW-ADS-REG-01 -> bot: intermediary exception is only these two ads event types (LAW-BOT-ADS-02);
- LAW-AGENT-REG-01 -> registry: caps; exception or non-root owed). Court: chief/backend/frontend/
- LAW-API-01 -> LAW-BOT-ADS-01: URLs require https or a named local exception with a startup warning; ads
- LAW-API-01 -> bot: URLs require https or a named local exception with a startup warning; ads
- LAW-API-01 -> registry: law reference and the advertising exception; old debt is counted in a
- LAW-BOT-VPN-08 -> registry: - Keywords: استثنای TLS پنل مشتری، گواهی خودامضا، pin اثر انگشت، SSRF مقصد داخلی، توکن اشتراک hash sealed، هویت نمونه VPN | customer panel TLS exception, self-signed certificate pin, SSRF internal des
- LAW-BOTADMIN-01 -> registry: silence is not an exception. Always: dashboard stats (user, message
- LAW-CACHE-01 -> registry: written exception for separate instances stay owner decisions; the
- LAW-CI-01 -> registry: each: upgrade, archive, or reasoned exception; no web stays verdictless.
- LAW-DAFTAR-01 -> registry: standing rule, why and exceptions are LAW-DAFTAR-01 in `LAWS.md`.
- LAW-DBSEC-01 -> LAW-TENANT-01: - LAW-DBSEC-01 to 06 extend LAW-TENANT-01 and LAW-TENANT-02; no database exception
- LAW-DBSEC-01 -> LAW-TENANT-02: - LAW-DBSEC-01 to 06 extend LAW-TENANT-01 and LAW-TENANT-02; no database exception
- LAW-DBSEC-03 -> LAW-DBSEC-06: exists without the written exception form of LAW-DBSEC-03 and LAW-DBSEC-06.
- LAW-DBSEC-03 -> registry: - Exception: Only explicit in the project law with reason, court approver, compensating control, maximum duration and review date; after the review date the exception expires and the law applies in fu
- LAW-DBSEC-06 -> registry: - Exception: Only explicit in the project law with reason, court approver, compensating control, maximum duration and review date; after the review date the exception expires and the law applies in fu
- LAW-EXTCONN-01 -> registry: - Rule (EN): Every kind of external connection without exception is under the security law; owner, purpose and data in and out are registered, only necessary data and least privilege are sent, and an 
- LAW-FE-CARD-01 -> registry: exceptions in the laws registry.
- LAW-FE-I18N-01 -> registry: exceptions. Incomplete en stays honestly labelled.
- LAW-FILEPKG-01 -> registry: - Exception: Only explicit in the project law with reason, court approver, compensating control, maximum duration and review date; after the review date the exception expires and the law applies in fu
- LAW-FILEPKG-02 -> registry: - Exception: Explicit exception under this law, approved by the court above on 2026-12-31. Reason: physically deleting the mirror today requires renaming the three Go modules to real repository paths,
- LAW-FILEPKG-03 -> registry: - Exception: Only explicit in the project law with reason, court approver, compensating control, maximum duration and review date; after the review date the exception expires and the law applies in fu
- LAW-FILEPKG-04 -> registry: - Exception: Only explicit in the project law with reason, court approver, compensating control, maximum duration and review date; after the review date the exception expires and the law applies in fu
- LAW-FRAUD-01 -> registry: is removed, or it carries an explicit owner exception; there is no third
- LAW-GAME-06 -> registry: explicitly approves an exception with legal review. TON Connect is
- LAW-GEN-15 -> registry: - Rule (EN): Laws and explanations inside this pack are entirely in English so they are identical and precise in every language and for every model. Reports to the user are in the user's own language.
- LAW-GRAPH-01 -> LAW-BOT-ADS-01: ads exception turns red; legacy debt is a counted baseline and only fresh debt
- LAW-GRAPH-01 -> bot: ads exception turns red; legacy debt is a counted baseline and only fresh debt
- LAW-GRAPH-01 -> registry: اضافه کنیم؛ هر پروژه اول گراف مرکزی را می‌خواند.» Exceptions:
- LAW-MONEY-01 -> LAW-BOT-ADS-01: the owner ads exception in LAW-MONEY-01 itself. Card-to-card
- LAW-MONEY-01 -> bot: the owner ads exception in LAW-MONEY-01 itself. Card-to-card
- LAW-MONEY-01 -> registry: the conflict and needs the owner's explicit exception. Two
- LAW-NATS-09 -> registry: panel, agent, webhook and legacy path — no exceptions by family.
- LAW-NFT-02 -> LAW-MONEY-01: explicit LAW-MONEY-01 exception. Settlement is atomic through
- LAW-NOSKIP-01 -> registry: that same bot only, not the other bots. Exception: backend to
- LAW-PANEL-01 -> registry: actions become full pages; named exceptions only: small Confirm,
- LAW-PANELGEN-02 -> registry: - Scope: Every panel and every web user interface, without exception.
- LAW-PANELGEN-03 -> registry: - Test: Click every management path to a full page; existing popups are only in the exception list.
- LAW-PANELGEN-06 -> registry: - Exception: Only user data with the full text reachable.
- LAW-PANELGEN-13 -> registry: - Exception: Breakpoint numbers may change when recorded in the project law.
- LAW-PANELGEN-15 -> registry: - Exception: Brand or chart color recorded in the design system.
- LAW-PAY-01 -> LAW-BOT-ADS-01: the ads exception); LAW-PAY-01 card-to-card botpay-only vs kit card
- LAW-PAY-01 -> LAW-CACHE-01: (ads exception unchanged), LAW-PAY-01, LAW-TENANT-01, LAW-CACHE-01,
- LAW-PAY-01 -> LAW-TENANT-01: (ads exception unchanged), LAW-PAY-01, LAW-TENANT-01, LAW-CACHE-01,
- LAW-PAY-01 -> bot: the ads exception); LAW-PAY-01 card-to-card botpay-only vs kit card
- LAW-PAY-01 -> registry: explicit owner exception for NFT commission), LAW-PAY-01,
- LAW-RESEARCH-09 -> registry: explicit owner exception and legal review. The digital-shop
- LAW-RUN-01 -> registry: exception.
- LAW-SIGN-01 -> LAW-MONEY-01: either removed or kept only by explicit owner exception (LAW-MONEY-01).
- LAW-TENANT-01 -> registry: test for the public-to-internal id translation exception, and a daftar record
- LAW-TEST-01 -> LAW-BOT-ADS-01: diff without a law reference and the ads exception turns red; legacy debt is
- LAW-TEST-01 -> bot: diff without a law reference and the ads exception turns red; legacy debt is
- LAW-TEST-01 -> registry: exception stays green.
- LAW-TGACC-10 -> registry: tgagent are maintenance, not an exception to ownership.
- LAW-WEBPROJ-05 -> registry: not popups (named Confirm/sheet exceptions only), no refresh or scroll

## ناسازگاری‌ها

- خطا: 3: skill without law: batch_external_downloads؛ skill without section: batch_external_downloads؛ bot law over-connected: LAW-BOT-PVME-08 (9 skills, 6 sections)
- هشدار: 2
  - skill without law: identify_film_from_plot (out of scope: شناسایی فیلم، بیرون از پلتفرم)
  - skill without law: verify_real_motion_in_generated_video (out of scope: ویدیو/یوتیوب، بیرون از پلتفرم)

قانون referenced یعنی در متن LAWS*.md آمده ولی هنوز تیتر/مدخل جدا ندارد؛
در گراف هست تا گم نشود و دادگاه برایش مدخل کامل می‌نویسد (LAW-NOSKIP-01).
