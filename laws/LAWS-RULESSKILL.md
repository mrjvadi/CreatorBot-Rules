# RulesSkill general laws applied to the bot platform

Source: RulesSkill commit e86db96, version 1.1.0, applied by owner order on 2026-12-31.
These general laws govern every bot and every part of this platform. Where an older
platform law is weaker, the stricter general law wins; where they conflict, the court
ruling in this file decides and the older law is corrected, never silently ignored.
Law text and explanation are in English; reports to the owner are in Persian
(LAW-GEN-15). Search keywords stay in Persian and English.

Court ruling for this application (secretaries first, then one court per bot with bot
specialist, customer, tester, defensive hacker, programmer, bot judge and a jury of
12; inspector after every part):
- LAW-PANELGEN-01 to 25 supersede the weaker parts of LAW-PANEL-01 and LAW-WEBPROJ-01.
  The panel CSP item queued as an owner decision in LAW-WEBSEC-01 is closed by
  LAW-PANELGEN-25: panel CSP is required, not optional.
- LAW-DBSEC-01 to 06 extend LAW-TENANT-01 and LAW-TENANT-02; no database exception
  exists without the written exception form of LAW-DBSEC-03 and LAW-DBSEC-06.
- LAW-SEC-01 and LAW-SEC-02 make the defensive hacker standing in every court and
  inspection; security dissent is recorded and never deleted.
- LAW-EXTCONN-01 to 03 require a registered external-connection list per bot; an
  unregistered connection is a defect.
- LAW-FILEPKG-01 to 04 extend the shared-file rule; duplicated kit, webkit,
  platform-contracts and platform-sdk-go copies across repositories are a defect
  under LAW-FILEPKG-02 and are registered below, not silently kept.
- LAW-GEN-15: every law entry carries an English rule and explanation and fa/en
  keywords. Older entries without that form are corrected when next touched and
  are registered as a defect until then.
- LAW-GEN-16: code stands under the laws. Code outside the official repositories
  (group A, group B and PVME today) is not product code and may not be sold or run
  for customers until it enters the central code level with its laws and tests.

## LAW-GEN-01 — اول قانون، بعد کار — Law first, then work
- Keywords: اول قانون بعد کار | law first then work
- Rule (EN): Before any work, the graph and the governing laws are read and named in the start report. A new capability enters the law list first and is built after.
- Explanation: No work starts without a governing law, so front, back, bot and panel never drift apart.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-02 — یک قانون مشترک برای همه بخش‌ها — One shared law for all parts
- Keywords: قانون مشترک همه بخش‌ها | one shared law all parts
- Rule (EN): Multi-part work gets one shared entry so web, backend, bot and panel say the same thing. Truly one-sided work states its reason in the entry.
- Explanation: One entry binds every part of the same capability together.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-03 — بدون گپ — No gap
- Keywords: بدون گپ، طرف گمشده | no gap, missing side
- Rule (EN): A capability that exists on one side and not the other is written wrong and is corrected in the same work; registering it alone is not finishing it.
- Explanation: A missing side is a defect to fix now, not a note for later.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-04 — فایل و ماژول مشترک — Shared file and module
- Keywords: فایل مشترک، ماژول مشترک | shared file, shared module
- Rule (EN): Every shared capability is built once in the shared place; only the project-specific part lives in the project. A duplicate copy per part is forbidden. The full file and package standard is in the file and package laws in this file (LAW-FILEPKG-01 to LAW-FILEPKG-04) and is not repeated here.
- Explanation: Shared code has one home and one change point.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-05 — منشی قبل از دادگاه — Secretaries before the court
- Keywords: منشی قبل از دادگاه، برگه استخراج | secretaries before court, extraction sheet
- Rule (EN): Secretaries extract the project completely: what it is, what it does, the full journey, every page and the exact button layout. The court then votes on evidence.
- Explanation: The court judges evidence from real source, never guesses.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-06 — دادگاه و اعمال همان چرخه — Court and same-cycle application
- Keywords: دادگاه اعمال همان چرخه | court same cycle application
- Rule (EN): An approved proposal is applied in the same cycle to law, graph, code and tests. Only an owner decision, a licence or a real environment may block application, reported with clear options.
- Explanation: A report-only cycle is not a finished cycle.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-07 — بازرس بعد از هر بخش — Inspector after every part
- Keywords: بازرس بعد از هر بخش | inspector after every part
- Rule (EN): After every applied part, an inspector with the needed specialists checks the whole project, tests, data and external connections. A defect returns to the execution team and the next part does not start before inspector approval.
- Explanation: Approval with an open P0 defect does not exist.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-08 — گراف مرکزی — Central graph
- Keywords: گراف مرکزی قوانین | central law graph
- Rule (EN): Every law, skill, part and project has its own node and is found by Persian and English search. A wrong search result is a graph defect, corrected and proven again on the spot.
- Explanation: The graph is how governing laws are found before work.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-09 — دامنه هر بخش — Scope of every part
- Keywords: دامنه هر بخش، پنل هر واحد | scope of every part, unit panel
- Rule (EN): The panel and settings of each unit live with that unit, not on a higher level; only higher-level management sits higher. Judges check scope in every ruling. The full panel UI/UX law is in the panel UI/UX laws in this file (LAW-PANELGEN-01 to LAW-PANELGEN-25) and is not repeated here.
- Explanation: Scope mistakes are rejected in every ruling.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-10 — مثال قانون نیست — An example is not a law
- Keywords: مثال قانون نیست | example is not a law
- Rule (EN): An owner example is only an example and is never registered as a law, product or capability unless the owner explicitly says so.
- Explanation: Illustrations never become law by themselves.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-11 — مدرک، نه ادعا — Evidence, not claims
- Keywords: مدرک نه ادعا | evidence not claims
- Rule (EN): "It exists" without a test, build or real check means it is not done. Evidence for every part is recorded in the law entry and the report.
- Explanation: Claims need proof that can be rechecked.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-12 — امنیت و داده — Security and data
- Keywords: امنیت و داده، secret | security and data, secret
- Rule (EN): Secrets, tokens, keys and real data never enter skills, laws, reports or repositories. Work is local with test data by default and any publication or real environment needs an explicit owner decision. The always-on defensive hacker, database security review and security of every kind of external connection live in the security laws in this file and the database security laws in this file and are not repeated here.
- Explanation: Security has its own laws and a standing specialist.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-13 — نمونه دیگران — Other people's samples
- Keywords: نمونه دیگران الهام | other samples inspiration only
- Rule (EN): Other people's source and samples are inspiration only. Reusing code, text or assets without a licence is forbidden.
- Explanation: Inspiration never becomes unlicensed reuse.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-14 — گزارش مرحله‌ای — Stage reports
- Keywords: گزارش مرحله‌ای | stage reports
- Rule (EN): A report is given at every meaningful stage and a complete report at the end, in the user's language. Silence means the work is stuck.
- Explanation: The owner hears results as they arrive, not only at the end.
- Scope: Every project and every part.
- Exception: None.
- Test: Checked in the court ruling and inspector report of every part.

## LAW-GEN-15 — قوانین و توضیحات انگلیسی، گزارش به زبان کاربر — Laws and explanations in English, reports in the user language
- Keywords: قوانین انگلیسی گزارش فارسی، زبان قانون و گزارش | laws english report user language, law and report language
- Rule (EN): Laws and explanations inside this pack are entirely in English so they are identical and precise in every language and for every model. Reports to the user are in the user's own language. Every law entry has a fixed id and title, the English Rule, an English explanation, scope, explicit exceptions and tests. Search keywords exist in both Persian and English so fa and en search both find the right law. Titles may stay bilingual for search; the law text and explanation are English.
- Explanation: One English law text for every project and model, and the owner still reads reports in his own language. Persian stays only in search keywords and bilingual titles so Persian search keeps working.
- Scope: Every law file in this pack and every project law entry.
- Exception: None. Persian search keywords and bilingual titles are part of this law, not an exception.
- Test: Every law entry has an English Rule and explanation and fa/en keywords, and fa and en search return the same law first.

## LAW-GEN-16 — سطح مرکزی دو بخش: قوانین و کد — Central level in two parts: laws and code
- Keywords: سطح مرکزی قوانین و کد، کد زیر نظر قوانین، هر کار از قوانین | central level laws and code, code under the laws, every action from the laws
- Rule (EN): The central level of every project has two parts: one part for the laws and one part for the code itself. The code stands under the laws: everything the code does must follow the laws, and anything to be done inside the code is taken from the laws first. No code change, feature, fix or behaviour exists outside a governing law; if no law covers it, the law is written and approved first, then the code follows it. Where code and law disagree, the law wins and the code is corrected, or the conflict is recorded openly in the law itself, never silently.
- Explanation: Laws are the single governing source and code is their execution. Reading order is always laws first, then code, so front, back and bots never drift apart.
- Scope: Every project, every part and every code change.
- Exception: None.
- Test: Every code change names its governing law ids; a change with no governing law, or code contradicting its law, is returned by the court and the inspector.

## Where project-specific laws live
Template: the RulesSkill project-laws template — id `LAW-<PROJECT>-<AREA>-NN`, scope, English law text and explanation, where each part lives, explicit exceptions, tests and evidence. Reports stay in the user's language.

## LAW-PANELGEN-01 — کامپوننت واقعی، نه لایه نام‌گذاری — Real components, not a naming layer
- Keywords: کامپوننت واقعی پنل، shadcn، سیستم طراحی | real panel components, shadcn ui, design system components
- Scope: Every web and mobile panel.
- Rule (EN): React panels use real shadcn/ui components; non-React panels use an equivalent real component system. A naming layer, name map, empty wrapper or hand-made markup named as a component is forbidden.
- Explanation: Check the existing design system before building a component; rebuilding the same thing is a defect.
- Exception: None.
- Test: Component list per page with its real source, checked in code and on the rendered page.

## LAW-PANELGEN-02 — انیمیشن با Motion برای همه — Motion animation for everyone
- Keywords: انیمیشن با Motion برای همه، حرکت آرام پنل، کاهش حرکت | Motion animation for everyone, calm panel motion, reduced motion
- Scope: Every panel and every web user interface, without exception.
- Rule (EN): All interface animation uses the Motion library: motion/react in React interfaces and the Motion package in non-React web interfaces. Animation only serves feedback, continuity and state change; it is short and calm, never delays navigation or loses place, and reduced-motion is always respected. A hand-made animation system beside Motion is a defect; if Motion cannot run, the interface still works completely without animation and the reason is recorded.
- Explanation: One Motion-based motion language across every panel and web interface; large lists never animate item by item and numbers count with English digits.
- Exception: None.
- Test: Main journey with reduced-motion on and off, no layout jump and no click delay.

## LAW-PANELGEN-03 — صفحه کامل نه پاپ‌آپ — Full page not popup
- Keywords: صفحه کامل نه پاپ‌آپ، مدیریت در صفحه کامل | full page not popup, management full page
- Scope: Management, editing, reporting, settings and multi-step work.
- Rule (EN): Management, editing, reporting and multi-step work use full pages, not popups. The only exceptions are short confirmation, mobile sheet, command palette and named short details.
- Explanation: Tabs inside details only swap the content of that surface and never reopen or refresh it.
- Exception: Only the named exceptions; silence is not an exception and a new exception needs a court ruling.
- Test: Click every management path to a full page; existing popups are only in the exception list.

## LAW-PANELGEN-04 — بدون رفرش و پرش اسکرول — No refresh scroll jump
- Keywords: بدون رفرش و پرش اسکرول، حفظ جای کاربر | no refresh scroll jump, preserve user place
- Scope: Every panel and every interaction.
- Rule (EN): No click, tab, filter, selection or detail opening refreshes the page or jumps scroll; selection, filters, drafts and user place are preserved.
- Explanation: In-place updates change only the part that must change.
- Exception: None.
- Test: Full journey with filter, selection and draft, into details and back, all preserved without refresh.

## LAW-PANELGEN-05 — کلیک فضای خالی ناوبری ندارد — Empty-space click does not navigate
- Keywords: کلیک فضای خالی، ناوبری ناخواسته | empty space click, unintended navigation
- Scope: Every panel.
- Rule (EN): Clicking empty space never navigates and never returns the user to a dashboard; only a clear control acts, and every inner surface has a clear back path.
- Explanation: If a whole surface is one control, that must be clear and accessible to the user.
- Exception: None.
- Test: Click empty space on cards, rows and backgrounds and confirm no navigation.

## LAW-PANELGEN-06 — برچسب کامل و تک‌خطی، بدون بریدگی — Complete single-line labels, no truncation
- Keywords: بریدگی برچسب پنل، برچسب تک‌خطی کامل | panel label truncation, complete single line label
- Scope: Interface labels, menus, buttons, tabs and titles.
- Rule (EN): Interface labels are complete and single-line; truncation and ellipsis for interface labels are forbidden. Only user data may truncate, with the full text reachable.
- Explanation: If a label does not fit, shorten the text, widen the surface or redesign the section.
- Exception: Only user data with the full text reachable.
- Test: Longest label in every language at about 390 width and a truncation scan of every page.

## LAW-PANELGEN-07 — کارت جادار و دکمه هم‌اندازه — Spacious cards and equal buttons
- Keywords: کارت جادار موبایل، دکمه هم‌اندازه، ردیف برچسب مقدار | spacious mobile card, equal buttons, label value row
- Scope: Cards, rows and sections, mobile first.
- Rule (EN): Mobile cards are spacious with label and value rows; buttons in one card are equal size; a two-line label means redesign the section; filler cards are forbidden.
- Explanation: Every card, number and button must support a user decision or action.
- Exception: None.
- Test: Mobile screenshot of every card: equal buttons, single-line labels, no filler card.

## LAW-PANELGEN-08 — منوی کناری دسته‌بندی‌شده درختی — Categorized tree sidebar
- Keywords: منوی کناری موبایل، منوی درختی دسته‌بندی‌شده | mobile sidebar, categorized tree menu
- Scope: Main navigation on mobile, tablet and desktop.
- Rule (EN): The sidebar is categorized and tree-shaped, every category opens its submenu, the active state is clear, labels are single-line and the menu footer is compact.
- Explanation: Sub-items of an entity open under that entity; domain switching is a small corner control.
- Exception: None.
- Test: Open every category on mobile and desktop; active state, single-line labels and compact footer in screenshots.

## LAW-PANELGEN-09 — آیکون و فونت داخلی و پایدار — Internal stable icons and fonts
- Keywords: آیکون داخلی پنل، فونت داخلی، بدون CDN | internal panel icons, internal font, no CDN
- Scope: Every panel.
- Rule (EN): Icons match their action, come from one internal set, never disappear after opening or navigation, and fonts and icons never depend on a CDN.
- Explanation: Action icons have accessible names and decorative icons are hidden from assistive technology.
- Exception: None.
- Test: Render with no external requests and check icons after navigation and submenu opening.

## LAW-PANELGEN-10 — جستجو و فیلتر چسبان و قابل سوایپ — Sticky searchable filter row
- Keywords: جستجوی چسبان، ردیف فیلتر، سوایپ افقی | sticky search, filter row, horizontal swipe
- Scope: Every searchable and filterable list.
- Rule (EN): Search and the filter and tab row stay sticky and side by side, and swipe horizontally on touch when they overflow the phone width.
- Explanation: The active filter is clear and survives returning from details.
- Exception: None.
- Test: Scroll a long list on mobile: sticky row, horizontal swipe and preserved active filter.

## LAW-PANELGEN-11 — اکشن ردیف در منوی سه‌نقطه — Row actions in a three-dot menu
- Keywords: منوی سه‌نقطه ردیف، اکشن همیشه قابل دسترس | three dot row menu, always reachable actions
- Scope: Cards and rows of every list.
- Rule (EN): Row and card actions live in an always-reachable three-dot menu; no action is hover-only and destructive actions are separated and confirmed.
- Explanation: The main action stays clear and separate from the three-dot menu.
- Exception: None.
- Test: Reach every action by touch and keyboard on mobile and desktop, without hover.

## LAW-PANELGEN-12 — جدول دسکتاپ واقعی و کارت موبایل — Real desktop table, mobile cards
- Keywords: جدول دسکتاپ، کارت موبایل داده | desktop table, mobile data cards
- Scope: Tabular data in every panel.
- Rule (EN): Desktop shows a real table and mobile shows the same data as cards; tables are never silently clipped on mobile.
- Explanation: Data order and meaning are identical in table and card form.
- Exception: None.
- Test: Same data at 390 and at 1280 to 1920 with the longest values.

## LAW-PANELGEN-13 — چیدمان واقعی هر اندازه — Real layout for each size
- Keywords: چیدمان موبایل تبلت دسکتاپ، نقطه شکست سایدبار | mobile tablet desktop layout, sidebar breakpoint
- Scope: Every panel on mobile, tablet and desktop.
- Rule (EN): Each size has a real layout, never a stretched mobile or shrunk desktop; tablet and sidebar breakpoints are recorded and sticky bars never cover the last row.
- Explanation: Below 768 is mobile, 768 to 1099 is tablet with a narrow rail and overlay, from 1100 a full sidebar; a project may record other numbers but may not stay without breakpoints.
- Exception: Breakpoint numbers may change when recorded in the project law.
- Test: Screenshots and clicks at 390, 768, 1024 and 1280 to 1920 with zero overflow.

## LAW-PANELGEN-14 — راست‌چین و چپ‌چین، رقم انگلیسی، چندزبانه — RTL, LTR, English digits, multilingual
- Keywords: راست‌چین چپ‌چین پنل، رقم انگلیسی، تعویض زبان زیرپنل | RTL LTR panel, English digits, language switch subpanel
- Scope: Every multilingual panel.
- Rule (EN): RTL and LTR use logical properties, digits are always English 123, no interface text is hard-coded, and language switching works inside every sub-panel.
- Explanation: Navigation and directional icons mirror; clocks, media controls, chart data direction, logos, numbers and codes do not. Mixed-direction values stay readable with direction isolation.
- Exception: None.
- Test: Every language and sub-panel on mobile and desktop, longest translation, English digits and in-sub-panel language switch.

## LAW-PANELGEN-15 — توکن معنایی روشن و تیره — Semantic light and dark tokens
- Keywords: توکن معنایی پنل، تم روشن تیره، بدون رنگ خام | semantic panel tokens, light dark theme, no raw color
- Scope: Every panel.
- Rule (EN): Color, spacing, radius and typography come from semantic tokens of one source for light and dark themes; hard-coded raw color in components is forbidden.
- Explanation: Color carries meaning for status, money, danger and the main action, and meaning is never carried by color alone.
- Exception: Brand or chart color recorded in the design system.
- Test: Every page in light and dark themes and a raw-color scan of components.

## LAW-PANELGEN-16 — حالت‌های کامل با راه بازیابی — Complete states with recovery
- Keywords: حالت خالی خطا آفلاین پنل، راه بازیابی | empty error offline panel states, recovery path
- Scope: Every page and data section.
- Rule (EN): Loading, empty, error, offline, permission and success states exist for every data section, and every error explains and offers recovery.
- Explanation: Forms have visible labels and inline validation and never lose user data on error.
- Exception: None.
- Test: Build and click every state with test data and prove every recovery path.

## LAW-PANELGEN-17 — تایید پیامد و دکمه قدیمی — Consequence confirmation and stale actions
- Keywords: تایید مبلغ حذف، دلیل اقدام، دکمه قدیمی | amount delete confirmation, action reason, stale button
- Scope: Money, deletion, blocking and irreversible or sensitive actions.
- Rule (EN): Money, destructive and sensitive actions confirm amount and consequence and take a reason where required; a stale page or button never acts on fresh state and the server rejects it.
- Explanation: Where it is safe, undo replaces extra confirmation.
- Exception: None.
- Test: Sensitive action with amount and consequence, required reason, and a stale-page action rejected after state change.

## LAW-PANELGEN-18 — ماسک داده حساس — Mask sensitive data
- Keywords: ماسک داده حساس پنل، نمایش امن | mask sensitive panel data, safe display
- Scope: Sensitive data in every panel.
- Rule (EN): Sensitive data is masked, the server never sends extra sensitive data to the panel, and reveal is an explicit authorized recorded action.
- Explanation: Masking is not only visual; sensitive internal details are never shown to ordinary users.
- Exception: None.
- Test: Check server responses and pages for unmasked sensitive data and authorized and unauthorized reveal.

## LAW-PANELGEN-19 — داده نمایشی وارد حالت عادی نمی‌شود — Demo data never enters normal mode
- Keywords: داده نمایشی پنل، حالت عادی | demo data panel, normal mode
- Scope: Every panel.
- Rule (EN): Demo and test data never enter normal mode; a demo mode is separate and labeled, and missing data is shown as an empty state.
- Explanation: Fake numbers and cards on a real page are forbidden.
- Exception: None.
- Test: Normal mode with real test data and the empty state, with no fake numbers.

## LAW-PANELGEN-20 — سطح شناور و پاپ‌آپ روی محتوا نمی‌نشیند — Floating surfaces never cover content
- Keywords: دکمه شناور پشتیبانی، پاپ‌آپ viewport، safe area | floating support button, popup viewport, safe area
- Scope: Floating buttons, support, popups and sheets.
- Rule (EN): Floating and support surfaces never cover card content; allowed popups and sheets use the visible viewport and safe-area and scroll to the last action.
- Explanation: Opening, closing and reopening never traps scroll, never reopens by itself and returns focus correctly.
- Exception: None.
- Test: Open, scroll to the last action, close and reopen at short mobile height.

## LAW-PANELGEN-21 — داشبورد مرکز تصمیم — Dashboard as decision center
- Keywords: داشبورد مرکز تصمیم، دسترسی سریع پنل | dashboard decision center, panel quick access
- Scope: Dashboard and start page of every panel.
- Rule (EN): The dashboard is a decision center, not a warehouse of everything; quick access tiles and a categorized menu lead to each section page.
- Explanation: Dashboard numbers come from the real source, never the browser and never fake data.
- Exception: None.
- Test: Journey from dashboard to every section with no piled-up section and no duplicate link.

## LAW-PANELGEN-22 — دامنه جدا، زبان دیداری یکی — Separate domains, one visual language
- Keywords: دامنه مدیریت کنسول مشتری، پنل هر واحد | management customer console domain, unit panel scope
- Scope: Higher management, customer console and each unit panel.
- Rule (EN): Management and customer console are separate domains with one visual language; each unit panel lives with that unit and only higher management sits higher.
- Explanation: Entering a unit panel is a separate surface with a clear back path.
- Exception: None.
- Test: Check the domain of every page, the back path and one visual language in screenshots.

## LAW-PANELGEN-23 — سیستم طراحی مشترک یک بار — Shared design system, built once
- Keywords: سیستم طراحی مشترک، کامپوننت مشترک یک بار | shared design system, shared component once
- Scope: All panels of one set.
- Rule (EN): The design system and shared components are built once in the shared place and every panel uses them; per-panel duplicates are forbidden.
- Explanation: A new pattern is approved before it spreads to every panel.
- Exception: None.
- Test: Search for duplicate components across panels and prove all use the shared source.

## LAW-PANELGEN-24 — دسترس‌پذیری، عملکرد و سفر کامل — Accessibility, performance and full journey
- Keywords: دسترس‌پذیری پنل، هدف لمسی، سفر کامل کاربر | panel accessibility, touch target, full user journey
- Scope: Every panel, before delivery.
- Rule (EN): WCAG 2.2 AA, touch targets at least 44px, visible focus and full keyboard use, no layout shift, and a full user journey tested at 390, 768, 1024 and 1280 to 1920 with zero console errors and zero overflow before delivery.
- Explanation: A successful build alone is not delivery.
- Exception: None.
- Test: Full journey report with sizes, screenshots, 0 console errors, zero overflow and keyboard and focus checks.

## LAW-PANELGEN-25 — نشست و امنیت مرورگر پنل — Panel session and browser security
- Keywords: نشست پنل CSRF XSS، امنیت مرورگر پنل | panel session CSRF XSS, panel browser security
- Scope: Every panel with login, management and customer console.
- Rule (EN): Panel authentication and sessions are server-enforced: session cookies are HttpOnly, Secure and SameSite, state-changing requests are CSRF-protected, output is escaped against XSS with a Content-Security-Policy, CORS allows only named origins, and management and customer domains reject cross-domain and cross-tenant access on the server, not only in the interface. Permission states in the interface never replace server authorization.
- Explanation: Domain separation and permission screens are not security by themselves; the server rejects forged, cross-site and cross-tenant requests even when the interface hides them.
- Exception: None.
- Test: Negative tests for CSRF, stored and reflected XSS, session fixation and theft, CORS from an unnamed origin, and server-side cross-domain and cross-tenant access with test accounts.

## LAW-FILEPKG-01 — استاندارد فایل و package، کل کد در یک فایل نه — File and package standard, not all code in one file
- Keywords: استاندارد فایل و پکیج، ساختار حرفه‌ای فایل‌ها | file and package standard, professional file structure
- Scope: All code of every project.
- Rule (EN): All code is never dumped in one file; structure is professional and split by domain and responsibility, each file has one clear responsibility and a maintainable size judged by readability, single responsibility and separate testability, with standard naming and placement.
- Explanation: A file with several unrelated responsibilities, or one that must be read whole for a small change, is a defect split in the same work.
- Exception: Only explicit in the project law with reason, court approver, compensating control, maximum duration and review date; after the review date the exception expires and the law applies in full until re-approved.
- Test: Review the file tree and each new or changed file responsibility; every part is findable by name and place.

## LAW-FILEPKG-02 — کد تکراری ممنوع، بخش مشترک package مشترک — No duplicate code, shared part as a shared package
- Keywords: کد تکراری ممنوع، پکیج مشترک، ماژول مشترک | no duplicate code, shared package, shared module
- Scope: All code and all parts of a set.
- Rule (EN): Duplicate code is forbidden; every shared part becomes one shared package or module that everyone uses, built once if missing, and only the project-specific part stays in the project.
- Explanation: A copied or forked shared capability is a defect corrected on the spot.
- Exception: Only explicit in the project law with reason, court approver, compensating control, maximum duration and review date; after the review date the exception expires and the law applies in full until re-approved.
- Test: Search for duplicated shared capability and prove every part uses the one shared package.

## LAW-FILEPKG-03 — وابستگی یک‌طرفه و مرز روشن package — One-way dependencies and clear package boundaries
- Keywords: وابستگی یک‌طرفه، مرز پکیج، بدون چرخه وابستگی | one way dependencies, package boundary, no dependency cycle
- Scope: Every package and module.
- Rule (EN): Dependencies between packages are one-way and acyclic; each package boundary is clear and small, internals stay hidden, and project-specific parts never leak into a shared package.
- Explanation: A shared package never depends on a specific project.
- Exception: Only explicit in the project law with reason, court approver, compensating control, maximum duration and review date; after the review date the exception expires and the law applies in full until re-approved.
- Test: Check the package dependency graph for cycles and project leakage into shared packages.

## LAW-FILEPKG-04 — تست کنار همان بخش و کامنت لازم — Tests beside the part, comments where needed
- Keywords: تست کنار بخش، کامنت توضیحی، تست تکرار و وابستگی | tests beside the part, explanatory comments, duplication dependency tests
- Scope: All code of every project.
- Rule (EN): Tests live beside the part they test, including duplication and dependency tests; comments explain why where needed; generated and vendored files are separate and marked.
- Explanation: Comments explain why, contracts, traps and unclear decisions; comments repeating the code are forbidden.
- Exception: Only explicit in the project law with reason, court approver, compensating control, maximum duration and review date; after the review date the exception expires and the law applies in full until re-approved.
- Test: Tests beside every changed part run, and generated and vendored files are separate and marked.

## LAW-DBSEC-01 — بررسی امنیتی دیتابیس قبل از تحویل — Database security review before delivery
- Keywords: بررسی امنیتی دیتابیس، بررسی امنیتی SQL | database security review, SQL security review
- Scope: Every SQL, schema, migration and query change and every relational, document, cache, queue and data-file database.
- Rule (EN): Every SQL, schema, migration and query change and every database is security-reviewed before delivery by a security specialist and a database specialist separate from the author; an open P0 stops delivery.
- Explanation: It works, without security review and negative tests, means it is not done.
- Exception: None.
- Test: Separate review report with reviewer roles, change scope, negative tests and each result.

## LAW-DBSEC-02 — تزریق SQL و جدایی مستاجر — SQL injection tenant isolation
- Keywords: تزریق SQL و جدایی مستاجر، query پارامتری | SQL injection tenant isolation, parameterized query
- Scope: Every query and all multi-tenant data.
- Rule (EN): SQL and NoSQL injection is closed with parameterized queries; tenant identity comes from the credential, never user input; tenant isolation is enforced with mandatory RLS or a proven equivalent and a two-tenant test.
- Explanation: Identifiers, sorting and column names come from an allowlist, never free input.
- Exception: None.
- Test: Injection tests and two-tenant read, write and delete cross-access and forged tenant id tests.

## LAW-DBSEC-03 — کمترین دسترسی و جدا بودن نقش‌ها — Least privilege and separate roles
- Keywords: کمترین دسترسی دیتابیس، نقش runtime، بدون superuser | least privilege database, runtime role, no superuser
- Scope: Every database and connecting service.
- Rule (EN): The runtime role has no superuser, no BYPASSRLS and least privilege; owner and migration roles are separate from runtime; each service reaches only its own data.
- Explanation: Owner and migration credentials never exist in the runtime environment, and direct access to another service database is closed unless the court explicitly contracts it.
- Exception: Only explicit in the project law with reason, court approver, compensating control, maximum duration and review date; after the review date the exception expires and the law applies in full until re-approved.
- Test: Check real roles and access of every service and attempt access outside its scope.

## LAW-DBSEC-04 — secret و رمزنگاری و ماسک داده — Secrets, encryption and data masking
- Keywords: secret دیتابیس، رمزنگاری داده، ماسک داده حساس | database secret, data encryption, sensitive data masking
- Scope: Every database, log and backup.
- Rule (EN): Secrets and DSNs stay out of code, logs and reports; data is encrypted in transit and at rest; sensitive data is masked and audit logs carry no sensitive data.
- Explanation: Audit logs record actor, time and result of sensitive actions without sensitive data or secrets.
- Exception: None.
- Test: Scan code, logs and reports for secrets, DSNs and unmasked sensitive data; check encryption in transit and at rest.

## LAW-DBSEC-05 — درستی داده، پول و سهمیه — Data integrity, money and quota
- Keywords: تراکنش پول سهمیه، idempotency دیتابیس، constraint یکتایی | money quota transaction, database idempotency, unique constraint
- Scope: Money, quota, counters and data where double counting or loss causes damage.
- Rule (EN): Constraints and uniqueness live in the database; money and quota use transactions and idempotency so retries, replay and concurrency never apply twice.
- Explanation: Invalid states are closed by constraints and manual sensitive-data fixes are audited.
- Exception: None.
- Test: Concurrent execution, retry and replay of the same request produce exactly one effect and no invalid state.

## LAW-DBSEC-06 — migration و backup و عملکرد امن — Safe migration, backup and performance
- Keywords: migration افزایشی، rollback backup دیتابیس، query سنگین | additive migration, database rollback backup, heavy query
- Scope: Every schema change and expensive query.
- Rule (EN): Migrations are additive with rollback; backup restore is proven, not only taken; heavy queries are bounded by index, timeout, pool and result limits; data deletion and retention follow a clear enforceable rule.
- Explanation: An unbounded query on a large table is forbidden.
- Exception: Only explicit in the project law with reason, court approver, compensating control, maximum duration and review date; after the review date the exception expires and the law applies in full until re-approved.
- Test: Migration and rollback on a test copy, proven restore, heavy query with timeout and result cap, deletion and retention executed by rule.

## LAW-SEC-01 — هکر دفاعی همیشه حاضر — Always-on defensive hacker
- Keywords: هکر دفاعی همیشه حاضر، متخصص امنیتی ثابت | always-on defensive hacker, standing security specialist
- Scope: All parts; extraction, court, execution and inspection of every part.
- Rule (EN): A standing defensive hacker, separate from the author, is present in extraction, court, execution and inspection of every part, maps the attack surface from the start, and works only locally on our own system with test data.
- Explanation: The defensive hacker only works on our own system, locally, with test data; external attacks and touching real tokens, servers and keys are forbidden.
- Exception: None.
- Test: Defensive hacker role name and attack surface in the secretary sheet, court ruling and inspector report of every part.

## LAW-SEC-02 — تست منفی امنیتی و دروازه P0 — Security negative tests and the P0 gate
- Keywords: تست منفی امنیتی، دروازه P0، dissent امنیتی | security negative tests, P0 gate, security dissent
- Scope: All parts, including database, panel, bot, backend and support.
- Rule (EN): The defensive hacker runs local negative tests for forgery, replay, cross-tenant access, confirmation and quota bypass, stale callback and buttons, injection, SSRF, traversal, secret and data leakage, money, deletion and broadcast abuse, and data extraction through support or agents; a P0 finding closes delivery and the next part, and security dissent is recorded and never deleted.
- Explanation: Security dissent stays recorded even when the court rules against it.
- Exception: None.
- Test: Negative test list per part with results, evidence, finding status and recorded dissent.

## LAW-EXTCONN-01 — امنیت اتصال خارجی، هر گونه بدون استثنا — External connection security, every kind without exception
- Keywords: امنیت اتصال خارجی، هر اتصال شبکه‌ای | external connection security, every network connection
- Scope: Every kind of external connection in all parts.
- Rule (EN): Every kind of external connection without exception is under the security law; owner, purpose and data in and out are registered, only necessary data and least privilege are sent, and an unregistered connection is a defect.
- Explanation: API, webhook, websocket, messenger, payment, email, file, CDN, download, upload, AI service and every other network connection are all covered.
- Exception: None.
- Test: Complete external connection list with owner, purpose and data in and out, and no unregistered connection in code or network.

## LAW-EXTCONN-02 — وب‌هوک و SSRF و احراز اتصال — Webhook SSRF and connection authentication
- Keywords: وب‌هوک و SSRF، امضای پیام و replay | webhook SSRF, message signature replay
- Scope: Every inbound and outbound external connection.
- Rule (EN): Every external connection has authentication, message signature, replay and time checks, TLS, destination and redirect validation, and SSRF, traversal and DNS rebinding closed; input shape, size and file type are validated and secrets stay out of code and logs with a clear key rotation rule.
- Explanation: Internal and private destinations are unreachable through an external connection.
- Exception: None.
- Test: Negative tests for forged messages, replay, internal destinations, private redirects and invalid file type and size, with test data locally.

## LAW-EXTCONN-03 — قطع و خطا و سقف اتصال خارجی — External connection failure and limits
- Keywords: قطع سرویس خارجی، timeout retry idempotency، سقف هزینه اتصال | external service outage, timeout retry idempotency, connection cost cap
- Scope: Every external connection.
- Rule (EN): Every external connection has timeout, bounded retry, idempotency, rate limit, cost cap and quota; failure is fail-closed for money and access, a broken external response is never valid data, and the standing defensive hacker reviews every new or changed connection before delivery.
- Explanation: Connection logs and audit carry no sensitive data or secrets.
- Exception: None.
- Test: Negative tests for broken responses, service outage, repeated retry and cost and quota caps, with test data locally.

## Per-bot application registry (one court per bot, 2026-12-31)

Every bot was checked one by one against the laws above. Verdicts are conditional
approval with sale closed until the listed P0 items close, unless stated otherwise.
Full evidence per bot lives in the stage report parts named in the last column.

| Bot | Court verdict | Jury | Main P0 blockers | Evidence |
|---|---|---|---|---|
| Creator bot | conditional, sale closed | 10-2 | shared secret identity, no RLS, manual token path vs LAW-CREATE-01, fa only | part-core-fa.md |
| Wallet and payment bot | conditional, sale closed | 9-3 | legacy pay path, treasury cap owner decision, card-to-card place owner decision | part-core-fa.md |
| Ads bot | conditional, sale closed | 10-2 | per-instance identity, legacy per-bot link, publisher side, RLS | part-core-fa.md |
| Guardian bot | conditional, sale closed | 10-2 | panel dist missing, live Telegram journey unproven | part-existing-pvme-fa.md |
| Member bot | conditional, sale closed | 11-1 | live NATS and per-instance identity, double count after crash | part-existing-pvme-fa.md |
| Promo bot | conditional, sale closed | 9-3 | platform helper and premium external levels without own law, popup forms | part-existing-pvme-fa.md |
| Uploader bot | conditional, sale closed | 8-4 | paneldev demo token in product tree, payment callback signature law, oversized files | part-existing-pvme-fa.md |
| VPN bot | conditional, sale closed | 7-5 | LAW-BOT-VPN-08 written TLS/http exception with pin, SSRF guard, token hash+sealed applied 2026-12-31; live panel approval C-VPNLIVE, panel dist, full clean test run C-VPNTEST, api token law remain | part-existing-pvme-fa.md |
| Channel-post bot | law approved, sale closed | 10-2 | code outside official repositories, unsigned callback, in-memory store | part-group-a-fa.md |
| Paid-subscription bot | law approved, sale closed | 9-3 | code outside official repositories, no product schema | part-group-a-fa.md |
| Giveaway bot | law approved, sale and network demo closed | 10-2 | code outside official repositories, panel cookie and CSRF, legal review open | part-group-a-fa.md |
| Shop-support bot | law approved, sale closed | 8-4 | code outside official repositories, shop base duality, token in URL and log | part-group-a-fa.md |
| Anonymous-chat module | module confirmed, standalone sale closed | 10-2 | not installed in a real host, demo secret in main path | part-group-a-fa.md |
| AI-credit bot | law approved, sale and connection closed | 10-2 | no code in official repositories, shared master secret, no RLS in gateway | part-group-b-fa.md |
| Digital-shop bot | law approved, build and sale closed | 11-1 | no code or supplier schema in official repositories | part-group-b-fa.md |
| Downloader bot | law approved, resolver and sale closed | 9-3 | no code in official repositories, SSRF and copyright dissent recorded | part-group-b-fa.md |
| Music bot | law approved, build and sale closed | 10-2 | no code in official repositories, STT and licence open | part-group-b-fa.md |
| PVME bot | local sample approved, product and sale closed | 12-0 | code outside official repositories, in-memory store, single-file panel | part-existing-pvme-fa.md |

## LAW-UNUSED-01 — کد استفاده‌نشده و بی‌قانون — Unused and unlawed code
- Keywords: کد استفاده‌نشده، کد بی‌قانون، حذف با حکم دادگاه | unused code, unlawed code, delete by court ruling
- Scope: Every function, file, package, endpoint, button, callback, setting, table, service and half-built capability in every repository.
- Rule (EN): Anything in code that is unused or connected to no governing law is sent to the laws, even the smallest item. The court either writes its law and puts it to use, or deletes it by ruling. Silent dead code, silent stubs in the normal path and silent duplicate copies are forbidden. The registry of such items is kept with file and line evidence, the governing law or its absence, the court proposal and the deletion risk, and is re-scanned every cycle.
- Explanation: Dead code hides unwritten law and breaks the central level of LAW-GEN-16; every item is either governed and used, or removed openly.
- Exception: None. Test-only fakes live beside tests and are marked as test code.
- Test: The unused-code scan report lists every item with evidence; each item ends used under a named law or deleted by a recorded ruling; no item stays silent.
- Applied: first scan 2026-12-31 found 495 tabled items and 919 exact duplicate file groups across CreatorBot and CreatorBot-Products, mainly kit, webkit, platform-contracts and platform-sdk-go mirrors, 23 shared packages without import, unwired kit packages (entitlementissuer, expirybackup, botdb, traffic, signedenvelope, payments mirror) and 27 NotImplemented panel responses in the normal path. Approved deletions in this cycle: dead ads constants LinkMaking, LinkDropped, SettlementVoided and StartQBot. The rest stay registered with sale closed where they touch money or access, until used under law or deleted by ruling; go vet and staticcheck U1000 must run in a Go environment before any further deletion.
