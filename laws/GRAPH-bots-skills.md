# ربات‌ها و skillها — جزئیات گراف مرکزی

جدول 18 ربات (slug، نام فارسی، شمار قانون، وضعیت، subjectها، capabilityها،
دستورهای اصلاحی، صفحه‌های پنل) و 37 skill (بخش‌ها، شمار قانون، مسیر منبع)
در گراف مرکزی، به تاریخ 2026-12-31 (451 گره، 4225 یال). ردیف‌ها خروجی
`graph_build.py`‌اند؛ بعد از بازسازی گراف، این جدول را با `GRAPH.json`
تازه بسنج. نمایه‌ی کوتاه گراف در `GRAPH.md` کنار همین فایل است.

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
| vpn | فروش VPN | 7 | admitted | svc.v1.ads.instance, svc.v1.creator.catalog | panel-sales, customer-sales-kit-payments, renewal | C-CACHE, C-PANELDIST, C-PRICE, C-RLS, C-SIGN, C-VPNLIVE, C-VPNTEST, C-WIRE | P64-P89 (26 pages) |
| wallet | کیف پول | 7 | draft | wallet.limits, botpay.plan.get | ledger, topup, withdraw, p2p, debit-message | C-DEBIT | web topup+history |

## skillها

| skill | بخش‌ها | قانون‌ها | منبع |
|---|---|---|---|
| backend_operations_reliability | agent, backend, edge | 37 | ~/workspace/custom-skills/backend_operations_reliability/SKILL.md |
| backend_security_tenancy | agent, backend, edge, nats | 87 | ~/workspace/custom-skills/backend_security_tenancy/SKILL.md |
| code_graph | backend, registry | 2 | ~/workspace/custom-skills/code_graph/SKILL.md |
| design_system | frontend, panel | 19 | ~/workspace/custom-skills/design_system/SKILL.md |
| frontend_design_ux | frontend, panel | 19 | ~/workspace/custom-skills/frontend_design_ux/SKILL.md |
| frontend_performance | frontend, panel | 18 | ~/workspace/custom-skills/frontend_performance/SKILL.md |
| go_service_architecture | backend, bot, nats | 50 | ~/workspace/custom-skills/go_service_architecture/SKILL.md |
| graphify | registry | 2 | ~/workspace/custom-skills/graphify/SKILL.md |
| i18n_rtl | bot, frontend, panel | 19 | ~/workspace/custom-skills/i18n_rtl/SKILL.md |
| identify_film_from_plot — بیرون از پلتفرم: شناسایی فیلم، بیرون از پلتفرم | registry | 0 | ~/workspace/custom-skills/identify_film_from_plot/SKILL.md |
| impeccable | frontend, panel | 19 | ~/workspace/custom-skills/impeccable/SKILL.md |
| inspo_references | frontend, panel | 20 | ~/workspace/custom-skills/inspo_references/SKILL.md |
| interaction_testing | frontend, panel | 20 | ~/workspace/custom-skills/interaction_testing/SKILL.md |
| landingfolio_references | frontend, panel | 20 | ~/workspace/custom-skills/landingfolio_references/SKILL.md |
| mobbin_references | frontend, panel | 20 | ~/workspace/custom-skills/mobbin_references/SKILL.md |
| motion_animation | frontend, panel | 19 | ~/workspace/custom-skills/motion_animation/SKILL.md |
| nats_contracts_acl | agent, backend, nats | 39 | ~/workspace/custom-skills/nats_contracts_acl/SKILL.md |
| open_ui_references | frontend, panel | 20 | ~/workspace/custom-skills/open_ui_references/SKILL.md |
| payments_wallet_ledger | backend, bot | 64 | ~/workspace/custom-skills/payments_wallet_ledger/SKILL.md |
| platform_backend_jury | agent, backend, edge, nats | 2 | ~/workspace/custom-skills/platform_backend_jury/SKILL.md<br>~/workspace/your_files/platform-skills/platform-backend-jury-SKILL.md |
| platform_bot_jury | bot, panel | 140 | ~/workspace/custom-skills/platform_bot_jury/SKILL.md<br>~/workspace/your_files/platform-skills/platform-bot-jury-SKILL.md |
| platform_cache_gateway | backend, bot | 6 | ~/workspace/your_files/platform-skills/platform-cache-gateway-SKILL.md |
| platform_frontend_jury | frontend, panel | 42 | ~/workspace/custom-skills/platform_frontend_jury/SKILL.md<br>~/workspace/your_files/platform-skills/platform-frontend-jury-SKILL.md |
| platform_laws | agent, backend, bot, edge, frontend, nats, panel, registry | 62 | ~/workspace/custom-skills/platform_laws/SKILL.md |
| postgres_tenant_data | backend | 16 | ~/workspace/custom-skills/postgres_tenant_data/SKILL.md |
| project_court_24h | agent, backend, bot, edge, frontend, nats, panel, registry | 15 | ~/workspace/custom-skills/project_court_24h/SKILL.md |
| rtl_mobile_ux | bot, frontend, panel | 20 | ~/workspace/custom-skills/rtl_mobile_ux/SKILL.md |
| shadcn | frontend, panel | 20 | ~/workspace/custom-skills/shadcn/SKILL.md |
| shadcn_ui | frontend, panel | 36 | ~/workspace/custom-skills/shadcn_ui/SKILL.md |
| tailwind_css_ui | frontend, panel | 19 | ~/workspace/custom-skills/tailwind_css_ui/SKILL.md |
| telegram_bot_admin_panel | backend, bot, frontend, panel | 18 | ~/workspace/custom-skills/telegram_bot_admin_panel/SKILL.md |
| telegram_bot_backend | backend, bot, panel | 163 | ~/workspace/custom-skills/telegram_bot_backend/SKILL.md |
| telegram_bot_research_secretaries | agent, backend, bot, edge, frontend, nats, panel, registry | 24 | ~/workspace/custom-skills/telegram_bot_research_secretaries/SKILL.md |
| telegram_text_button_jury | bot | 46 | ~/workspace/custom-skills/telegram_text_button_jury/SKILL.md |
| verify_real_motion_in_generated_video — بیرون از پلتفرم: ویدیو/یوتیوب، بیرون از پلتفرم | registry | 0 | ~/workspace/custom-skills/verify_real_motion_in_generated_video/SKILL.md |
| verify_web_prototype_on_phone | frontend, panel | 19 | ~/workspace/custom-skills/verify_web_prototype_on_phone/SKILL.md |
| web_accessibility | frontend, panel | 18 | ~/workspace/custom-skills/web_accessibility/SKILL.md |

