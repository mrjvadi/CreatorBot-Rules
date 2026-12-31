# Game bots and research secretaries laws (LAW-RESEARCH-01, LAW-GAME-01..08)

Court verdict 2026-12-31, jury 24, judges 3, dissent recorded in
`~/workspace/goals/goal/hidden_files/telegram-bots-research-court-fa.md`.
Research: Werewolf/social-deduction group bots, Torn-like persistent
RPG, Storm City/city-builder idle, Telegram Mini App games incl
3D/VR-like, tap/idle, merge, racing, farming, PvP. Inspiration only
(LAW-SOURCE-01): no source, text, asset, name or layout reuse.
Governing: LAW-GRAPH-01, LAW-NOSKIP-01, LAW-MONEY-01, LAW-PAY-01,
LAW-BOTADMIN-01, LAW-BOTUI-01, LAW-PANEL-01, LAW-DIGITS-01,
LAW-TENANT-01, LAW-CACHE-01, LAW-DAFTAR-01, LAW-BACKUP-02.
Keywords: بازی تلگرام, telegram game, گرگینه, werewolf, مافیا, mafia,
شهر, city builder, idle, Mini App game, واقعیت مجازی, virtual reality,
3D game, منشی تحقیق, research secretary, قابلیت بازی, game capability.

## LAW-RESEARCH-01 — Secretaries research, court decides, executive builds, inspector approves
- Status: approved, jury 24-0, judges 3-0, 2026-12-31.
- Scope: all sections, all projects.
- Rule: secretaries are a court capability (owner 2026-12-31):
  before the court sits, several secretaries in parallel research
  and extract details of any bot/project/thing (core loop, full
  journey structure, exact button layout per screen, texts, timers,
  money, retention, anti-cheat, admin, Mini App yes/no per bot) with
  cited sources, inspiration only. Three standing secretaries:
  1 Telegram documentation, 2 Premium/buttons, 3 structure +
  baseprog connection. Secretaries never build or judge;
  court judges on their sheets. Court 24 jury + 3 judges
  decides capabilities; approved ones become laws + graph first, then
  design, then executive build with shared files; inspectors gate each
  part until approve. Skill: telegram_bot_research_secretaries.
- Test: skill exists, graph node present, fa/en queries return law.

## LAW-GAME-01 — Shared game kit, never per-game duplicate code
- Status: approved, jury 23-1, 2026-12-31. Amended owner correction
  2026-12-31: Mini App/web is per-bot decision, not global delete
  (only a few bots do not want it, others may); secretary reports
  must carry exact button
  layout per screen and full journey structure or they are rejected.
- Rule: shared Telegram game kit (inline/reply button screens,
  edit-vs-new-message, fa/en, English digits), economy, quest,
  referral, leaderboard and anti-cheat are shared platform files
  built once; a game bot adds only its own game part. Same rule as
  LAW-BOTADMIN-01 shared files.
- Where: design doc telegram-bots-research-court-fa.md; code queued.

## LAW-GAME-02 — Server-authoritative game state
- Status: approved, jury 24-0, 2026-12-31.
- Rule: client never decides points, energy, currency, votes, roles
  or rewards. Only where a bot has a Mini App (per-bot decision)
  server validates initData HMAC and freshness, batches
  actions with sequence/idempotency, caps human rate, rejects replay
  and forged callbacks; anti-cheat scores timing/cluster/collusion,
  shadow-queues prizes, appeal through support tickets.

## LAW-GAME-03 — Social deduction group game pattern
- Status: approved, jury 22-2, 2026-12-31.
- Rule: Werewolf/Mafia-like bot: group lobby with join timer and
  extend, secret roles by private message only (player must Start bot
  first), night actions by private inline buttons, day discussion in
  group, private vote, balanced and chaos modes, AFK/flee handling,
  group config in private admin menu (language, max players, role
  visibility), standard admin panel per LAW-BOTADMIN-01. Roles and
  texts are our own writing.

## LAW-GAME-04 — Persistent city/RPG pattern
- Status: approved, jury 21-3, 2026-12-31.
- Rule: Torn-like and city-builder games: energy/nerve-style bars
  with refill timers, stats training, jobs/crimes/missions, factions/
  clans with perks and wars, player market, property, seasons/events,
  tutorial missions first week. State in bots Postgres per region
  (LAW-TENANT-02), cache behind Dragonfly gateway, every money move
  in daftar/ledger. No real-money gambling mechanics.

## LAW-GAME-05 — Idle/merge/tycoon loop, no tap-to-earn promise
- Status: approved, jury 23-1, 2026-12-31.
- Rule: idle/merge/farming loop: action, energy, soft currency,
  upgrades, passive income with claim cap, daily streak/combo/quest,
  leagues. Never sell tap-now-get-rich, airdrop or token promises;
  points have no cash value and say so. Retention is measured
  D1/D7/D30, not signups.

## LAW-GAME-06 — Game money: subscription and Stars items only
- Status: approved, jury 22-2, 2026-12-31.
- Rule: game revenue is subscription/season pass and digital items
  through the single shared payment place (kit/payments, botpay;
  Telegram Stars where Telegram requires it for digital goods).
  No escrow prize pools, no deposit-winner-takes-pot, no withdrawable
  balance: owner is never money intermediary (LAW-MONEY-01) unless he
  explicitly approves an exception with legal review. TON Connect is
  optional late wallet linking, never a Stars dodge.

## LAW-GAME-07 — Referral and quest engine with fraud caps
- Status: approved, jury 21-3, 2026-12-31.
- Rule: deep-link referral pays both sides only after invitee really
  plays (level/days/purchase), capped per level, Premium bonus
  allowed, squad/club pooling allowed. Quests verify server-side
  (channel membership, signed postbacks); client claim alone never
  pays. Sponsored tasks go through platform ads rules.

## LAW-GAME-08 — 3D/VR-like Mini App limits, per-bot decision
- Status: approved with amendment, jury 20-4, 2026-12-31; owner
  correction 2026-12-31: Mini App/web/3D is per-bot, never global
  delete. Werewolf/city/merge-idle first versions: bot only.
  Other bots may use Mini App when court approves per bot.
- Rule: no true headset VR in Telegram; VR-like means fullscreen
  WebGL, gyro where supported, adaptive quality, phone-first.
