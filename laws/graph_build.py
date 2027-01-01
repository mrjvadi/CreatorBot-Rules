#!/usr/bin/env python3
"""Central platform graph (LAW-GRAPH-01): all skills + laws + courts + sections.

Rebuild:  python3 graph_build.py            -> writes GRAPH.json + GRAPH.md
Check:    python3 graph_build.py --check    -> stale graph / law without skill /
                                               skill without law / dangling edge
Self-test: python3 graph_build.py --self-test
Sources (central, added once, never per project):
  ~/workspace/custom-skills/*/SKILL.md
  ~/workspace/your_files/platform-skills/*.md
  ~/workspace/custom-skills/platform_laws/LAWS*.md
Stdlib only, local only, no network.
"""
import json, re, sys, tempfile
from pathlib import Path

HOME = Path.home()
CUSTOM = HOME / "workspace/custom-skills"
YOUR = HOME / "workspace/your_files/platform-skills"
LAWS_DIR = CUSTOM / "platform_laws"
LAW_RE = re.compile(r"LAW-[A-Z0-9]+(?:-[A-Z0-9]+)*-\d{2}")

SECTIONS = {  # id: (fa, en)
    "backend": ("بک‌اند", "backend"), "frontend": ("فرانت‌اند", "frontend"),
    "bot": ("ربات", "bot"), "panel": ("پنل", "panel"),
    "edge": ("لبه", "edge"), "nats": ("ناتس", "NATS"),
    "agent": ("عامل", "agent"), "registry": ("دفترخانه", "registry"),
}
# Skills that exist centrally but are not platform skills: listed, never hidden.
OUT_OF_SCOPE = {
    "identify_film_from_plot": "شناسایی فیلم، بیرون از پلتفرم",
    "verify_real_motion_in_generated_video": "ویدیو/یوتیوب، بیرون از پلتفرم",
}
SKILL_SECTIONS = {
    "backend_operations_reliability": ["backend", "edge", "agent"],
    "backend_security_tenancy": ["backend", "edge", "agent", "nats"],
    "code_graph": ["registry", "backend"], "graphify": ["registry"],
    "design_system": ["frontend", "panel"], "frontend_design_ux": ["frontend", "panel"],
    "frontend_performance": ["frontend", "panel"], "go_service_architecture": ["backend", "bot", "nats"],
    "i18n_rtl": ["frontend", "panel", "bot"], "impeccable": ["frontend", "panel"],
    "inspo_references": ["frontend", "panel"], "interaction_testing": ["frontend", "panel"],
    "landingfolio_references": ["frontend", "panel"], "mobbin_references": ["frontend", "panel"],
    "motion_animation": ["frontend", "panel"], "nats_contracts_acl": ["nats", "backend", "agent"],
    "open_ui_references": ["frontend", "panel"], "payments_wallet_ledger": ["backend", "bot"],
    "platform_backend_jury": ["backend", "nats", "edge", "agent"],
    "platform_bot_jury": ["bot", "panel"], "platform_frontend_jury": ["frontend", "panel"],
    "platform_laws": list(SECTIONS), "platform_cache_gateway": ["backend", "bot"],
    "postgres_tenant_data": ["backend"], "rtl_mobile_ux": ["frontend", "panel", "bot"],
    "shadcn": ["frontend", "panel"], "shadcn_ui": ["frontend", "panel"],
    "tailwind_css_ui": ["frontend", "panel"], "telegram_bot_backend": ["bot", "backend", "panel"],
    "telegram_text_button_jury": ["bot"], "telegram_bot_admin_panel": ["bot","panel","frontend","backend"], "web_accessibility": ["frontend", "panel"],
    "verify_web_prototype_on_phone": ["frontend", "panel"],
    "project_court_24h": list(SECTIONS),
    "telegram_bot_research_secretaries": list(SECTIONS),
    "identify_film_from_plot": ["registry"],
    "verify_real_motion_in_generated_video": ["registry"],
}
COURTS = {  # court id: (fa title, skill, sections)
    "court_chief_laws": ("دادگاه ارشد قوانین", "platform_laws", list(SECTIONS)),
    "court_backend": ("دادگاه بک‌اند", "platform_backend_jury", ["backend", "nats", "edge", "agent"]),
    "court_frontend": ("دادگاه فرانت", "platform_frontend_jury", ["frontend", "panel"]),
    "court_bot": ("دادگاه ربات", "platform_bot_jury", ["bot", "panel"]),
    "court_text_button": ("دادگاه متن و دکمه تلگرام", "telegram_text_button_jury", ["bot"]),
    "court_cache_gateway": ("دادگاه کش و gateway", "platform_cache_gateway", ["backend", "bot"]),
    "court_project_24h": ("دادگاه پروژه 24 ساعته", "project_court_24h", list(SECTIONS)),
}
PANEL_SKILLS = ["shadcn_ui", "shadcn", "design_system", "frontend_design_ux", "rtl_mobile_ux",
                "platform_frontend_jury", "impeccable", "motion_animation", "tailwind_css_ui",
                "interaction_testing", "verify_web_prototype_on_phone", "inspo_references",
                "mobbin_references", "open_ui_references", "landingfolio_references"]
# law prefix -> skills that carry it. Unknown prefix = no skill on purpose,
# so --check flags a new law until it is wired here (never silently passed).
LAW_SKILLS = {
    "MONEY": ["payments_wallet_ledger", "platform_laws"],
    "PAY": ["payments_wallet_ledger", "telegram_bot_backend"],
    "NFT": ["payments_wallet_ledger", "telegram_bot_backend", "telegram_bot_admin_panel", "platform_laws"],
    "TGACC": ["backend_security_tenancy", "nats_contracts_acl", "telegram_bot_backend", "platform_laws"],
    "LEDGER": ["payments_wallet_ledger"], "DEBIT": ["payments_wallet_ledger"],
    "DIGITS": ["i18n_rtl", "rtl_mobile_ux", "platform_frontend_jury", "telegram_text_button_jury"],
    "CACHE": ["platform_cache_gateway", "backend_operations_reliability", "go_service_architecture"],
    "TENANT": ["backend_security_tenancy", "postgres_tenant_data", "nats_contracts_acl"],
    "BOTUI": ["telegram_text_button_jury", "telegram_bot_backend", "platform_bot_jury"],
    "PANEL": PANEL_SKILLS,
    "CREATE": ["telegram_bot_backend", "platform_bot_jury", "go_service_architecture"],
    "SOURCE": ["inspo_references", "mobbin_references", "open_ui_references",
               "landingfolio_references", "graphify", "code_graph", "platform_laws"],
    "DRAWER": ["platform_laws", "telegram_bot_backend"],
    "NOSKIP": ["platform_laws", "platform_backend_jury", "platform_frontend_jury", "platform_bot_jury", "project_court_24h"],
    "SYNC": ["platform_laws", "platform_backend_jury", "platform_frontend_jury", "platform_bot_jury"],
    "GRAPH": ["platform_laws", "code_graph", "graphify", "project_court_24h"],
    "DAFTAR": ["platform_laws", "backend_security_tenancy", "go_service_architecture",
               "backend_operations_reliability"],
    "EDGE": ["backend_operations_reliability", "backend_security_tenancy", "go_service_architecture"],
    "NATS": ["nats_contracts_acl", "backend_security_tenancy", "go_service_architecture"],
    "NATSACL": ["nats_contracts_acl", "backend_security_tenancy"],
    "SERVER": ["backend_operations_reliability", "backend_security_tenancy", "go_service_architecture"],
    "AGENT": ["backend_operations_reliability", "backend_security_tenancy"],
    "WEBPROJ": PANEL_SKILLS + ["frontend_performance", "web_accessibility", "i18n_rtl"],
    "FE": PANEL_SKILLS + ["frontend_performance", "web_accessibility", "i18n_rtl"],
    "IDEMP": ["payments_wallet_ledger", "go_service_architecture", "postgres_tenant_data"],
    "SIGN": ["backend_security_tenancy", "nats_contracts_acl"],
    "TOKEN": ["backend_security_tenancy", "telegram_bot_backend"],
    "ADS": ["backend_security_tenancy", "payments_wallet_ledger", "telegram_bot_backend"],
    "NIL": ["backend_security_tenancy", "platform_frontend_jury"],
    "MIGRATE": ["postgres_tenant_data", "backend_operations_reliability"],
    "OBS": ["backend_operations_reliability"],
    "MONITOR": ["backend_operations_reliability", "backend_security_tenancy", "go_service_architecture", "nats_contracts_acl", "platform_laws"],
    "LEGACY": ["backend_operations_reliability", "backend_security_tenancy"],
    "WEBHOOK": ["telegram_bot_backend", "backend_security_tenancy"],
    "RUN": ["backend_operations_reliability", "platform_laws", "go_service_architecture"],
    "BACKUP": ["backend_operations_reliability", "backend_security_tenancy", "postgres_tenant_data"],
    "BOTADMIN": ["telegram_bot_admin_panel", "telegram_bot_backend", "platform_bot_jury", "telegram_text_button_jury"],
    "BOT": ["telegram_bot_backend", "platform_bot_jury", "telegram_text_button_jury", "shadcn_ui"],
    "API": ["go_service_architecture", "backend_operations_reliability", "platform_laws"],
    "QUEUE": ["nats_contracts_acl", "go_service_architecture", "payments_wallet_ledger"],
    "TEST": ["interaction_testing", "backend_security_tenancy", "postgres_tenant_data", "platform_laws"],
    "CI": ["backend_operations_reliability", "platform_laws"],
    "PRODUCT": ["platform_laws", "platform_frontend_jury", "telegram_bot_backend"],
    "GROWTH": ["platform_laws", "payments_wallet_ledger"],
    "PRIVACY": ["backend_security_tenancy", "platform_laws", "telegram_bot_backend"],
    "SUBSCRIPTION": ["payments_wallet_ledger", "platform_laws", "telegram_bot_backend"],
    "CATALOG": ["payments_wallet_ledger", "platform_laws", "telegram_bot_backend", "platform_frontend_jury"],
    "TRAFFIC": ["payments_wallet_ledger", "platform_laws", "telegram_bot_backend", "platform_frontend_jury", "backend_operations_reliability", "nats_contracts_acl"],
    "CRM": ["payments_wallet_ledger", "platform_laws", "telegram_bot_backend", "platform_frontend_jury"],
    "FRAUD": ["backend_security_tenancy", "payments_wallet_ledger", "platform_laws"],
    "BASEPROG": ["backend_security_tenancy", "backend_operations_reliability",
                 "go_service_architecture", "nats_contracts_acl", "platform_laws"],
    "GAME": ["telegram_bot_research_secretaries", "telegram_bot_backend",
             "telegram_bot_admin_panel", "platform_bot_jury", "platform_laws"],
    "RESEARCH": ["telegram_bot_research_secretaries", "platform_laws", "project_court_24h"],
    "WEBSEC": ["backend_security_tenancy", "platform_laws", "go_service_architecture",
               "payments_wallet_ledger", "platform_frontend_jury"],
    "GEN": ["platform_laws", "project_court_24h", "telegram_bot_research_secretaries"],
    "PANELGEN": PANEL_SKILLS + ["frontend_performance", "web_accessibility", "i18n_rtl"],
    "FILEPKG": ["platform_laws", "go_service_architecture", "code_graph"],
    "DBSEC": ["postgres_tenant_data", "backend_security_tenancy", "platform_laws"],
    "SEC": ["backend_security_tenancy", "platform_laws"],
    "EXTCONN": ["backend_security_tenancy", "go_service_architecture", "platform_laws"],
    "UNUSED": ["platform_laws", "code_graph", "backend_operations_reliability"],
}
MONEY_BOTS = set()  # filled after BOTS below
LAW_SECTIONS = {
    "MONEY": ["backend", "frontend", "bot", "panel"], "PAY": ["backend", "frontend", "bot"], "NFT": ["backend", "frontend", "bot", "panel"], "TGACC": ["backend", "frontend", "bot", "panel", "nats"],
    "DIGITS": list(SECTIONS), "CACHE": ["backend", "bot", "panel"],
    "TENANT": ["backend", "frontend", "bot", "nats"], "BOTUI": ["bot"],
    "PANEL": ["frontend", "panel"], "BOTADMIN": ["bot", "backend", "panel", "frontend"], "CREATE": ["bot", "backend", "frontend"],
    "SOURCE": list(SECTIONS), "DRAWER": ["bot", "backend", "panel"],
    "NOSKIP": ["backend", "frontend", "panel", "bot", "nats"],
    "SYNC": ["backend", "frontend", "panel", "bot"], "GRAPH": list(SECTIONS),
    "DAFTAR": ["backend", "frontend", "panel", "bot", "registry"],
    "EDGE": ["edge", "backend", "panel", "bot"], "NATS": ["nats", "backend", "agent", "bot"],
    "NATSACL": ["nats", "backend"], "SERVER": ["backend", "agent", "edge", "panel"],
    "AGENT": ["agent", "backend"], "WEBPROJ": ["frontend", "panel", "backend"],
    "FE": ["frontend", "panel"], "BOT": ["bot", "backend", "panel", "frontend", "nats"],
    "LEDGER": ["backend", "bot"], "DEBIT": ["backend", "bot", "frontend"],
    "IDEMP": ["backend", "bot"], "SIGN": ["backend", "bot", "nats"],
    "TOKEN": ["backend", "bot"], "ADS": ["backend", "bot", "frontend", "panel"],
    "NIL": ["backend", "frontend", "panel", "bot"],
    "MIGRATE": ["backend", "bot"], "OBS": ["backend", "bot", "agent"],
    "MONITOR": ["backend", "panel", "nats", "agent", "edge"],
    "LEGACY": ["backend", "bot", "nats"], "WEBHOOK": ["backend", "bot", "edge"],
    "RUN": list(SECTIONS), "BACKUP": ["backend", "bot", "panel", "frontend"],
    "API": ["backend", "bot", "frontend", "panel"], "QUEUE": ["backend", "bot", "nats"],
    "TEST": ["backend", "bot", "frontend", "panel"], "CI": ["backend", "bot", "frontend", "panel", "registry"],
    "PRODUCT": ["backend", "frontend", "bot", "panel"], "GROWTH": ["backend", "frontend", "bot", "panel"],
    "PRIVACY": ["backend", "frontend", "bot", "panel"], "SUBSCRIPTION": ["backend", "frontend", "bot", "panel"], "CATALOG": ["backend", "frontend", "bot", "panel"], "TRAFFIC": ["backend", "frontend", "bot", "panel", "nats"], "CRM": ["backend", "frontend", "bot", "panel"],
    "FRAUD": ["backend", "bot", "frontend", "panel", "nats"],
    "BASEPROG": ["backend", "nats", "edge", "agent", "panel"],
    "GAME": ["bot", "backend", "frontend", "panel", "nats"],
    "RESEARCH": list(SECTIONS),
    "WEBSEC": ["backend", "frontend", "panel", "bot"],
    "GEN": list(SECTIONS), "PANELGEN": ["frontend", "panel"],
    "FILEPKG": ["backend", "frontend", "bot", "panel"],
    "DBSEC": ["backend", "bot"], "SEC": list(SECTIONS),
    "EXTCONN": ["backend", "bot", "edge", "nats"], "UNUSED": list(SECTIONS),
}
# Every bot is a first-class node. slug: (law prefix, fa, aliases, related bots, money/customer-sales)
BOTS = {
 "creator": ("CREATOR","کریتور",["creator","ساخت ربات","فروشگاه ربات"],["wallet","ads"],True),
 "wallet": ("WALLET","کیف پول",["wallet","botpay","پرداخت","موجودی"],["creator","ads"],True),
 "ads": ("ADS","تبلیغات پلتفرم",["ads","advertising","تبلیغات","کمپین"],["creator","wallet","member","promo"],True),
 "guardian": ("GUARDIAN","محافظ",["guardian","قفل","ربات نیستم"],["uploader","member","ads","creator"],False),
 "member": ("MEMBER","ممبر",["member","عضو","عضویت","کانال"],["guardian","uploader","promo","giveaway","ads","creator"],False),
 "promo": ("PROMO","تبلیغات مشتری",["promo","تبلیغات مشتری","بنر"],["member","ads","creator"],True),
 "uploader": ("UPLOADER","آپلودر",["uploader","upload","فایل","کد تحویل","delivery"],["guardian","member","ads","creator","wallet"],True),
 "vpn": ("VPN","فروش VPN",["vpn","وی پی ان","کانفیگ","اشتراک"],["creator","wallet","ads"],True),
 "channel-post": ("CHANNELPOST","مدیریت کانال",["channel-post","channelpost","پست کانال"],["anonymous-chat","ads","creator","wallet"],True),
 "paid-subscription": ("PAIDSUB","اشتراک کانال خصوصی",["paid-subscription","paidsub","اشتراک کانال"],["creator","wallet"],True),
 "giveaway": ("GIVEAWAY","قرعه‌کشی دعوت",["giveaway","قرعه کشی","دعوت"],["member","creator","wallet"],True),
 "shop-support": ("SHOPSUPPORT","فروشگاه و پشتیبانی",["shop-support","shopsupport","فروشگاه","پشتیبانی","تیکت"],["anonymous-chat","creator","wallet"],True),
 "anonymous-chat": ("ANONCHAT","صندوق پیام ناشناس",["anonymous-chat","anonchat","ناشناس","پیام ناشناس"],["channel-post","shop-support","creator"],False),
 "ai-credit": ("AICREDIT","هوش مصنوعی اعتباری",["ai-credit","aicredit","هوش مصنوعی","اعتبار","گروه B","group b"],["creator","wallet"],True),
 "digital-shop": ("DIGITALSHOP","فروشگاه کالای دیجیتال",["digital-shop","digitalshop","کالای دیجیتال","فروشگاه دیجیتال","گروه B","group b"],["creator","wallet"],True),
 "downloader": ("DOWNLOADER","دانلودر",["downloader","دانلود","لینک","گروه B","group b"],["creator","wallet","ads"],True),
 "pvme": ("PVME","پی‌وی من",["pvme","پی‌وی من","پی وی من","چت خصوصی","relay","private chat","پشتیبانی دوطرفه","پنل ادمین","همگانی","admin panel","broadcast"],["shop-support","anonymous-chat","creator","wallet"],True),
 "music-bot": ("MUSICBOT","موسیقی",["music-bot","musicbot","موسیقی","آهنگ","گروه B","group b"],["creator","wallet","ads"],True),
}
BOT_BY_PREFIX = {v[0]: k for k, v in BOTS.items()}
MONEY_BOTS = {v[0] for v in BOTS.values() if v[4]}
GOVERNING_LAWS = ["LAW-MONEY-01","LAW-PAY-01","LAW-DIGITS-01","LAW-CACHE-01",
 "LAW-TENANT-01","LAW-BOTUI-01","LAW-PANEL-01","LAW-BOTADMIN-01","LAW-SOURCE-01","LAW-SYNC-01",
 "LAW-NOSKIP-01","LAW-GRAPH-01","LAW-DAFTAR-01","LAW-GEN-15","LAW-GEN-16",
 "LAW-SEC-01","LAW-EXTCONN-01","LAW-DBSEC-01","LAW-FILEPKG-01","LAW-PANELGEN-01",
 "LAW-PANELGEN-02","LAW-UNUSED-01"]
# concept: (trigger substrings in law/bot text, search keywords fa+en)
CONCEPTS = [
 (["payment","pay","wallet","botpay","money","sales","sell","price","charge","debit","ledger"],
  ["پرداخت","پول","فروش","قیمت","payment","money","sales","price"]),
 (["delivery","deliver"], ["تحویل","delivery"]),
 (["file","upload"], ["فایل","file","upload"]),
 (["code"], ["کد","code"]),
 (["guardian","lock","gate"], ["محافظ","قفل","guardian","lock"]),
 (["membership","member","channel"], ["عضویت","ممبر","کانال","member","membership","channel"]),
 (["backup","restore"], ["پشتیبان","بازیابی","backup","restore"]),
 (["cache","dragonfly","redis"], ["کش","cache","dragonfly"]),
 (["rls","instance_id","tenant"], ["rls","instance_id","tenant","ایزولیشن"]),
 (["aes","encrypt","secret","token","key"], ["رمزنگاری","توکن","کلید","aes","encryption","secret","token"]),
 (["ads","advertis","campaign","sponsor","banner"], ["تبلیغات","کمپین","ads","campaign"]),
 (["subscription","entitlement","plan","package"], ["اشتراک","پلن","بسته","subscription","plan","package","entitlement"]),
 (["panel","dashboard","page"], ["پنل","panel","dashboard"]),
 (["broadcast","admin panel","mandatory join"], ["همگانی","پنل ادمین","عضویت اجباری","broadcast","admin panel","mandatory join","فایل اشتراکی","کد تکراری","کد کمتر","shared module","shared files","duplicate code","no duplicate","less code"]),
 (["nats","subject","signed","signing"], ["nats","امضا","subject","signed"]),
 (["daftar","registry","append-only"], ["دفترخانه","daftar","registry"]),
 (["support","ticket","nil"], ["پشتیبانی","تیکت","نیل","support","ticket","nil"]),
 (["domain"], ["دامنه","domain"]),
 (["legal","licence","license","copyright"], ["قانونی","مجوز","legal","licence"]),
 (["package"], ["پکیج","بسته","package"]),
 (["progress","percentage"], ["درصد","پیشرفت","درصد پیشرفت","progress","percentage"]),
 (["extraction","extract"], ["استخراج","extraction","extract"]),
 (["treasury"], ["خزانه","treasury"]),
 (["search","filter"], ["جستجو","فیلتر","search","filter"]),
 (["dashboard"], ["داشبورد","dashboard"]),
 (["english","en"], ["انگلیسی","english"]),
 (["port"], ["پورت","port"]),
 (["health","healthy"], ["سلامت","health"]),
 (["shared secret","hmac"], ["راز مشترک","shared secret","hmac"]),
 (["backup","restore"], ["پشتیبان گیری","پشتیبان","بازیابی","backup","restore"]),
 (["panel","dist"], ["panel dist","dist","پنل"]),
 (["sidebar"], ["سایدبار","منوی بغل","sidebar"]),
 (["tablet"], ["تبلت","tablet"]),
 (["dark","theme"], ["تیره","تم","dark","theme"]),
 (["popup","dialog","sheet","confirm"], ["پاپ‌آپ","پاپاپ","دیالوگ","popup","dialog"]),
 (["truncation","truncate","overflow","ellipsis"], ["بریده","سرریز","truncation","overflow"]),
 (["demo","mock","preview"], ["نمایشی","دمو","demo","mock"]),
 (["console","management"], ["کنسول","مدیریت","console","management"]),
 (["reference tree","running binary","provenance"], ["منبع واحد","باینری","نسخه در حال اجرا","reference tree","binary"]),
 (["withdraw","withdrawal"], ["برداشت","withdraw","withdrawal"]),
 (["sign","signed","signature","per-instance key"], ["امضا","رویداد امضاشده","sign","signed","signature"]),
 (["price","priceset","sellable"], ["قیمت","قیمت واقعی","price","priceset","sellable"]),
 (["signed","signing","signature"], ["امضا","signed","signing"]),
 (["price","priceset","sellable"], ["قیمت","price","sellable"]),
 (["correction order"], ["دستور اصلاحی","correction order"]),
 (["agent registration","registration"], ["ثبت عامل","ثبت","عامل","agent registration","registration"]),
 (["database","postgres","sql","schema"], ["داده","پایگاه داده","database","postgres","sql"]),
 (["queue","jetstream","outbox","inbox","dlq"], ["صف","queue","jetstream","outbox","inbox"]),
 (["migration","migrations","migrate"], ["مهاجرت","migration","migrate"]),
 (["observability","telemetry","trace","metrics","logging"], ["مشاهده‌پذیری","مشاهده","observability","telemetry","trace"]),
 (["concurrency","goroutine","worker"], ["همزمانی","concurrency","goroutine"]),
 (["security","forge","forged","ssrf","vulnerability"], ["امنیت","security","ssrf"]),
 (["tenant","rls"], ["مستاجر","tenant"]),
 (["growth","referral"], ["رشد","رفرال","growth","referral"]),
 (["legal","privacy","compliance","copyright","licence","license"], ["حقوقی","حریم خصوصی","legal","privacy","compliance"]),
 (["mobile","phone"], ["موبایل","گوشی","mobile","phone"]),
 (["accessibility","wcag"], ["دسترس‌پذیری","accessibility","wcag"]),
 (["rtl","i18n","language"], ["راست‌چین","چندزبانه","rtl","i18n"]),
 (["performance","latency"], ["عملکرد","کارایی","performance","latency"]),
 (["journey","activation","onboarding"], ["سفر مشتری","سفر","فعال‌سازی","journey","activation"]),
 (["test","testing","fuzz","benchmark"], ["تست","test","testing","fuzz","benchmark"]),
 (["technology","radar"], ["فناوری","technology"]),
 (["quality"], ["کیفیت","quality"]),
 (["button","callback"], ["دکمه","button","callback"]),
 (["text","message"], ["متن","text"]),
 (["documentation","docs"], ["سند","مستندات","documentation"]),
 (["telegram"], ["تلگرام","telegram"]),
 (["api","http","webhook"], ["api","http","webhook"]),
 (["secret","sealed","envelope"], ["راز","secret"]),
 (["fraud","abuse","risk score"], ["تقلب","ضدتقلب","fraud","abuse"]),
 (["refactor","legacy","reference tree"], ["بازسازی","refactor","legacy"]),
 (["motion","animation"], ["حرکت","انیمیشن","motion","animation"]),
 (["documentation","docs"], ["مستندات","سند","documentation","docs"]),
 (["design"], ["طراحی","design"]),
 (["outbox","inbox"], ["آوت‌باکس","outbox","inbox"]),
 (["digits","digit"], ["رقم انگلیسی","ارقام انگلیسی","رقم","digits"]),
 (["defensive hacker","always-on"], ["هکر دفاعی همیشه حاضر","هکر دفاعی","defensive hacker","always-on defensive hacker"]),
 (["external connection"], ["امنیت اتصال خارجی","اتصال خارجی","external connection security","external connection"]),
 (["database security","sql injection"], ["امنیت دیتابیس","امنیت SQL","تزریق SQL","database security","sql injection"]),
 (["file and package standard","duplicate code","not all code in one file"], ["استاندارد فایل و پکیج","کد تکراری ممنوع","file and package standard","duplicate code"]),
 (["central level in two parts","code under the laws"], ["سطح مرکزی قوانین و کد","کد زیر نظر قوانین","central level laws and code","code under the laws"]),
 (["laws and explanations in english","reports in the user language"], ["قوانین انگلیسی گزارش فارسی","زبان قانون و گزارش","laws english report user language"]),
 (["unused","unlawed"], ["کد استفاده‌نشده","کد بی‌قانون","unused code","unlawed code"]),
 (["motion animation for everyone"], ["انیمیشن با Motion برای همه","Motion animation for everyone"]),
 (["readable monitoring","panel sign-in","login error","successful entry"],
  ["پیام خوانای مانیتورینگ","خطای لاگین","ورود موفق","ورود به سیستم","رویداد امنیتی ورود","متن خام خطا","چه باید کرد",
   "readable monitoring message","login error","successful login","sign-in event","raw error text","what to do"]),
]
def normalize_fa(s):
    """ZWNJ/space and Arabic/Persian letter variants of a keyword (court cycle 2).

    Search must find a concept written with ZWNJ, with a plain space, joined,
    or with Arabic yeh/kaf. Variants are added to keywords at build time so
    any substring query over GRAPH.json reaches the governing law."""
    orig = s or ""
    s = orig.replace("ي", "ی").replace("ك", "ک")
    s = s.replace("أ", "ا").replace("إ", "ا")  # hamza forms (court cycle 3)
    out = {s, orig}
    if "‌" in s:
        out.add(s.replace("‌", " ")); out.add(s.replace("‌", ""))
    if " " in s:
        out.add(s.replace(" ", "‌")); out.add(s.replace(" ", ""))
    return out

def concept_keywords(text):
    low = (text or "").lower(); out = []
    for triggers, kws in CONCEPTS:
        if any(re.search(rf"(?<![a-z]){re.escape(t)}(?![a-z])", low) for t in triggers):
            out += kws
    return sorted(set(out))


def rel(p):  # ~/workspace/... display path
    try: return "~/" + str(Path(p).relative_to(HOME))
    except ValueError: return str(p)

def law_prefix(law_id):
    parts = law_id[4:].rsplit("-", 1)[0].split("-")
    return parts[0], (parts[1] if len(parts) > 1 else "")

def parse_skills(custom, your):
    skills = {}
    def add(name, path, text):
        title = next((l[2:].strip() for l in text.splitlines() if l.startswith("# ")), name)
        s = skills.setdefault(name, {"id": f"skill:{name}", "type": "skill", "name": name,
                                     "title": title, "sources": [], "_text": ""})
        s["sources"].append(rel(path)); s["_text"] += "\n" + text
    if custom.is_dir():
        for d in sorted(custom.iterdir()):
            f = d / "SKILL.md"
            if f.is_file(): add(d.name, f, f.read_text(encoding="utf-8", errors="replace"))
    if your.is_dir():
        for f in sorted(your.glob("*.md")):
            text = f.read_text(encoding="utf-8", errors="replace")
            m = re.search(r"^#\s+([a-z][a-z0-9_]+)\s*$", text, re.M)
            name = m.group(1) if m else f.stem.replace("-SKILL", "").replace("-", "_")
            add(name, f, text)
    return skills


RANGE_RE = re.compile(r"(LAW-[A-Z0-9]+(?:-[A-Z0-9]+)*-)(\d{2})\.\.(\d{2})")

def _clean_title(text, fallback):
    t = re.sub(r"\s+", " ", (text or "")).strip(" —-;:,.()")
    t = re.split(r";|\.\s", t)[0].strip(" —-;:,.()")
    if len(t) < 4 or re.match(r"^\d", t) or t.lower().startswith(("admitted","approved","draft")):
        return fallback
    return t[:110]

def _segments(text, start, end):
    """Split '01 title ... 02 title ...' in strict sequence (numbers in prose ignored)."""
    pos, found = 0, []
    for n in range(start, end + 1):
        m = re.search(rf"(?:^|[.;]\s+|\s){n:02d}\s+", text[pos:])
        if not m: break
        found.append((n, pos + m.end())); pos = pos + m.end()
    out = {}
    for i, (n, a) in enumerate(found):
        b = found[i + 1][1] - 3 if i + 1 < len(found) else len(text)
        out[n] = text[a:b].strip()
    return out

def parse_laws(laws_dir):
    laws, blocks, exceptions = {}, {}, []
    def ensure(lid, source, status=None, title=None, description=None, force_title=False):
        e = laws.setdefault(lid, {"id": f"law:{lid}", "type": "law", "name": lid,
                                  "title": lid, "status": "referenced", "sources": []})
        if source and source not in e["sources"]: e["sources"].append(source)
        rank = {"referenced": 0, "draft": 1, "registered": 2, "admitted": 3, "approved": 3}
        if status and rank.get(status, 0) >= rank.get(e["status"], 0): e["status"] = status
        if title and (e["title"] == lid or force_title): e["title"] = title
        if description and len(description) > len(e.get("description", "")):
            e["description"] = re.sub(r"\s+", " ", description).strip()[:600]
        prefix, sub = law_prefix(lid)
        if e["status"] == "referenced" and prefix in (
                "FE","IDEMP","LEDGER","DEBIT","SIGN","TOKEN","NIL","MIGRATE","OBS",
                "LEGACY","WEBHOOK","NATSACL","ADS","AGENT"):
            e["status"] = "draft"
        if prefix == "BOT" and sub in BOT_BY_PREFIX:
            slug = BOT_BY_PREFIX[sub]; e["bot"] = slug
            e["title_fa"] = f"{BOTS[slug][1]} — {e['title']}"
        return e
    for f in sorted(Path(laws_dir).glob("LAWS*.md")):
        lines = f.read_text(encoding="utf-8", errors="replace").splitlines()
        file_status = None
        if lines and "approved by court" in lines[0]: file_status = "approved"
        elif lines and "draft" in lines[0]: file_status = "draft"
        current = None
        i = 0
        while i < len(lines):
            line, src = lines[i], f"{rel(f)}#L{i+1}"
            hm = re.match(r"^#{2,3}\s+(LAW-[A-Z0-9-]+-\d{2})\s*[—-]?\s*(.*)$", line)
            if hm:
                current = hm.group(1)
                ensure(current, src, file_status or "registered",
                       _clean_title(hm.group(2), current), hm.group(2), force_title=True)
                blocks.setdefault(current, [])
            elif re.match(r"^#{1,3}\s", line):
                current = None
            if current: blocks[current].append(line)
            # --- ranges: LAW-BOT-UPLOADER-01..06 expands to 6 separate laws ---
            ranges = list(RANGE_RE.finditer(line)) + list(re.finditer(
                r"(LAW-[A-Z0-9]+(?:-[A-Z0-9]+)*-)(\d{2})/(\d{2})", line))
            for rm in ranges:
                base, a, b = rm.group(1), int(rm.group(2)), int(rm.group(3))
                status = "admitted" if "admitted" in line else (
                    "approved" if "approved" in line else None)
                # numbered descriptions follow in same paragraph (court) 
                para = line[rm.end():]
                j = i + 1
                while j < len(lines) and lines[j].strip() and not lines[j].startswith(("Vote:", "#")):
                    para += " " + lines[j].strip(); j += 1
                segs = _segments(para, a, b)
                for n in range(a, b + 1):
                    lid = f"{base}{n:02d}"
                    seg = re.split(r"\s3\.\s+\*\*Panel|\sVote:|\sTests:",
                                   segs.get(n, ""))[0].strip()
                    ensure(lid, src, status, _clean_title(seg, lid) if seg else None, seg or None)
                    if seg: blocks.setdefault(lid, []).append(seg)
            # --- per-bot list in LAWS.md: '- uploader (6): LAW-...-01 title; 02 ...' ---
            bm = re.match(r"^- .+?\((\d+)\):\s+(LAW-BOT-([A-Z]+)-01)\b(.*)$", line)
            if bm:
                count, first, sub = int(bm.group(1)), bm.group(2), bm.group(3)
                para = bm.group(4); j = i + 1
                while j < len(lines) and lines[j].startswith("  ") and lines[j].strip():
                    para += " " + lines[j].strip(); j += 1
                # first segment is text before '; 02', rest numbered in sequence
                parts = re.split(r";\s*(?=\d{2}\s)", para)
                status = "admitted" if sub not in ("CREATOR", "WALLET", "ADS") else "draft"
                for n in range(1, count + 1):
                    seg = ""
                    if n == 1 and parts: seg = parts[0]
                    elif n - 1 < len(parts): seg = re.sub(r"^\d{2}\s+", "", parts[n - 1])
                    lid = f"LAW-BOT-{sub}-{n:02d}"
                    ensure(lid, src, status, _clean_title(seg, lid) if seg else None, seg or None)
                    if seg: blocks.setdefault(lid, []).append(seg)
            for lid in LAW_RE.findall(line):
                tail = line.split(lid, 1)[1] if lid in line else ""
                ensure(lid, src, None, _clean_title(tail, lid) if tail else None)
            if re.search(r"exception|استثنا", line, re.I) and not re.search(r"exception:\s*none", line, re.I):
                ids = LAW_RE.findall(line)
                owner = current or (ids[0] if ids else None)
                if owner: exceptions.append((owner, line.strip()[:200]))
            i += 1
    LAW_KEYWORDS = {  # court 2026-12-30: owner fa search must reach the law
        "LAW-ADS-LINK-01": ["لینک مشترک تبلیغات","لینک واحد کمپین","لینک درخواست عضویت","انتساب کلیک","intent کلیک","درخواست عضویت کانال","shared campaign link","one link per campaign","click intent","join request attribution","advertiser link"],
        "LAW-TGACC-01": ["اکانت تلگرامی","اکانت های تلگرامی","کلاس اکانت","tgagent","telegram account","account class"],
        "LAW-TGACC-02": ["راز ورود","api_hash","کد ورود","login secret","qr login"],
        "LAW-TGACC-03": ["سشن خام","raw session","سشن مهروموم","sealed session"],
        "LAW-TGACC-04": ["سیستم سشن","توکن قابلیت","کلید هر سرویس","امضای درخواست","session system","capability token","per-service key","signed request","درخواست سشن","مدت سشن","session ttl"],
        "LAW-TGACC-06": ["قرنطینه اکانت","flood_wait","سلامت اکانت","account health","quarantine"],
        "LAW-TGACC-07": ["دفتر ثبت اکانت","account audit"],
        "LAW-TGACC-05": ["ارسال پیام اکانت","send from account","عضویت کانال","join channel","خروج از کانال","leave channel"],
        "LAW-TGACC-09": ["اشتراک تماشا","watch subscription","کد همبستگی","correlation code","تماشای کانال","channel watch","رویداد ناتس","nats event forwarding","تماشای 24 ساعته","24 hour watch"],
        "LAW-TGACC-10": ["گرفتن اکانت","اجاره اکانت","اجاره اختصاصی اکانت","اجاره مدت‌دار اکانت","اکانت اختصاصی آنتی‌اسپم","آزادسازی اکانت","انقضای اجاره","تمدید اجاره","لغو اجاره","قرنطینه میان‌اجاره","سند اجاره امضاشده","مالکیت baseprog","مصرف‌کننده baseprog","داکیومنت نسخه‌دار استفاده","بازتأیید اجاره","واگذاری دوباره اکانت","telegram account lease","exclusive account lease","timed account lease","account leasing","lease grant","signed lease grant","lease expiry","lease renewal","lease release","lease revocation","lease epoch","fencing token","quarantine between leases","baseprog tgaccounts","account ownership","consuming project","versioned usage document","atomic allocation"],
        "LAW-TGACC-08": ["پنل اکانت","پنل baseprog","چرخه عمر اکانت","account panel","baseprog-admin","account lifecycle","allocation state"],
        "LAW-NFT-01": ["نسخه محدود","سریال","limited edition","serial","nft"],
        "LAW-NFT-02": ["کمیسیون","معامله","commission","trade","nft"],
        "LAW-NFT-07": ["آپدیت دارندگان","پیام آپدیت","holder update","changelog","nft"],
        "LAW-BOTADMIN-01": ["پنل ادمین","ادمین ربات","همگانی","ارسال همگانی","آمار ربات","عضویت اجباری","بلاک کاربر","admin panel","broadcast","bot admin","dashboard stats","mandatory join","فایل اشتراکی","فایل‌های اشتراکی","پرداخت مشترک","کد تکراری","بدون تکرار","کد کمتر","ماژول مشترک","shared files","shared module","shared payment","duplicate code","no duplicate","less code","kit/payments","botpay/wallet","نوع پلن","پلن رایگان","پلن پولی","قفل عضویت اجباری","plan type","free plan","paid plan","mandatory join lock","kit/plantype","پنل خود ربات","پنل هر ربات","پنل پلتفرم","مدیریت سطح پلتفرم","bot own panel","panel with the bot","platform panel","platform-level management","entitlement پویا","انقضای پولی","env ثابت داکر","پیام گمشده","تمدید بدون ری‌استارت","dynamic entitlement","signed entitlement","expires_at","static docker env","missed event expiry","renewal without restart","entitlement issuer","issuer service","nats adapter","provisioning","per-instance acl","exact acl","صادرکننده entitlement","سرویس صادرکننده","آداپتور NATS","هویت هر instance","ACL دقیق"],
        "LAW-PANEL-01": ["sidebar","سایدبار","منوی بغل","tablet","تبلت","dark","تیره","popup","پاپ‌آپ","dialog","دیالوگ","truncation","بریده","overflow","سرریز","dashboard","داشبورد","console","کنسول","panel dist"],
        "LAW-FE-CARD-01": ["sidebar","سایدبار","tablet","تبلت","dark","تیره","truncation","بریده","overflow","سرریز"],
        "LAW-FE-A11Y-01": ["tablet","تبلت","dashboard","داشبورد"],
        "LAW-FE-CONFIRM-01": ["popup","پاپ‌آپ","dialog","دیالوگ"],
        "LAW-FE-DEMO-01": ["نمایشی","demo","mock"],
        "LAW-WEBPROJ-01": ["منبع واحد","reference tree","panel dist","sidebar","سایدبار"],
        "LAW-WEBPROJ-04": ["نمایشی","demo","پشتیبانی","support"],
        "LAW-WEBPROJ-08": ["باینری","نسخه در حال اجرا","panel dist","binary"],
        "LAW-RUN-01": ["منبع واحد","باینری","نسخه در حال اجرا","پورت","port","سلامت","health","reference tree","binary"],
        "LAW-BACKUP-01": ["پشتیبان گیری","پشتیبان","بازیابی","backup","restore"],
        "LAW-BACKUP-02": ["بکاپ انقضا","فراموشی تمدید","بازیابی خودکار","تمدید","از بین نرفتن اطلاعات مشتری","expiry backup","forgotten renewal","automatic restore","renewal restore","no data loss","kit/expirybackup","فایل بکاپ تلگرام","هش زیر فایل","بازیابی با هش","telegram backup file","backup hash caption","restore from telegram"],
        "LAW-CREATE-01": ["استخراج","درصد پیشرفت","درصد","پیشرفت","extraction","progress","سلامت","health"],
        "LAW-SIGN-01": ["امضا","signed","signing","راز مشترک","shared secret"],
        "LAW-TENANT-01": ["راز مشترک","shared secret","hmac"],
        "LAW-TENANT-02": ["دو Postgres","پستگرس پلتفرم","پستگرس ربات‌ها","پستگرس ربات ها","دیتابیس ربات‌های ساخته‌شده","کلاستر پستگرس","کلاستر Dragonfly","دراگون‌فلای کلاستر","pooler","endpoint واحد","two postgres","platform postgres","bots postgres","postgres cluster","dragonfly cluster","cluster-ready","replication","failover","kit/botdb","داده منطقه‌ای","ربات انگلیس","ربات سوئد","region pinning","regional data","cross-region","مهاجرت منطقه‌ای"],
        "LAW-NATS-04": ["راز مشترک","shared secret"],
        "LAW-BOT-CREATOR-05": ["درصد پیشرفت","درصد","پیشرفت","progress","استخراج"],
        "LAW-BOT-CREATOR-07": ["پکیج","بسته","package","جستجو","داشبورد","search","dashboard"],
        "LAW-BOT-WALLET-02": ["خزانه","treasury","برداشت"],
        "LAW-BOT-WALLET-06": ["برداشت","withdraw"],
        "LAW-DEBIT-01": ["برداشت","کسر موجودی","debit"],
        "LAW-BOTUI-01": ["انگلیسی","english","جستجو","search"],
        "LAW-CACHE-01": ["کش","cache","dragonfly","پورت"],
        "LAW-API-01": ["api","http","timeout","مهلت پاسخ","رابط برنامه‌نویسی"],
        "LAW-QUEUE-01": ["صف","queue","outbox","inbox","jetstream","تحویل رویداد"],
        "LAW-MIGRATE-01": ["مهاجرت","migration","داده","پایگاه داده","database"],
        "LAW-OBS-01": ["مشاهده‌پذیری","مشاهده","observability","trace","متریک"],
        "LAW-TENANT-01": ["مستاجر","امنیت","داده","tenant","instance","rls","database","پایگاه داده"],
        "LAW-PAY-01": ["پرداخت","payment","قیمت","price","botpay","kit/payments"],
        "LAW-LEDGER-01": ["دفتر پول","دفتر","ledger","حسابداری","پول"],
        "LAW-IDEMP-01": ["idempotency","تکراری","یک‌بار اثر"],
        "LAW-WEBHOOK-01": ["webhook","تلگرام","telegram","امنیت"],
        "LAW-TEST-01": ["تست","test","کیفیت","quality","مستاجر"],
        "LAW-CI-01": ["ci","تحویل نرم‌افزار","release","کیفیت","quality"],
        "LAW-PRODUCT-01": ["سفر مشتری","سفر","فعال‌سازی","journey","activation","مشتری","customer"],
        "LAW-GROWTH-01": ["رشد","growth","رفرال","referral"],
        "LAW-PRIVACY-01": ["حریم خصوصی","حقوقی","privacy","legal","حذف داده","compliance"],
        "LAW-SUBSCRIPTION-01": ["اشتراک","subscription","قیمت","price","priceset","entitlement"],
        "LAW-EDGE-09": ["ssrf","امنیت","safe-fetcher","security"],
        "LAW-WEBSEC-01": ["امنیت وب","web security","نشست","ابطال نشست","session revocation",
                          "fresh-auth","ورود دوباره","login csrf","توکن api","api token expiry",
                          "دروازه فروش","sale gate","audit before money","ممیزی قبل از پول",
                          "کوکی","__host- cookie","زیرمجموعه مجوز","permission subset","امنیت پنل"],
        "LAW-FE-A11Y-01": ["دسترس‌پذیری","موبایل","accessibility","mobile","wcag","تبلت","tablet"],
        "LAW-FE-I18N-01": ["راست‌چین","چندزبانه","rtl","i18n","زبان"],
        "LAW-FE-PERF-01": ["عملکرد","performance","core web vitals","سرعت پنل"],
        "LAW-PANEL-01": ["موبایل","mobile","پنل","panel","sidebar","سایدبار","tablet","تبلت","dark","تیره","popup","پاپ‌آپ","dialog","دیالوگ","truncation","بریده","overflow","سرریز","dashboard","داشبورد","console","کنسول","panel dist"],
        "LAW-BOTUI-01": ["دکمه","متن","تلگرام","button","text","telegram","callback","انگلیسی","english","جستجو","search"],
        "LAW-MONEY-01": ["قیمت","price","اشتراک","subscription","واسطه"],
        "LAW-TOKEN-01": ["راز","secret","کلید","key","توکن","token"],
        "LAW-SIGN-01": ["امضا","signed","signing","signature","راز مشترک","shared secret","امنیت","security"],
        "LAW-NATS-04": ["راز مشترک","shared secret","امنیت","security"],
        "LAW-GRAPH-01": ["گراف","فناوری","technology","دادگاه","court"],
        "LAW-NOSKIP-01": ["دادگاه","court","کیفیت","quality"],
        "LAW-FRAUD-01": ["تقلب","ضدتقلب","fraud","abuse","risk","سقف سرعت","rate limit"],
        "LAW-LEGACY-01": ["بازسازی","refactor","legacy","حذف قدیمی"],
        "LAW-RUN-01": ["بازسازی","refactor","منبع واحد","باینری","نسخه در حال اجرا","پورت","port","سلامت","health","reference tree","binary","رادار فناوری","technology radar"],
        "LAW-FE-A11Y-01": ["دسترس‌پذیری","موبایل","accessibility","mobile","wcag","تبلت","tablet","حرکت","انیمیشن","موشن","motion","animation"],  # court cycle 6: موشن false negative
        "LAW-GRAPH-01": ["گراف","فناوری","technology","دادگاه","court","مستندات","سند","documentation","docs"],
        "LAW-PANEL-01": ["موبایل","mobile","پنل","panel","طراحی","design","sidebar","سایدبار","tablet","تبلت","dark","تیره","popup","پاپ‌آپ","dialog","دیالوگ","truncation","بریده","overflow","سرریز","dashboard","داشبورد","console","کنسول","panel dist"],
        "LAW-QUEUE-01": ["صف","queue","outbox","inbox","jetstream","تحویل رویداد","آوت‌باکس"],
        # court cycle 3: baseprog + false-negative synonyms (merged lists,
        # later duplicate key wins, so each list carries the earlier terms)
        "LAW-BASEPROG-01": ["baseprog","سرویس پایه","سهمیه","quota",
                            "currency","cdn","chart","dictionary","fortune","jokes",
                            "movies","music","translation","weather",
                            "baseprog مشترک","همه پروژه‌ها","نیاز مشترک",
                            "قیمت مشترک","نرخ مشترک","shared baseprog",
                            "all projects","shared need","shared price",
                            "shared rate","svc.v1.currency.symbol",
                            "انتشار قانون","قانون مصوب baseprog",
                            "اعمال قانون baseprog","قانون بیس‌پروژه",
                            "propagation","approved baseprog law",
                            "apply in consuming projects",
                            "application status"],
        "LAW-EDGE-01": ["لبه","edge","مسیریابی","routing"],
        "LAW-API-01": ["api","http","timeout","مهلت پاسخ","رابط برنامه‌نویسی",
                       "مسیریابی","routing"],
        "LAW-OBS-01": ["مشاهده‌پذیری","مشاهده","observability","trace","متریک",
                       "حافظه","memory","profiling","پروفایل"],
        "LAW-CACHE-01": ["کش","cache","dragonfly","پورت","سهمیه","quota"],
        "LAW-TENANT-01": ["مستاجر","مستأجر","جداسازی","isolation","سهمیه","quota",
                          "امنیت","داده","tenant","instance","rls","database",
                          "پایگاه داده","راز مشترک","shared secret","hmac"],
        "LAW-WEBHOOK-01": ["webhook","وب‌هوک","تلگرام","telegram","امنیت"],
        "LAW-LEDGER-01": ["دفتر پول","دفتر","ledger","حسابداری","پول",
                          "تسویه","settlement"],
        "LAW-CI-01": ["ci","تحویل نرم‌افزار","انتشار","release","کیفیت","quality"],
        "LAW-TEST-01": ["تست","test","کیفیت","quality","مستاجر",
                        "تست یکپارچه","integration test"],
        # bring-up journeys 2026-12-31: false negatives found by query
        # (merged lists, later duplicate key wins)
        "LAW-BOTUI-01": ["دکمه","متن","تلگرام","button","text","telegram",
                         "callback","انگلیسی","english","جستجو","search",
                         "دکمه قدیمی","stale button","stale","جعل callback",
                         "forged callback","forged","replay","بازپخش",
                         "تأیید یک‌بار","one-time confirmation"],
        "LAW-CREATE-01": ["استخراج","استخراج کاربر","درصد پیشرفت","درصد",
                          "پیشرفت","extraction","user extraction","progress",
                          "سلامت","health","managed bots","ساخت ربات"],
        "LAW-ADS-01": ["کمپین","campaign","ads campaign","attribution",
                       "نسبت‌دهی","مشاهده تبلیغ","عضویت تبلیغ"],
        "LAW-ADS-REG-01": ["رجیستری کلید تبلیغ","ads registry","تسویه تبلیغ",
                       "تسویه امضاشده تبلیغ","کلید ثبت‌شده تبلیغ",
                       "ads key registry","signed ads settlement"],
        "LAW-BOT-ADS-02": ["کمپین","campaign","بودجه تبلیغ","budget hold"],
        # court cycle 4: false negatives (merged lists, later duplicate key
        # wins, so each list carries the earlier terms)
        "LAW-NATS-01": ["ناتس","nats","باس","bus","هویت باس"],
        "LAW-NATS-09": ["پاکت امضاشده","امضای ناتس","امضای هر پیام","signed envelope",
                        "ed25519","nonce","replay","بازپخش","expiry","انقضای پیام",
                        "راز مشترک ممنوع","bearer ثابت","static bearer","servicekey",
                        "acl ناتس","nats acl","allowlist","هویت هر instance",
                        "per-instance key","per-service key","جعل پیام","forge"],
        "LAW-PRODUCT-01": ["سفر مشتری","سفر","فعال‌سازی","journey","activation",
                           "مشتری","customer","آنبوردینگ","onboarding",
                           "اولین ارزش","first value",
                           # court cycle 5: customer journey false negative
                           "customer journey"],
        "LAW-FE-SUPPORT-01": ["پشتیبانی","support","تیکت","ticket","csat",
                              "sla","نیل پشتیبانی"],
        "LAW-PANEL-01": ["موبایل","mobile","پنل","panel","طراحی","design",
                         "نقد طراحی","design critique","sidebar","سایدبار",
                         "tablet","تبلت","dark","تیره","popup","پاپ‌آپ",
                         "dialog","دیالوگ","truncation","بریده","overflow",
                         "سرریز","dashboard","داشبورد","console","کنسول",
                         "panel dist","breakpoint"],
        "LAW-TEST-01": ["تست","test","کیفیت","quality","مستاجر",
                        "تست یکپارچه","integration test","کیفیت تست",
                        "test quality","flaky","ناپایدار","قرارداد","contract",
                        # court cycle 5: coverage false negative both languages
                        "پوشش تست","coverage","test coverage"],
        "LAW-API-01": ["api","http","timeout","مهلت پاسخ","رابط برنامه‌نویسی",
                       "مسیریابی","routing","قرارداد","contract"],
        "LAW-LEGACY-01": ["بازسازی","بازآرایی","refactor","legacy","حذف قدیمی",
                          "کد مرده","dead code"],  # court cycle 6: بازآرایی false negative
        "LAW-WEBHOOK-01": ["webhook","وب‌هوک","تلگرام","telegram","امنیت",
                           "آپدیت","update","اینباکس آپدیت","update inbox",
                           "تحویل آپدیت"],
        # court cycle 7: false negatives (merged lists, later duplicate key
        # wins, so each list carries the earlier terms)
        "LAW-WEBPROJ-03": ["نشست","session","ابطال نشست","session revocation",
                           "احراز تازه","step-up","step up","کوکی نشست",
                           "session cookie","خروج از همه نشست‌ها"],
        "LAW-PRIVACY-01": ["حریم خصوصی","حقوقی","privacy","legal","حذف داده",
                           "compliance","رضایت","consent","رسید رضایت",
                           "consent receipt"],
        "LAW-PANEL-01": ["موبایل","mobile","پنل","panel","طراحی","design",
                         "نقد طراحی","design critique","sidebar","سایدبار",
                         "tablet","تبلت","dark","تیره","popup","پاپ‌آپ",
                         "dialog","دیالوگ","truncation","بریده","overflow",
                         "سرریز","dashboard","داشبورد","console","کنسول",
                         "panel dist","breakpoint","پنل وب","web panel",
                         "چرخه 7","cycle 7"],
        "LAW-TEST-01": ["تست","test","کیفیت","quality","مستاجر",
                        "تست یکپارچه","integration test","کیفیت تست",
                        "test quality","flaky","ناپایدار","قرارداد","contract",
                        "پوشش تست","coverage","test coverage",
                        "تست بار","load test","بار پلکانی","spike",
                        "بازرس","inspector","تأییدیه بازرس",
                        "inspector approval","تست نفوذ","penetration test"],
        "LAW-OBS-01": ["مشاهده‌پذیری","مشاهده","observability","trace","متریک",
                       "حافظه","memory","profiling","پروفایل",
                       "قابلیت اطمینان","reliability"],
        "LAW-BACKUP-01": ["پشتیبان گیری","پشتیبان","بازیابی","backup","restore",
                          "قابلیت اطمینان","reliability"],
        "LAW-BACKUP-02": ["بکاپ انقضا","فراموشی تمدید","بازیابی خودکار",
                          "تمدید","از بین نرفتن اطلاعات مشتری",
                          "expiry backup","forgotten renewal",
                          "automatic restore","renewal restore",
                          "no data loss","kit/expirybackup","فایل بکاپ تلگرام","هش زیر فایل","بازیابی با هش","telegram backup file","backup hash caption","restore from telegram"],
        # court cycle 8: false negatives (merged lists, later duplicate key
        # wins, so each list carries the earlier terms)
        "LAW-NOSKIP-01": ["بازرس","inspector","تأییدیه بازرس",
                          "inspector approval","تست نفوذ","penetration test",
                          "دادگاه","court","بازکاری","rework","چرخه 8",
                          "cycle 8","اعمال شد","applied","تعریف اعمال",
                          "applied definition","سیم‌کشی","wiring"],
        "LAW-TEST-01": ["تست","test","کیفیت","quality","مستاجر",
                        "تست یکپارچه","integration test","کیفیت تست",
                        "test quality","flaky","ناپایدار","قرارداد","contract",
                        "پوشش تست","coverage","test coverage",
                        "تست بار","load test","بار پلکانی","spike",
                        "بازرس","inspector","تأییدیه بازرس",
                        "inspector approval","تست نفوذ","penetration test",
                        "یکپارچگی","integration","بازبینی کد","code review",
                        "چرخه 8","cycle 8"],
        "LAW-FE-PERF-01": ["عملکرد","performance","core web vitals","سرعت پنل",
                           "کارایی فرانت","frontend performance","web-vitals",
                           "inp","lcp","cls"],
        "LAW-BOTUI-01": ["دکمه","متن","تلگرام","button","text","telegram",
                         "callback","انگلیسی","english","جستجو","search",
                         "دکمه قدیمی","stale button","stale","جعل callback",
                         "forged callback","forged","replay","بازپخش",
                         "تأیید یک‌بار","one-time confirmation",
                         "ربات تلگرام","telegram bot ux","telegram bot"],
        "LAW-PANEL-01": ["موبایل","mobile","پنل","panel","طراحی","design",
                         "نقد طراحی","design critique","sidebar","سایدبار",
                         "tablet","تبلت","dark","تیره","popup","پاپ‌آپ",
                         "dialog","دیالوگ","truncation","بریده","overflow",
                         "سرریز","dashboard","داشبورد","console","کنسول",
                         "panel dist","breakpoint","پنل وب","web panel",
                         "چرخه 7","cycle 7","چرخه 8","cycle 8","موشن","motion"],
        # secretaries whole-platform court 2026-12-31 (LAW-RESEARCH-02..13)
        "LAW-RESEARCH-02": ["شمارش ربات","18 ربات","ربات 19","مدل مالکیت","bot census",
                            "18 bots","nft model","games outside","منشی تحقیق"],
        "LAW-RESEARCH-03": ["مینی اپ هر ربات","مینی‌اپ","mini app per bot","mini app",
                            "تصمیم مینی اپ"],
        "LAW-RESEARCH-04": ["انگلیسی کریتور","درصد پیشرفت واقعی","جستجوی کریتور",
                            "کارمزد برداشت","creator en","real progress","withdrawal fee"],
        "LAW-RESEARCH-05": ["حذف legacy pay","تسویه امضاشده","دفترخانه وصل",
                            "legacy pay removal","signed settlement","daftar wiring"],
        "LAW-RESEARCH-06": ["اتصال baseprog","دروازه baseprog","baseprog gate",
                            "baseprog connection","سهمیه baseprog",
                            "baseprog همه پروژه‌ها","shared across projects"],
        "LAW-RESEARCH-07": ["صندوق ناشناس مشترک","گروه a","group a","shared inbox",
                            "قالب قابل کلیک"],
        "LAW-RESEARCH-08": ["بسته آپلودر","بکاپ کامل آپلودر","درایور vpn",
                            "uploader bundle","vpn driver gate","pvme kit"],
        "LAW-RESEARCH-09": ["گروه b","group b","ترتیب فروش گروه b","دانلودر حقوقی",
                            "downloader legal","مجوز موسیقی","music licence"],
        "LAW-RESEARCH-10": ["پشتیبانی نیل","بکاپ انقضا همه ربات","support nil wiring",
                            "expiry backup all bots","entitlement caller"],
        "LAW-RESEARCH-11": ["مانع nft","بازار nft","nft blockers","nft market gate",
                            "انتقال نسخه"],
        "LAW-RESEARCH-12": ["ترتیب بازی","اول merge","games order","merge first",
                            "گرگینه شهر"],
        "LAW-RESEARCH-13": ["اعمال یعنی","بازرس 10 تا 15","applied means evidence",
                            "inspector gate","sellable false","آماده فروش نیست"],
        # sale-ready part 1 court 2026-12-31 (owner prices + extraction section)
        "LAW-CATALOG-01": ["کاتالوگ","قیمت مالک","50000","300000","100000","PriceSet",
                           "catalog","owner price","botpay rate","نرخ botpay","رم","رم و CPU","قیمت ثابت TON","نمایش تومان","fixed TON price","display only","nanoTON","236079569","نرخ تون","baseprog rate","svc.v1.wallet.ton.quote","svc.v1.currency.symbol","gram"],
        "LAW-CATALOG-02": ["استخراج کاربران","ربات قبلی","extraction","previous bot",
                           "migrated_user_ids","رد کردن استخراج"],
        "LAW-CRM-01": ["CRM","سی آر ام","افزونه CRM","CRM مشتری","خرید افزونه","VIP","وی آی پی","شامل پلن","بدون دوباره پرداخت","crm add-on","customer crm","included in vip","no double payment"],
        "LAW-TRAFFIC-01": ["ترافیک","ترافیک حساب","موجودی مشترک ترافیک","خرید ترافیک","دانلود و آپلود","traffic","account traffic","shared traffic balance","traffic purchase","download upload","baseprog traffic"],
        "LAW-GEN-15": ["قوانین انگلیسی گزارش فارسی","زبان قانون و گزارش","laws english report user language","law and report language"],
        "LAW-GEN-16": ["سطح مرکزی قوانین و کد","کد زیر نظر قوانین","central level laws and code","code under the laws"],
        "LAW-PANELGEN-01": ["کامپوننت واقعی پنل","real panel components","shadcn ui"],
        "LAW-PANELGEN-02": ["انیمیشن با Motion برای همه","Motion animation for everyone","reduced motion"],
        "LAW-FILEPKG-01": ["استاندارد فایل و پکیج","file and package standard","professional file structure"],
        "LAW-FILEPKG-02": ["کد تکراری ممنوع","پکیج مشترک","منبع واحد","آینه تولیدی","تک‌منبع","همگام‌سازی","no duplicate code","shared package","single source","generated mirror","deduplication","shared-mirror"],
        "LAW-DBSEC-01": ["امنیت دیتابیس","بررسی امنیتی SQL","database security","sql security review"],
        "LAW-DBSEC-02": ["تزریق SQL","جدایی مستاجر","sql injection","tenant isolation"],
        "LAW-SEC-01": ["هکر دفاعی همیشه حاضر","هکر دفاعی","always-on defensive hacker","defensive hacker"],
        "LAW-SEC-02": ["تست منفی امنیتی","دروازه P0","security negative tests","p0 gate"],
        "LAW-EXTCONN-01": ["امنیت اتصال خارجی","اتصال خارجی","external connection security","external connection"],
        "LAW-UNUSED-01": ["کد استفاده‌نشده","کد بی‌قانون","unused code","unlawed code"],
    }
    for lid, e in laws.items():
        text = " ".join([lid, e.get("title","")])  # title only: description concepts are noise
        kws = concept_keywords(text) + LAW_KEYWORDS.get(lid, [])
        if e.get("bot"):
            slug = e["bot"]; kws += [slug, BOTS[slug][1]] + BOTS[slug][2]
        # searchable structured tokens from description: subjects, orders, caps
        kws += re.findall(r"\b(?:svc\.v1\.[\w.]+|kit/payments|botpay(?:\.[\w.]+)?|"
                          r"C-[A-Z][A-Z-]+|AES-256-GCM|UPLOADER_ENCRYPTION_KEY|PriceSet|"
                          r"file-codes|guardian-gate|customer-sales-kit-payments|"
                          r"ad-view|ad-membership|member\.check|ads\.instance|creator\.catalog)\b",
                          e.get("description", ""))
        e["keywords"] = sorted(set(kws))
        e["primary_keywords"] = sorted(set(LAW_KEYWORDS.get(lid, [])))
        e["aliases"] = [e["title_fa"]] if e.get("title_fa") else []
    return laws, {k: "\n".join(v) for k, v in blocks.items()}, exceptions

REGISTRY_RE = re.compile(
    r"^- (TECH|IDEA|REPORT)-([a-z0-9-]+) — (.+?) \| status: ([a-z-]+) \| laws: ([^|]+) \| keywords: (.+)$")

def parse_registry(laws_dir):
    """Technology / idea / report-type nodes (court cycle 1, LAW-GRAPH-01).

    Registry lines live in LAWS*.md so they are central, once, like laws:
    - TECH-<slug> — title | status: adopt|trial|hold | laws: LAW-.. | keywords: fa, en
    """
    kinds = {"TECH": "technology", "IDEA": "idea", "REPORT": "report"}
    out = []
    for f in sorted(Path(laws_dir).glob("LAWS*.md")):
        for ln, line in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            m = REGISTRY_RE.match(line.strip())
            if not m: continue
            kind, slug, title, status, laws, kws = m.groups()
            out.append({"id": f"{kinds[kind]}:{slug}", "type": kinds[kind], "name": slug,
                        "title": title.strip(), "status": status,
                        "sources": [f"{rel(f)}#L{ln}"],
                        "keywords": sorted({k.strip() for k in kws.split(",") if k.strip()}),
                        "aliases": [title.strip()],
                        "primary_keywords": sorted({k.strip() for k in kws.split(",")
                            if k.strip() in ("فناوری","technology","ایده","idea","گزارش","report")}),
                        "_laws": [x.strip() for x in laws.split(",") if x.strip()]})
    return out

def parse_bot_metadata(laws_dir):
    """Subjects/capabilities/events/pages/orders per product bot from the court file."""
    meta = {slug: {"subjects": [], "capabilities": [], "events": [], "orders": [],
                   "panel_pages": "", "vote": ""} for slug in BOTS}
    f = Path(laws_dir) / "LAWS-BOTS-COURT.md"
    if f.is_file():
        text = f.read_text(encoding="utf-8", errors="replace")
        for m in re.finditer(r"^## ([a-z][a-z-]+) — (.+)$", text, re.M):
            slug = m.group(1)
            if slug not in meta: continue
            nxt = re.search(r"^#{1,2} ", text[m.end():], re.M)
            end = m.end() + nxt.start() if nxt else len(text)
            sec = text[m.start():end]; d = meta[slug]
            d["subjects"] = sorted(set(re.findall(
                r"`((?:svc\.v1|kit|botpay|ads|channelpost|paidsub|giveaway|shop|anoninbox)\.[\w.*]+)`", sec)))
            cm = re.search(r"capabilities\s+([^;.]+)", sec)
            if cm: d["capabilities"] = [c.strip() for c in re.split(r",|\+", cm.group(1)) if c.strip()]
            d["events"] = sorted(set(re.findall(r"\b(ad-view|ad-membership|member-join)\b", sec)))
            d["orders"] = sorted(set(re.findall(r"\bC-[A-Z][A-Z-]+\b", sec)))
            pm = re.search(r"(\d+) pages \[([PQ]\d+-[PQ]\d+)\]", sec)
            if pm: d["panel_pages"] = f"{pm.group(2)} ({pm.group(1)} pages)"
            vm = re.search(r"Vote: admit ([0-9]+-[0-9]+)", sec)
            if vm: d["vote"] = vm.group(1)
    manual = {
     "creator": {"subjects": ["svc.v1.creator.catalog"], "capabilities": ["store","packages","managed-bots","user-extraction","panel-login"],
                 "orders": ["C-DEBIT"], "panel_pages": "36 bot screens"},
     "wallet": {"subjects": ["wallet.limits","botpay.plan.get"], "capabilities": ["ledger","topup","withdraw","p2p","debit-message"],
                "orders": ["C-DEBIT"], "panel_pages": "web topup+history"},
     "uploader": {"keywords_extra": ["PriceSet","UPLOADER_ENCRYPTION_KEY","delivery-code"]},
     "ads": {"subjects": ["svc.v1.ads.instance","ads.bot_status_check"], "capabilities": ["campaigns","publisher","slots","settlement"],
             "events": ["ad-view","ad-membership"], "orders": ["C-SIGN"], "panel_pages": "web campaigns+publisher+reports"},
    }
    for slug, d in manual.items(): meta[slug].update(d)
    return meta

def recount(graph):
    """Recompute counts in place after manual ops change nodes/edges."""
    counts, ecounts = {}, {}
    for n in graph["nodes"]: counts[n["type"]] = counts.get(n["type"], 0) + 1
    for e in graph["edges"]: ecounts[e["type"]] = ecounts.get(e["type"], 0) + 1
    graph["counts"] = {"nodes": len(graph["nodes"]), "edges": len(graph["edges"]),
                       "nodes_by_type": counts, "edges_by_type": ecounts}
    return graph

def apply_manual_ops(graph, ops):
    """Replay graph-app manual ops (GRAPH.manual.json) onto a rebuilt graph.

    Ops, in order: add_node {node}, edit_node {id, fields},
    add_edge {edge}, remove_edge {edge}, remove_node {id}.
    A manual edge whose endpoint vanished from the sources is kept, so
    --check reports it as dangling instead of silently dropping it.
    """
    by_id = {n["id"]: n for n in graph["nodes"]}
    for op in ops or []:
        kind = op.get("op")
        if kind == "add_node":
            node = dict(op["node"])
            if node["id"] in by_id: by_id[node["id"]].update(node)
            else: graph["nodes"].append(node); by_id[node["id"]] = node
        elif kind == "edit_node" and op.get("id") in by_id:
            by_id[op["id"]].update(op.get("fields") or {})
        elif kind == "add_edge":
            e = dict(op["edge"])
            if not any(x["from"] == e["from"] and x["to"] == e["to"] and x["type"] == e["type"]
                       for x in graph["edges"]):
                graph["edges"].append(e)
        elif kind == "remove_edge":
            e = op["edge"]
            graph["edges"] = [x for x in graph["edges"] if not (
                x["from"] == e["from"] and x["to"] == e["to"] and x["type"] == e["type"])]
        elif kind == "remove_node":
            nid = op.get("id")
            graph["nodes"] = [n for n in graph["nodes"] if n["id"] != nid]
            graph["edges"] = [x for x in graph["edges"] if nid not in (x["from"], x["to"])]
            by_id.pop(nid, None)
    graph["nodes"].sort(key=lambda n: (n["type"], n["id"]))
    graph["edges"].sort(key=lambda e: (e["type"], e["from"], e["to"], e.get("note", "")))
    graph["manual"] = {"ops": list(ops or [])}
    return recount(graph)

# Per-bot-law relevance: a bot law carries only the skills/sections/governing
# laws its own subject needs. Wiring every bot law to every bot skill and
# every governing law made 2-step traversal reach the whole graph (court
# 2026-12-31), so relevance is derived from the law's own title/description.
_BOT_LAW_RULES = [  # (trigger words, skills, sections, governing laws)
    (["money", "payment", "pay", "sales", "sell", "price", "wallet", "escrow",
      "charge", "debit", "credit", "subscription", "plan", "entitlement", "kit/payments"],
     ["payments_wallet_ledger"], [], ["LAW-MONEY-01", "LAW-PAY-01"]),
    (["rls", "instance_id", "tenant", "migration", "postgres"],
     ["postgres_tenant_data", "backend_security_tenancy"], [], ["LAW-TENANT-01"]),
    (["aes", "encrypt", "secret", "token", "key", "forge", "callback",
      "idempotency", "security", "cap", "capped", "guess"],
     ["backend_security_tenancy"], [], []),
    (["cache", "dragonfly", "redis"], ["platform_cache_gateway"], [], ["LAW-CACHE-01"]),
    (["nats", "subject", "signed", "signing", "wiring", "catalog", "adapter"],
     ["nats_contracts_acl", "go_service_architecture"], ["nats"], ["LAW-SYNC-01"]),
    (["panel", "dashboard", "page", "dist", "web"],
     ["shadcn_ui", "platform_frontend_jury"], ["panel", "frontend"],
     ["LAW-PANEL-01", "LAW-DIGITS-01"]),
    (["telegram", "button", "text", "message", "delivery", "deliver", "channel",
      "group", "member", "membership", "guardian", "gate", "lock", "join",
      "invite", "post", "chat", "ticket", "support"],
     ["telegram_text_button_jury"], [], ["LAW-BOTUI-01", "LAW-DIGITS-01"]),
    (["backup", "restore", "deploy", "container", "quota", "cpu", "ram",
      "health", "boot", "image"],
     ["backend_operations_reliability"], [], []),
    (["source", "licence", "license", "copyright", "legal"],
     ["platform_laws"], [], ["LAW-SOURCE-01"]),
    (["daftar", "registry", "audit"],
     ["backend_security_tenancy"], ["registry"], ["LAW-DAFTAR-01"]),
    (["ads", "advertis", "campaign", "sponsor", "banner", "attribution"],
     ["backend_security_tenancy", "payments_wallet_ledger"], [], ["LAW-MONEY-01"]),
]

def bot_law_relevance(law):
    """(skills, sections, governing laws) for one bot's own law."""
    text = (law.get("title", "") + " " + law.get("description", "")[:260]).lower()
    skills = {"telegram_bot_backend", "platform_bot_jury"}
    sections = {"bot", "backend"}
    governing = set()
    for triggers, sk, sec, gov in _BOT_LAW_RULES:
        if any(re.search(rf"(?<![a-z]){re.escape(t)}(?![a-z])", text) for t in triggers):
            skills.update(sk); sections.update(sec); governing.update(gov)
    if BOTS.get(law.get("bot"), (None,) * 5)[4] and "payments_wallet_ledger" in skills:
        pass  # money skill only where the law itself is about money/sales
    return sorted(skills), sorted(sections), sorted(governing)

# Correction orders the bots court recorded as common to all 14 product bots.
# C-DEBIT is a web-side order and C-ANON belongs to the anonymous hosts only;
# neither is stamped on every bot.
COMMON_BOT_ORDERS = {"C-WIRE", "C-CACHE", "C-PRICE", "C-RLS", "C-PANELDIST", "C-SIGN"}

def build_graph(custom=CUSTOM, your=YOUR, laws_dir=LAWS_DIR):
    skills = parse_skills(custom, your)
    laws, blocks, exceptions = parse_laws(laws_dir)
    nodes, edges, seen = [], [], set()
    def edge(src, dst, kind, note=""):
        key = (src, dst, kind)  # edge identity; note is annotation, not identity
        if src != dst and key not in seen:
            seen.add(key); edges.append({"from": src, "to": dst, "type": kind, "note": note})
    for sid, (fa, en) in SECTIONS.items():
        nodes.append({"id": f"section:{sid}", "type": "section", "name": sid, "title": fa,
                      "title_fa": fa, "title_en": en, "aliases": [fa, en],
                      "keywords": sorted(set([sid, fa, en] + concept_keywords(sid + " " + fa)))})
    for name, s in sorted(skills.items()):
        node = {k: v for k, v in s.items() if not k.startswith("_")}
        node["keywords"] = sorted(set(concept_keywords(name + " " + s["title"]) + [name]))
        node["aliases"] = [s["title"]]
        if name in OUT_OF_SCOPE: node["out_of_scope"] = OUT_OF_SCOPE[name]
        nodes.append(node)
        for sec in SKILL_SECTIONS.get(name, []):
            edge(s["id"], f"section:{sec}", "skill_section")
        for other in skills:  # explicit skill->skill mentions (domain lists etc.)
            if other != name and re.search(rf"\b{re.escape(other)}\b", s["_text"]):
                edge(s["id"], f"skill:{other}", "skill_mentions_skill")
        for lid in set(LAW_RE.findall(s["_text"])):
            if lid in laws: edge(f"law:{lid}", s["id"], "law_skill", "explicit in skill")
    bot_meta = parse_bot_metadata(laws_dir)
    BOT_SKILLS = ["telegram_bot_backend","platform_bot_jury","telegram_text_button_jury",
                  "shadcn_ui","platform_laws","platform_cache_gateway","backend_security_tenancy",
                  "postgres_tenant_data","nats_contracts_acl","go_service_architecture",
                  "backend_operations_reliability","platform_backend_jury","platform_frontend_jury"]
    for slug, (prefix, fa, aliases, related, money) in BOTS.items():
        meta = dict(bot_meta.get(slug, {}))
        extra_kw = meta.pop("keywords_extra", [])
        if slug not in ("creator","wallet","ads"):
            meta["orders"] = sorted(set(meta.get("orders", [])) | COMMON_BOT_ORDERS)
        bot_laws = sorted(l for l in laws if laws[l].get("bot") == slug)
        node = {"id": f"bot:{slug}", "type": "bot", "name": slug, "title": fa,
                "title_fa": fa, "title_en": slug, "aliases": aliases,
                "law_prefix": f"LAW-BOT-{prefix}", "law_count": len(bot_laws),
                "status": "admitted" if slug not in ("creator","wallet","ads") else "draft",
                "related_bots": related, "governing_laws": GOVERNING_LAWS,
                "keywords": sorted(set(aliases + [slug, fa] + extra_kw + concept_keywords(
                    slug + " " + fa + " " + " ".join(meta.get("capabilities", [])) +
                    " " + " ".join(meta.get("subjects", []))))),
                **meta}
        nodes.append(node)
        for sec in ["backend","bot","panel","frontend","nats","registry"]:
            edge(node["id"], f"section:{sec}", "bot_section")
        for sk in BOT_SKILLS + (["payments_wallet_ledger"] if money else []):
            if sk in skills: edge(node["id"], f"skill:{sk}", "bot_skill")
        for other in related:
            edge(node["id"], f"bot:{other}", "bot_bot", "related bot")
            rel_prefix = BOTS[other][0]
            if f"LAW-BOT-{rel_prefix}-01" in laws:
                edge(node["id"], f"law:LAW-BOT-{rel_prefix}-01", "bot_related_law")
        for gl in GOVERNING_LAWS + (["LAW-CREATE-01","LAW-DRAWER-01"] if slug == "uploader" else []):
            if gl in laws: edge(node["id"], f"law:{gl}", "bot_governing_law")
    for lid, law in sorted(laws.items()):
        nodes.append(law)
        prefix, sub = law_prefix(lid)
        if law.get("bot"):
            edge(law["id"], f"bot:{law['bot']}", "law_bot")
            rel_skills, rel_sections, rel_governing = bot_law_relevance(law)
            for sk in rel_skills:
                if sk in skills: edge(law["id"], f"skill:{sk}", "law_skill", "bot law subject")
            for gl in rel_governing:
                if gl in laws: edge(law["id"], f"law:{gl}", "law_law", "governing platform law")
            for sec in rel_sections:
                edge(law["id"], f"section:{sec}", "law_section")
        else:
            for sk in LAW_SKILLS.get(prefix, []):
                if sk in skills: edge(law["id"], f"skill:{sk}", "law_skill")
            for sec in LAW_SECTIONS.get(prefix, []):
                edge(law["id"], f"section:{sec}", "law_section")
        block = blocks.get(lid, "")
        for other in set(LAW_RE.findall(block)):
            if other in laws: edge(law["id"], f"law:{other}", "law_law", "cross-reference")
        for sk in skills:
            if re.search(rf"\b{re.escape(sk)}\b", block):
                edge(law["id"], f"skill:{sk}", "law_skill", "explicit in law")
    for reg in parse_registry(laws_dir):
        reg_laws = reg.pop("_laws")
        nodes.append(reg)
        for lid in reg_laws:
            if lid in laws: edge(reg["id"], f"law:{lid}", f"{reg['type']}_law")
    for cid, (fa, sk, secs) in COURTS.items():
        if sk not in skills: continue
        nodes.append({"id": f"court:{cid}", "type": "court", "name": cid, "title": fa,
                      "title_fa": fa, "title_en": cid, "aliases": [fa, cid, "دادگاه", "court"],
                      "keywords": sorted(set([cid, fa, "دادگاه", "court"] +
                                             (["دادگاه پروژه","project court"] if cid == "court_project_24h" else []) +
                                             concept_keywords(cid + " " + fa))),
                      "primary_keywords": ["دادگاه پروژه","project court"] if cid == "court_project_24h" else []})
        edge(f"court:{cid}", f"skill:{sk}", "court_skill")
        for sec in secs: edge(f"court:{cid}", f"section:{sec}", "court_section")
    exc_best = {}  # استثناها: one edge per (law, target), shortest real note
    for owner, note in exceptions:
        low = note.lower()
        if note.startswith("#") or "exceptions: none" in low or "law to law, exceptions" in low:
            continue
        targets = [f"law:{i}" for i in LAW_RE.findall(note) if i != owner and i in laws]
        targets += [f"skill:{s}" for s in skills if re.search(rf"\b{re.escape(s)}\b", note)]
        if "ads" in low:
            targets.append("section:bot")
            if "LAW-BOT-ADS-01" in laws: targets.append("law:LAW-BOT-ADS-01")
        if "backend to backend" in low or "backend-to-backend" in low: targets.append("section:backend")
        if "shadcn" in low: targets.append("skill:shadcn_ui")
        for t in dict.fromkeys(targets) or ["section:registry"]:
            key = (owner, t)
            if key not in exc_best or len(note) < len(exc_best[key]):
                exc_best[key] = note
    for (owner, t), note in sorted(exc_best.items()):
        edge(f"law:{owner}", t, "exception", note)
    for n in nodes:  # fa normalization variants on every searchable field
        for field in ("keywords", "aliases", "primary_keywords"):
            if n.get(field):
                n[field] = sorted({v for k in n[field] for v in normalize_fa(k)})
    nodes.sort(key=lambda n: (n["type"], n["id"]))
    edges.sort(key=lambda e: (e["type"], e["from"], e["to"], e["note"]))
    graph = {"law": "LAW-GRAPH-01",
             "sources": [rel(custom), rel(your), rel(laws_dir) + "/LAWS*.md"],
             "nodes": nodes, "edges": edges}
    manual_path = Path(laws_dir) / "GRAPH.manual.json"
    ops = []
    if manual_path.is_file():
        try: ops = json.loads(manual_path.read_text(encoding="utf-8")).get("ops", [])
        except (ValueError, AttributeError): ops = []
    return apply_manual_ops(graph, ops)

def audit_skill_sources(graph, custom=CUSTOM, your=YOUR):
    """Every skill source on disk must be a node source in the graph.

    Covers web-design, bot, backend, web and court skills alike: a
    custom-skills dir without SKILL.md, or a platform-skills file not
    represented in the graph, is reported instead of silently missed.
    Returns (missing, inventory) where inventory counts sources found.
    """
    in_graph = {s for n in graph["nodes"] if n["type"] == "skill"
                for s in n.get("sources", [])}
    missing, inventory = [], {"custom_skills": 0, "platform_skills_files": 0}
    if Path(custom).is_dir():
        for d in sorted(Path(custom).iterdir()):
            if not d.is_dir() or d.name.startswith("."): continue
            inventory["custom_skills"] += 1
            f = d / "SKILL.md"
            if not f.is_file(): missing.append(f"skill dir without SKILL.md: {rel(d)}")
            elif rel(f) not in in_graph: missing.append(f"skill not in graph: {rel(f)}")
    if Path(your).is_dir():
        for f in sorted(Path(your).glob("*.md")):
            inventory["platform_skills_files"] += 1
            if rel(f) not in in_graph: missing.append(f"skill not in graph: {rel(f)}")
    return missing, inventory

def audit_law_ranges(graph, laws_dir=LAWS_DIR):
    """Every LAW-...-01..NN range in sources must expand to separate nodes."""
    by_name = {n["name"]: n for n in graph["nodes"] if n["type"] == "law"}
    errors = []
    for f in sorted(Path(laws_dir).glob("LAWS*.md")):
        for ln, line in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            ranges = list(RANGE_RE.finditer(line)) + list(re.finditer(
                r"(LAW-[A-Z0-9]+(?:-[A-Z0-9]+)*-)(\d{2})/(\d{2})", line))
            for rm in ranges:
                for n in range(int(rm.group(2)), int(rm.group(3)) + 1):
                    lid = f"{rm.group(1)}{n:02d}"
                    node = by_name.get(lid)
                    if not node:
                        errors.append(f"unexpanded law range: {lid} ({rel(f)}#L{ln})")
                    elif "admitted" in line and node.get("status") != "admitted":
                        errors.append(f"admitted range law not admitted: {lid} = {node.get('status')}")
    return errors

def check(graph, rebuilt=None):
    errors, warnings = [], []
    ids = [n["id"] for n in graph["nodes"]]
    if len(ids) != len(set(ids)): errors.append("duplicate node id")
    idset = set(ids)
    for e in graph["edges"]:
        for end in (e["from"], e["to"]):
            if end not in idset: errors.append(f"dangling edge {e['from']} -> {e['to']}")
    has = lambda kind, src=None, dst=None: any(
        e["type"] == kind and (src is None or e["from"] == src) and (dst is None or e["to"] == dst)
        for e in graph["edges"])
    for n in graph["nodes"]:
        if n["type"] == "law":
            if not has("law_skill", src=n["id"]):
                errors.append(f"law without skill: {n['name']}")
            if n.get("status") == "referenced":
                warnings.append(f"referenced-only law (no heading entry): {n['name']}")
        if n["type"] == "skill":
            if not has("law_skill", dst=n["id"]):
                (warnings if n["name"] in OUT_OF_SCOPE else errors).append(
                    f"skill without law: {n['name']}" +
                    (f" (out of scope: {OUT_OF_SCOPE[n['name']]})" if n["name"] in OUT_OF_SCOPE else ""))
            if not has("skill_section", src=n["id"]):
                errors.append(f"skill without section: {n['name']}")
        if n["type"] == "section" and not has("skill_section", dst=n["id"]):
            errors.append(f"section without skill: {n['name']}")
        if n["type"] == "court" and not has("court_skill", src=n["id"]):
            errors.append(f"court without skill: {n['name']}")
        if n["type"] in ("technology", "idea", "report"):
            if not has(f"{n['type']}_law", src=n["id"]):
                errors.append(f"{n['type']} without law: {n['name']}")
            if not n.get("keywords"):
                errors.append(f"{n['type']} without keywords: {n['name']}")
    if graph.get("counts") != recount({"nodes": graph["nodes"], "edges": graph["edges"]})["counts"]:
        errors.append("counts mismatch")
    known_edge_types = {"law_section","law_skill","law_law","law_bot","law_web","law_reference",
                        "bot_section","bot_skill","bot_bot","bot_governing_law","bot_related_law",
                        "skill_section","skill_mentions_skill","court_skill","court_section","exception",
                        "technology_law","idea_law","report_law"}
    for e in graph["edges"]:
        if e["from"] == e["to"]: errors.append(f"self-loop edge: {e['from']} ({e['type']})")
        if e["type"] not in known_edge_types: errors.append(f"unknown edge type: {e['type']}")
    edge_keys = [(e["from"], e["to"], e["type"]) for e in graph["edges"]]
    if len(edge_keys) != len(set(edge_keys)): errors.append("duplicate edge")
    by_id = {n["id"]: n for n in graph["nodes"]}
    for n in graph["nodes"]:
        if n["type"] == "law":
            if re.match(r"^\d", n.get("title", "")) or n.get("title", "").lower().startswith(
                    ("admitted", "approved", "draft")):
                errors.append(f"bad law title: {n['name']} = {n.get('title')}")
            if n.get("status") == "referenced" and "admitted" in (n.get("description") or ""):
                errors.append(f"admitted law still referenced: {n['name']}")
            if not has("law_section", src=n["id"]):
                errors.append(f"law without section: {n['name']}")
            if n.get("bot"):
                if n.get("status") == "referenced":
                    errors.append(f"bot law referenced-only: {n['name']}")
                if f"bot:{n['bot']}" not in idset:
                    errors.append(f"bot node missing for law: {n['name']} -> {n['bot']}")
                elif not has("law_bot", src=n["id"], dst=f"bot:{n['bot']}"):
                    errors.append(f"bot law without law_bot edge: {n['name']}")
                if not n.get("title_fa") or not n.get("keywords"):
                    errors.append(f"bot law without title_fa/keywords: {n['name']}")
                n_skills = sum(1 for e in graph["edges"]
                               if e["type"] == "law_skill" and e["from"] == n["id"])
                n_secs = sum(1 for e in graph["edges"]
                             if e["type"] == "law_section" and e["from"] == n["id"])
                if n_skills > 8 or n_secs > 5:
                    errors.append(f"bot law over-connected: {n['name']} "
                                  f"({n_skills} skills, {n_secs} sections)")
        if n["type"] == "bot":
            own = [x for x in graph["nodes"] if x.get("bot") == n["name"]]
            if not own: errors.append(f"bot without laws: {n['name']}")
            if n.get("law_count") != len(own):
                errors.append(f"bot law_count mismatch: {n['name']} {n.get('law_count')} != {len(own)}")
            for kind in ("bot_section", "bot_skill", "bot_governing_law"):
                if not has(kind, src=n["id"]): errors.append(f"bot without {kind}: {n['name']}")
            if BOTS.get(n["name"], (None,)*5)[4] and not has(
                    "bot_skill", src=n["id"], dst="skill:payments_wallet_ledger"):
                errors.append(f"money bot without payments skill: {n['name']}")
            if "C-UPBACKUP" in (n.get("orders") or []) and n["name"] != "uploader":
                errors.append(f"C-UPBACKUP stamped on wrong bot: {n['name']}")
            if n["name"] not in ("creator", "wallet", "ads") and \
                    "C-DEBIT" in (n.get("orders") or []):
                errors.append(f"web-side C-DEBIT stamped on product bot: {n['name']}")
            pm = re.match(r"([PQ])(\d+)-([PQ])(\d+) \((\d+) pages\)", n.get("panel_pages", ""))
            if pm and int(pm.group(4)) - int(pm.group(2)) + 1 != int(pm.group(5)):
                warnings.append(f"panel page count mismatch: {n['name']} {n['panel_pages']}")
    for slug in BOTS:
        if f"bot:{slug}" not in idset: errors.append(f"bot node missing: {slug}")
    if rebuilt is not None:
        key = lambda g: (json.dumps(g["nodes"], sort_keys=True, ensure_ascii=False),
                         json.dumps(g["edges"], sort_keys=True, ensure_ascii=False))
        if key(graph) != key(rebuilt):
            errors.append("stale graph: sources changed, run python3 graph_build.py")
    return errors, warnings

def render_md(g):
    by_id = {n["id"]: n for n in g["nodes"]}
    name = lambda i: by_id.get(i, {}).get("name", i)
    out = lambda src, kind: sorted({name(e["to"]) for e in g["edges"]
                                    if e["from"] == src and e["type"] == kind})
    inc = lambda dst, kind: sorted({name(e["from"]) for e in g["edges"]
                                    if e["to"] == dst and e["type"] == kind})
    c, ec = g["counts"], g["counts"]["edges_by_type"]
    L = ["# گراف مرکزی پلتفرم (LAW-GRAPH-01)", "",
         "هر پروژه اول این گراف را می‌خواند؛ skill و قانون یک‌بار مرکزی اضافه می‌شود،",
         "برای هر پروژه دوباره اضافه نمی‌شود. بازسازی: `python3 graph_build.py` —",
         "بررسی ناسازگاری: `python3 graph_build.py --check`", "",
         f"- گره‌ها: {c['nodes']} (skill: {c['nodes_by_type'].get('skill',0)}، "
         f"قانون: {c['nodes_by_type'].get('law',0)}، دادگاه: {c['nodes_by_type'].get('court',0)}، "
         f"بخش: {c['nodes_by_type'].get('section',0)}، ربات: {c['nodes_by_type'].get('bot',0)}، "
         f"وب: {c['nodes_by_type'].get('web',0)}، ارجاع: {c['nodes_by_type'].get('reference',0)}، "
         f"فناوری: {c['nodes_by_type'].get('technology',0)}، ایده: {c['nodes_by_type'].get('idea',0)}، "
         f"نوع گزارش: {c['nodes_by_type'].get('report',0)})",
         f"- یال‌ها: {c['edges']} (" + "، ".join(f"{k}: {v}" for k, v in sorted(ec.items())) + ")",
         "- منابع: " + "، ".join(f"`{s}`" for s in g["sources"]), "",
         "## بخش‌ها", "", "| بخش | skillها | قانون‌ها |", "|---|---|---|"]
    for n in g["nodes"]:
        if n["type"] == "section":
            L.append(f"| {n['title_fa']} ({n['name']}) | {len(inc(n['id'],'skill_section'))} | "
                     f"{len(inc(n['id'],'law_section'))} |")
    L += ["", "## دادگاه‌ها", "", "| دادگاه | skill | بخش‌ها |", "|---|---|---|"]
    for n in g["nodes"]:
        if n["type"] == "court":
            L.append(f"| {n['title_fa']} | {', '.join(out(n['id'],'court_skill'))} | "
                     f"{', '.join(out(n['id'],'court_section'))} |")
    L += ["", "## ربات‌ها", "", "| ربات | نام فارسی | قانون‌ها | وضعیت | subjectها | capabilityها | دستورهای اصلاحی | صفحه پنل |",
          "|---|---|---|---|---|---|---|---|"]
    for n in g["nodes"]:
        if n["type"] == "bot":
            L.append(f"| {n['name']} | {n.get('title_fa','')} | {n.get('law_count',0)} | {n.get('status','')} | "
                     f"{', '.join(n.get('subjects') or [])} | {', '.join(n.get('capabilities') or [])} | "
                     f"{', '.join(n.get('orders') or [])} | {n.get('panel_pages','')} |")
    L += ["", "## skillها", "", "| skill | بخش‌ها | قانون‌ها | منبع |", "|---|---|---|---|"]
    for n in g["nodes"]:
        if n["type"] == "skill":
            extra = f" — بیرون از پلتفرم: {n['out_of_scope']}" if "out_of_scope" in n else ""
            L.append(f"| {n['name']}{extra} | {', '.join(out(n['id'],'skill_section'))} | "
                     f"{len(inc(n['id'],'law_skill'))} | {'<br>'.join(n['sources'])} |")
    L += ["", "## قانون‌ها", "", "| قانون | عنوان | وضعیت | skillها | بخش‌ها | قانون‌های مرتبط |",
          "|---|---|---|---|---|---|"]
    for n in g["nodes"]:
        if n["type"] == "law":
            L.append(f"| {n['name']} | {n['title']} | {n['status']} | "
                     f"{', '.join(out(n['id'],'law_skill'))} | {', '.join(out(n['id'],'law_section'))} | "
                     f"{', '.join(out(n['id'],'law_law'))} |")
    for rtype, rtitle in (("technology", "فناوری‌ها"), ("idea", "ایده‌ها"), ("report", "نوع‌های گزارش")):
        regs = [n for n in g["nodes"] if n["type"] == rtype]
        if regs:
            L += ["", f"## {rtitle}", "", "| شناسه | عنوان | وضعیت | قانون‌ها |", "|---|---|---|---|"]
            for n in regs:
                L.append(f"| {n['name']} | {n['title']} | {n.get('status','')} | "
                         f"{', '.join(out(n['id'], rtype + '_law'))} |")
    manual = [e for e in g["edges"] if e["type"] in ("law_bot", "law_web", "law_reference")]
    if manual:
        L += ["", "## وصل قانون به ربات/وب و ارجاع‌ها (graph-app)", "",
              "| قانون | نوع | مقصد | جا/فایل | یادداشت |", "|---|---|---|---|---|"]
        for e in manual:
            dst = by_id.get(e["to"], {})
            place = dst.get("path") or ", ".join(dst.get("sources") or [])
            L.append(f"| {name(e['from'])} | {e['type']} | {dst.get('title') or name(e['to'])} | "
                     f"{place} | {e.get('note','')} |")
    L += ["", "## استثناها", ""]
    exc = [e for e in g["edges"] if e["type"] == "exception"]
    L += [f"- {name(e['from'])} -> {name(e['to'])}: {e['note']}" for e in exc] or ["- ندارد"]
    errors, warnings = check(g)
    L += ["", "## ناسازگاری‌ها", "",
          f"- خطا: {len(errors)}" + (": " + "؛ ".join(errors) if errors else ""),
          f"- هشدار: {len(warnings)}"]
    L += [f"  - {w}" for w in warnings]
    L += ["", "قانون referenced یعنی در متن LAWS*.md آمده ولی هنوز تیتر/مدخل جدا ندارد؛",
          "در گراف هست تا گم نشود و دادگاه برایش مدخل کامل می‌نویسد (LAW-NOSKIP-01).", ""]
    return "\n".join(L)

def self_test():
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        (root / "custom" / "fake_skill").mkdir(parents=True)
        (root / "custom" / "fake_skill" / "SKILL.md").write_text("# Fake\n", encoding="utf-8")
        (root / "laws").mkdir()
        (root / "laws" / "LAWS.md").write_text(
            "## LAW-FAKE-01 — Fake law\n- Exception: none for LAW-FAKE-01.\n", encoding="utf-8")
        (root / "laws" / "LAWS-BOTS-COURT.md").write_text(
            "## uploader — آپلودر\n2. **Bot's own laws** (LAW-BOT-UPLOADER-01..02, admitted):\n"
            "   01 one delivery gate. 02 forced RLS.\n", encoding="utf-8")
        g = build_graph(root / "custom", root / "none", root / "laws")
        assert {n["name"] for n in g["nodes"] if n.get("bot") == "uploader"} == {
            "LAW-BOT-UPLOADER-01", "LAW-BOT-UPLOADER-02"}, g["nodes"]
        assert any(n["id"] == "bot:uploader" for n in g["nodes"])
        assert not audit_law_ranges(g, root / "laws")
        errors, _ = check(g)
        assert any("law without skill: LAW-FAKE-01" in e for e in errors), errors
        assert any("skill without law: fake_skill" in e for e in errors), errors
        assert any(e["type"] == "exception" for e in g["edges"]), g["edges"]
    assert "دسترس پذیری" in normalize_fa("دسترس‌پذیری")
    assert "دسترسپذیری" in normalize_fa("دسترس‌پذیری")
    assert "یک" in normalize_fa("يك")
    assert "مستاجر" in normalize_fa("مستأجر")
    print("self-test PASS: law-without-skill and skill-without-law are detected")

def main(argv):
    if "--self-test" in argv:
        self_test(); return 0
    rebuilt = build_graph()
    if "--check" in argv:
        path = LAWS_DIR / "GRAPH.json"
        if not path.is_file():
            print("ERROR: GRAPH.json missing, run python3 graph_build.py"); return 1
        graph = json.loads(path.read_text(encoding="utf-8"))
        errors, warnings = check(graph, rebuilt)
        missing, inv = audit_skill_sources(graph)
        errors += missing + audit_law_ranges(graph)
        print(f"skill audit: {inv['custom_skills']} custom-skills + "
              f"{inv['platform_skills_files']} platform-skills files, "
              f"{graph['counts']['nodes_by_type'].get('skill', 0)} skill nodes, "
              f"{graph['counts']['nodes_by_type'].get('court', 0)} courts, "
              f"{len(missing)} missing")
        for w in warnings: print("WARN:", w)
        for e in errors: print("ERROR:", e)
        print(f"check: {graph['counts']['nodes']} nodes, {graph['counts']['edges']} edges, "
              f"{len(errors)} errors, {len(warnings)} warnings")
        return 1 if errors else 0
    (LAWS_DIR / "GRAPH.json").write_text(
        json.dumps(rebuilt, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (LAWS_DIR / "GRAPH.md").write_text(render_md(rebuilt), encoding="utf-8")
    errors, warnings = check(rebuilt)
    print(f"built GRAPH.json + GRAPH.md: {rebuilt['counts']['nodes']} nodes "
          f"{rebuilt['counts']['nodes_by_type']}, {rebuilt['counts']['edges']} edges "
          f"{rebuilt['counts']['edges_by_type']}, {len(errors)} errors, {len(warnings)} warnings")
    for e in errors: print("ERROR:", e)
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
