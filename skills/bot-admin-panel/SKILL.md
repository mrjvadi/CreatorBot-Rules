---
name: telegram_bot_admin_panel
description: Standard admin panel structure for every Telegram bot on the platform; same shape for all bots with small per-bot differences.
---
# Telegram Bot Admin Panel Standard (owner 2026-12-31)
Every Telegram bot admin panel follows one general structure, same for all bots, with only small per-bot additions/removals. Read central laws/graph first; add changes to laws/graph; English digits; fa/en.

## Dashboard stats (always)
- User count, message count, request count
- Last error (what, when, count)
- Last 7 days: new users, messages received/sent
- Per-bot extra stats only where the bot needs them

## Broadcast tools (always)
- Broadcast message to all users (with amount/count confirmation, progress, cancel)
- Broadcast forward (forward a message to all)
- Broadcast pin / unpin
- Broadcast delete (delete a sent broadcast everywhere it can be deleted)
- Segment/filter recipients where the bot has segments; flood-limit safe sending

## Admin controls (always)
- Block/unblock user, reports view
- Forward anything, edit texts, add/edit buttons
- Mandatory channel join settings
- User list/search, user detail, notes/labels where relevant
- Settings with sensible defaults, preview before save

## Rules
- Money/destructive/broadcast actions need confirmation showing count/amount; stale buttons never act on fresh state.
- Navigation edits same message; durable results new message; beginner never stuck.
- Inspector gate: after applying, inspector with 10-15 programmer/penetration/security specialists checks tests, database, external connections, code quality; repeat until approve.

## Researched patterns (inspiration only, 2026-12-31)
- User tracking: name, username, language, status, last activity; list/search/tags/blocked/active.
- Channel management: mandatory join channels, membership check button, resume pending action after join, bot must be channel admin, sync member counts.
- Admin management: role-based Admin/Super Admin, add/remove admins, scoped permissions.
- Broadcast: rate-limited queued sender, progress, cancel, delivery/failure report, segment by joined/active/tag, scheduled broadcast.
- Statistics: total/active/blocked users, growth chart day/week/month, retention, broadcast delivery, channel membership.
- Text management: welcome/rules/help/support/mandatory-join texts, menus and inline buttons, fa/en.
- Bot controls: enable/disable bot, purchase/payment/support sections.
- Shared files for everything, not only payment: every bot uses the shared platform files (kit, kit/payments, botpay/wallet, webkit, cache gateway, daftar, wiring); if a shared file does not exist, build it once as a shared file for the whole platform and all bots, and only the user/bot-specific part lives inside the bot, so code stays fewer and optimal. Never write own copies or duplicated code for any shared capability (LAW-BOTADMIN-01, LAW-PAY-01).
- Backup/restore of bot data, password-protected, scheduled.
- Direct message to single user, warn system, audit log of admin actions.
- Mini App console inside Telegram for the same panel where useful.

## Shared platform files for everything, no duplicate code (owner 2026-12-31)
Not only payment: for everything, use the shared platform files/modules first. If a shared module does not exist yet, create it once as a shared platform module and have every bot/panel use that one; only the part specific to that user/bot (its data, texts, settings, small differences) lives inside the bot itself. Payment example: kit/payments + botpay/wallet, never a per-bot payment implementation. Goal: less code, more optimal; extend the shared module in one place, never copy/fork it per bot.

## Plan-type check in every bot (owner 2026-12-31)
Every bot checks its plan/panel type through the shared platform file. If the plan is free, the mandatory-join lock setting is used/enforced. If the plan is not free (paid), mandatory join is not used. This check lives in the shared file, not duplicated per bot.

## Panel scope, do not repeat this mistake (owner 2026-12-31)
A bot's own panel stays with that bot (its Mini App / bot admin panel), not moved onto the platform panel. PVME is the example: its panel is the bot's own. Only platform-level management (e.g. NFT edition settings by platform owner) goes in the platform panel. Before placing any panel, decide scope: bot panel with the bot, platform management in platform panel.

## Bot panel lives with the bot, not the platform panel (owner 2026-12-31)
Never repeat this mistake: each bot's panel is with the bot itself (its own Telegram surface / Mini App / bot panel), not on the platform panel. PVME is the example: its owner console is inside PVME. Only platform-level management, such as NFT editions/commission, lives in the platform panel.

## Dynamic entitlement (owner law 2026-12-31)
Plan type is never static Docker env. Env = bootstrap identity only (instance_id + issuer pubkey). Live plan = signed entitlement claim with expires_at over NATS (query + change event), applied immediately; expiry flips to free even if event missed; renewal without restart; no fresh proof fails closed to free. Shared kit/plantype Resolver only.
