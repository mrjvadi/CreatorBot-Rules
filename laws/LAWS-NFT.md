# NFT limited-edition bots laws (LAW-NFT-01..07)

Court verdict 2026-12-31, jury 12, dissent recorded in
`~/workspace/goals/goal/hidden_files/nft-bots-court-fa.md`.
NFT here is not an on-chain token: ownership is the platform
registry record; customer text says «نسخه محدود با مالکیت
ثبت‌شده در پلتفرم». Local first version, fake data, PriceSet=false
until the owner sets panel values; no real sale/trade/transfer
until owner questions in the court file are answered.
Governing: LAW-GRAPH-01, LAW-NOSKIP-01, LAW-MONEY-01 (second
explicit owner exception for NFT commission), LAW-PAY-01,
LAW-BOTADMIN-01, LAW-DIGITS-01, LAW-TENANT-01, LAW-PANEL-01,
LAW-BOTUI-01, LAW-DAFTAR-01, LAW-SOURCE-01.
Keywords: NFT, نسخه محدود, limited edition, کمیسیون, commission,
نگهداری ماهانه, monthly maintenance, انتقال مالکیت, ownership
transfer, لایسنس, license, آپدیت دارندگان, holder update.

## LAW-NFT-01 — Edition cap and permanent serials
- Status: approved with amendment, jury 12-0, 2026-12-31.
- Scope: backend, panel, bot, web.
- Rule: each exclusive bot has a panel-set limited copy count
  (owner example 10 to 20); every edition gets a permanent serial;
  cap is hard, locks after first sale, serials are never reused.
- Where: nft-bots-build/nftbots Mint, ErrCapReached. Test: cap test green.

## LAW-NFT-02 — Trade and commission through shared payments only
- Status: approved conditional, jury 10-2, 2026-12-31.
- Scope: backend, panel, bot, web.
- Rule: owners list, offer with expiry, and buy editions; the
  panel-set commission goes to the platform owner as the second
  explicit LAW-MONEY-01 exception. Settlement is atomic through
  the shared platform payment files only — kit/payments and
  botpay/wallet on TON (LAW-PAY-01, LAW-BOTADMIN-01); a bot never
  writes its own payment code and never duplicates it. No long
  escrow, no gift transfer and no zero-price trade until owner
  decides. Debit message shows amount, reason, balance after.
- Where: nftbots PaymentGateway interface (shared-path contract),
  split recorded in ledger. Test: 5% split test green.

## LAW-NFT-03 — Monthly maintenance fee, separate
- Status: approved, jury 11-1, 2026-12-31.
- Rule: monthly running/maintenance fee (owner example 1 TON) is
  separate from trade commission and charged through the same
  shared kit/payments and botpay path, never per-bot payment code.
  Non-payment suspends the instance, never deletes ownership/data.
- Test: monthly fee test green.

## LAW-NFT-04 — Transfer stops old instance, starts new owner
- Status: approved with amendment, jury 9-3, 2026-12-31.
- Rule: on transfer the old instance fully stops and leaves, then
  the new owner's instance starts; start failure rolls back and
  restarts the old instance with no ledger written. Bot token stays
  with the platform and rotates on transfer. Real execution waits
  for owner answers on bot identity, users and data on transfer.
- Test: stop/start order and rollback tests green.

## LAW-NFT-05 — License documented, not enforced yet
- Status: approved, jury 10-2, 2026-12-31.
- Rule: license terms are written in descriptions/docs; enforcement
  is ignored for now so the bot comes up inside the owner's own
  system, honestly labelled not-enforced. No customer claim of
  un-bypassable, no source or instance delivered outside the
  platform before enforcement. Design binds each edition to a
  platform-signed license record (serial+owner+slug) so enforcement
  can switch on without migration and local edits do not verify.
- Test: license verify test green.

## LAW-NFT-06 — Panel owner controls, PriceSet=false until set
- Status: approved, jury 12-0, 2026-12-31.
- Rule: when the owner adds an NFT bot in the panel he sets copy
  count, commission percent, monthly maintenance, first-sale price
  and other settings there; same truth in panel, bot and backend
  (LAW-SYNC-01, LAW-PANEL-01). Until fully set, PriceSet=false and
  sale is closed on every surface.
- Test: config validation and PriceSet=false tests green.

## LAW-NFT-07 — Update broadcast and per-edition admin notice
- Status: approved, jury 11-1, 2026-12-31.
- Rule: owner pushes an update; message goes to all holders of that
  bot, and the source finds each edition's admin from the registry
  and messages them directly that an update has arrived and they
  must update, with full changelog of what was added. Recipients
  come from the registry per serial, delivery is reported,
  optional and mandatory updates are separate.
- Test: holders+admins broadcast test green.
