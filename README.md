# CreatorBot Rules

قوانین کامل پلتفرم CreatorBot، گراف مرکزی و اسکیل‌های دادگاه و منشی‌ها و بازرس.

## ساختار

- `laws/` همه قوانین، `LAWS.md` و فایل‌های `LAWS-*.md`
- `laws/GRAPH.json` و `laws/GRAPH.md` گراف کامل مرکزی
- `laws/graph_build.py` سازنده گراف
- `laws/graph-app/` برنامه گراف
- `skills/rules/` اسکیل قوانین (RulesSkill) — قبل از هر کاری خوانده شود؛ خود قوانین در `laws/` هستند
- `skills/project-court/` اسکیل دادگاه پروژه
- `skills/secretaries/` اسکیل منشی‌های تحقیق
- `skills/bot-admin-panel/` اسکیل پنل مدیریت ربات

## اجرای برنامه گراف

```bash
cd laws/graph-app
python3 app.py --port 8765
```

بعد در مرورگر باز کن: http://127.0.0.1:8765

## بازسازی گراف

```bash
cd laws
python3 graph_build.py
```

## اسکیل قوانین (RulesSkill)

[`skills/rules/`](skills/rules/) اسکیل مستقل قوانین است: قبل از هر کار
بک‌اند، فرانت‌اند یا ربات، اول گراف مرکزی (`laws/GRAPH.md`)، بعد این
اسکیل و بعد `laws/LAWS.md` خوانده شود. خود قوانین تکثیر نشده‌اند و
یک‌جا در `laws/` هستند. دادگاه در `skills/project-court/`، منشی‌های
تحقیق قبل از دادگاه در `skills/secretaries/` و دروازه بازرس بعد از هر
بخش اعمال‌شده، جزو همین فرایند است.
