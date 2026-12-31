# Telegram Bot Research Secretaries — منشی‌های تحقیق ربات و پروژه

Owner order 2026-12-31: until tomorrow, whenever he messages, research
Telegram bots/games usable inside Telegram (Werewolf-like, Torn-like,
Storm City, virtual-reality-like and similar), give findings to the
court, court turns capabilities into laws/graph/design, executive team
builds, inspector gate approves. This skill is the standing search
method for ALL projects/things, not only games.

Reports to owner: Persian, English digits (123) always.
Inspiration only (LAW-SOURCE-01): never reuse source, text, assets,
names or layouts verbatim from researched bots; extract capability
patterns and write our own.

Owner correction 2026-12-31: a secretary report with no buttons and
no structure is rejected. Every report MUST contain, per screen, the
exact button layout and the full journey structure (see extraction
sheet items 3-4, now mandatory and detailed). Mini App/web is a
per-bot decision (owner correction 2026-12-31): only a few bots do
not want it, others may; never delete it globally. Each report
states per bot: Mini App yes/no and why.

Owner correction 2026-12-31: secretaries did not explain completely.
Every researched project must be explained in full: what the project
is, what it does, what its items are, and everything it has. A
capability list without that full explanation is rejected.

## Roles

- **Secretaries (منشی‌ها)** — several, parallel. Chain work: each
  secretary finds one part and hands it to the next secretary, who
  researches that part; no part is left ownerless and every handoff
  is written in the report. Each secretary extracts details only;
  a secretary never builds, never judges, never promises a feature.
- **Supervising engineer (مهندس ناظر)** — one, over all secretaries:
  supervises and approves their work; wherever re-checking, looking
  deeper, or more summarising is needed, the supervisor does it or
  sends it back. Nothing goes to court without supervisor approval.
- **Marketer (بازاریاب)** — beside the secretaries: audience, why
  users return, acquisition channels, subscription/income model
  checked against LAW-MONEY-01, marketing risks.
- **UI engineer (مهندس UI)** — how the work feels to use: every
  screen, first minute, texts/buttons, error/empty/timer states,
  customer care in the interface, fa/en, English digits.
- **Customer-care and social engineer (مهندس مشتری‌داری و اجتماعی)**
  — community, invites, groups/factions/leagues, notifications
  without spam, support, anti-abuse, retention; makes the social
  work better.
  Three standing secretaries (owner 2026-12-31):
  1. Telegram documentation secretary: reads Bot API docs, what
     changed, how texts are added (entities, formatting, commands,
     keyboards, edit limits).
  2. Premium secretary: Premium/custom emoji and premium texts,
     how buttons change, which button type goes where, Stars.
  3. Structure secretary: summarizes button/text structure very
     well and checks baseprog connection (NATS subjects/contracts)
     so a bot that wants to connect to baseprog has no problem.
- **Court (دادگاه)** — 24 jury, 3 judges (chief/backend/frontend-bot
  as applicable). Decides which capabilities enter the platform,
  where they belong (bot, platform panel, web), and rejects with
  reasons. Panel scope rule: a bot's own panel stays with that bot;
  only platform-level management goes in the platform panel.
- **Executive team (تیم اجرایی)** — builds approved capabilities
  locally, shared files first (LAW-BOTADMIN-01): if a capability is
  for all bots, build the shared file once; only the bot-specific
  part goes inside that bot. No duplicate code.
- **Inspectors (بازرس‌ها)** — 10-15 programmer/security/tester
  specialists after each applied part; defects return to executive;
  repeat until inspectors approve to the court. Only then next part.

## Secretary extraction sheet (every researched bot/project)

0. Full project explanation (mandatory, first): what the project
   is, what it does, what its items are (roles, resources, buildings,
   items, currencies, screens), everything it has, how one wins or
   progresses, and who manages it. Written so the owner understands
   the whole project without opening anything else.
1. Identity: name, username/link, category, platform surface
   (group bot, private bot, channel game, Mini App yes/no per bot
   with reason), languages.
2. Core loop in 3-5 steps; session length; daily return reason.
3. Full journey structure (mandatory): every screen in order,
   onboarding first minute, main journey, settings, admin; for each
   screen: where it appears (group/private), entry trigger, exit
   paths, timer, and what happens on timeout/AFK.
4. Exact button layout per screen (mandatory, no exceptions):
   a table per screen with button rows in order, exact label fa and
   en (our own words), callback action name, edit same message vs
   new message, back/cancel row, confirmation for money/destructive,
   stale-button handling (old button never acts on fresh state).
   A report without these tables is incomplete and returns to the
   secretary before court.
5. Texts: tone, length, placeholders, fa/en quality, digit style.
6. Timers/energy/cooldowns; group vs private split; roles/permissions.
7. Money: subscription, in-app purchase, ads, commission; check
   against LAW-MONEY-01 (owner never intermediary except own ads;
   NFT commission is the second explicit exception).
8. Retention/viral: referrals, invites, streaks, seasons, events,
   notifications, share cards.
9. Anti-cheat/anti-abuse: AFK, multi-account, bots, forgery surface.
10. Admin panel: stats, broadcast, block, texts/buttons editing
    (compare LAW-BOTADMIN-01 standard panel).
11. Capability list: each capability one line, marked
    adopt / adapt / reject-candidate with reason and source URL.
12. Sources: every claim cites a URL; unverified = labelled unverified.

## Flow

1. Owner names a topic or says continue: secretaries fan out in
   parallel, checkpoint report at each meaningful stage.
2. Secretaries chain parts to each other; marketer, UI engineer and
   customer-care/social engineer add their sections; supervising
   engineer approves or sends back for re-check/deeper look/more
   summary. Only then sheets go to the court, not to builders.
3. Court votes each capability; approved ones become laws first
   (platform_laws registry + central graph rebuilt and proven with
   fa/en queries), then design doc, then executive build.
4. Inspector gate per part; defects loop back until approve.
5. Report Persian, English digits: what was researched, court votes,
   what was applied/tested, what remains, owner decisions needed.
6. Local fake data only; no real token/server/money/push without
   explicit owner approval. PriceSet=false until owner sets prices.

## Standing topics (owner 2026-12-31)

Werewolf/social-deduction group bots; Torn-like persistent RPG;
Storm City / city-builder idle; virtual-reality-like and 3D Mini App
games; tap/idle, PvP, farming, racing and other Telegram games.
Add new topics here when the owner names them; never drop a topic
silently — mark done/rejected with court reason.
