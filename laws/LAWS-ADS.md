# Ads laws (قوانین ربات تبلیغات) — draft, court pending 2026-12-30
Source: src/ads (adsd+adsbot, bot no DB, 5 advertiser subjects+balance; approval hub only).
Bot: my campaigns, new campaign, balance, guide (price per 100 example), wallet/my-bots links; campaign detail by state (fund/pause/resume/report/delete), progress, price per 100. Create membership (channel/title/price per 100, submit review, no debit) or banner views (title/banner max 1024, image, max 3 https buttons, price per 100). Money/destructive confirm + one-time token idempotency.
Money: budget cap in wallet system:ads never negative; fund user->system:ads, refund unspent, delete stops spend then refunds, reject refunds; spend only if spent+refunded+amount<=budget active locked. Escrow 24h removed; budget hold in system:ads still conflicts LAW-MONEY-01 wording — owner exception/model decision.
Price per 100 TON only, floor once. Member value price x category rate x retention tier (1min 10%, 1h 25%, 1d 50%, 3d 75%, 7d 100%); free bot owner 50% default, rest rent; fee 15% default floor; daily settle earned-minus-paid crash-safe; recheck 6h. Views unique (campaign,user) platform-wide, cooldown 10min, max 1 per delivery private only. Publishers channel min 1000 manual, group min 200 auto score>=50, daily cap 3, manual/auto approval, post life 1-168h.
Slots platform (free bots) + granted (paid); signed answer 10min; empty slot reserved; trust never closes slots. Anti-forgery: trust score retention/short/mass/farm, hold settlement below 40, view caps 20/user/day 120/min flagged, one shared campaign invite link (named invite link per bot superseded 2026-12-31), coverage gaps, member queue 50000. Real money forbidden until per-instance signing proven live.
Notifications approval/reject/member-bot needed/caps/end.

## LAW-ADS-LINK-01 — One shared campaign link, attribution by signed click intent

- Status: approved conditionally 2026-12-31 by the ads-link court
  (secretaries before court; chief/backend/frontend/bot judges 4-0;
  jury 10-2). Source: owner model 2026-12-31. Real money only after
  the conditions below are proven in real Telegram.
- Scope: backend, frontend/web, bot, panel, NATS — ads backend,
  advertiser panel/console, origin bot, memberbot, Telegram SDK,
  settlement. Customer promo is outside this law except the boundary.
- Rule: one private join-request invite link per campaign/chat for all
  origin bots and all users. No per-bot or per-user link in paid ads;
  no pre-making links, makeRoom or periodic revoke to fit new links.
  The link is auto-created once by memberbot (name ads:<campaign_id>)
  or supplied by the advertiser. Advertiser link is stored before
  activation (never taken in UI and ignored in backend, that is P0),
  kept sealed, shown masked only, and verified before activation:
  same chat, memberbot admin with invite/approve rights, and a real
  test join request from a non-member platform account arriving with
  exactly that link and chat, creates_join_request, not primary, no
  expiry, no member limit. Any link change is a new version and new
  verification; a mismatched or revoked link pauses the campaign.
- Attribution: the link proves campaign/chat only, never origin bot.
  Origin is proven only by a signed short-lived intent (10 minutes)
  created on the user's explicit click in the origin bot, before the
  join request; showing the ad or sponsor slot creates no intent.
  Intent binds campaign, chat, origin instance (from credential, not
  payload), user_id from the Telegram update, nonce and expiry.
  memberbot receives chat_join_request and chat_member and approves
  only matched intent requests. member.check alone proves neither
  origin nor join time and never creates money.
- Uniqueness: attribution is consumed atomically once per
  (campaign, chat, user) platform-wide; one join request takes at
  most 1 paid attribution. Latest valid click before the request
  wins by default (owner may choose first-touch). Intent after the
  request, expired intent, prior member, organic join and leaked
  link without intent earn nothing. No-intent requests stay pending
  for the advertiser by default, earn nothing, and are not auto
  approved or declined.
- Settlement: provisional at join request; payable only after
  approve and chat_member transition proof. Retention steps stay,
  each settled once per (attribution_id, step), signed by ads,
  referencing intent, join request and transition. Shared NATS
  product role and self-declared instance_id are forbidden for paid
  intent/settlement; per-instance credential and ACL are required.
- Boundary: customer promo keeps named invite links in a separate
  namespace and never creates ads charge or settlement. Publisher
  channel/group (pub) has no origin-bot intent and stays shadow
  only, no real money, until a provable intermediary intent exists.
- Related: LAW-MONEY-01, LAW-PAY-01, LAW-ADS-REG-01,
  LAW-BOT-MEMBER-01, LAW-BOT-MEMBER-02, LAW-BOT-MEMBER-06,
  LAW-BOT-PROMO-04, LAW-SIGN-01, LAW-NATS-09, LAW-FRAUD-01,
  LAW-IDEMP-01, LAW-DAFTAR-01, LAW-SYNC-01, LAW-NOSKIP-01.
