# CreatorBot Rules

قوانین کامل پلتفرم CreatorBot، گراف مرکزی و اسکیل‌های دادگاه و منشی‌ها و بازرس.

## ساختار

- `laws/` همه قوانین، `LAWS.md` و فایل‌های `LAWS-*.md`
- `laws/GRAPH.json` و `laws/GRAPH.md` گراف کامل مرکزی
- `laws/graph_build.py` سازنده گراف
- `laws/graph-app/` برنامه گراف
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
