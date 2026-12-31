# Web/API security law (LAW-WEBSEC-01) — approved by court 2026-12-31

Court verdict 2026-12-31, jury 24, judges 3, dissent recorded in
`~/workspace/goals/goal/hidden_files/web-api-pentest-court-fa.md`
(findings A-01..A-11 of `web-api-pentest-A-auth-fa.md`).
Governing: LAW-TENANT-01, LAW-PANEL-01, LAW-MONEY-01, LAW-PAY-01,
LAW-IDEMP-01, LAW-PRIVACY-01, LAW-FE-CACHE-01, LAW-FE-CONFIRM-01,
LAW-NFT-06, LAW-SYNC-01, LAW-NOSKIP-01, LAW-API-01, LAW-DAFTAR-01,
LAW-DIGITS-01, LAW-WEBPROJ-03.
Keywords: امنیت وب, web security, نشست, session revocation, ابطال نشست,
fresh-auth, ورود دوباره, login CSRF, توکن API, api token expiry,
دروازه فروش, sale gate, audit before money, ممیزی قبل از پول,
کوکی, __Host- cookie, زیرمجموعه مجوز, permission subset.

## LAW-WEBSEC-01 — Panel web/API security contract
- Status: approved, jury 24 (per-finding votes in the court file), 2026-12-31.
- Scope: backend (hub/paneld), frontend/web, panel. Customer bots are
  bound through the product proxy rules only; a bot's own panel is
  checked against that same bot (LAW-NOSKIP-01 scope correction).
- Rule, all of it, one shared implementation (`internal/hub/security.go`,
  `internal/session`, `internal/court8` SaleRoute — extend there, never
  copy per route):
  1. Nobody grants a permission they do not hold (subset check in hub
     and creator; owner excepted). finance_decide/refund/owner are
     never grantable.
  2. Sessions are revocable: the cookie carries auth_time and a session
     version checked against the shared panel-auth store; logout,
     password change and access removal bump the version and kill every
     copied cookie, login and bot-entry alike. TTL 2 hours is the floor
     without the store. Logout clears both cookies in the browser too.
  3. Customer API tokens expire (90 days default/maximum, lookup key
     TTL in the store), may be scoped per service, need fresh-auth to
     create, and are revoked on password change / access removal.
     Legacy records expire 90 days after creation, never permanent.
  4. PriceSet=false closes every sale route in the explicit SaleRoute
     table (instance/package purchase and renew, package bots, ads
     campaign create/fund, wallet topup) and never blocks the owner's
     own money decisions on existing records.
  5. Login is bound to the browser that started it: one-time state
     cookie for the Telegram widget callback; the login link needs an
     explicit confirmation POST, never a bare GET session.
  6. Money/access/token actions need fresh-auth (10 minutes from
     authentication, `fresh_auth_required` otherwise) and, where the
     contract carries one, an idempotency key of 8..200 characters
     validated in the hub. Topup carries its key until the creator
     contract gains a Key field (mistake to correct there, not a gap).
  7. A route the web calls exists in the backend with its permission
     declared; not-yet-wired means honest 501 after auth (NFT admin),
     never an undifferentiated 404.
  8. Operator money decisions write audit before the action; audit
     failure refuses the action. Sensitive financial reads
     (ledger.csv, user statement) are audited.
  9. Session cookie is `__Host-panel_session`, Secure, Path=/,
     HttpOnly, SameSite=Lax; PUBLIC_URL must be https outside explicit
     local dev (PANEL_DEV_HTTP=1). Non-positive ids are refused
     everywhere, valid MAC or not. Old cookie formats are refused.
  10. The product proxy refuses WebSocket upgrades without our Origin
      and cross-site API reads; a product GET never mutates.
- Queued by the court, not silently dropped: A-09 failure-only global
  auth cap + proxy XFF deployment test (owner threshold), CSP enforce
  after the report period (owner/deployment decision), creator-side
  subset + TopupRequest.Key contract, login-link consumed-nonce in the
  shared store for multi-replica.
- Where: panel-integration-src/panel `internal/hub/security.go`,
  `internal/hub/nft.go`, `internal/session/session.go`,
  `internal/court8/court8.go` SaleRoute, `cmd/paneld/main.go`,
  web Login/Wallet/api. Sync note: creatorbot-audit-src/panel is the
  older snapshot without court7/court8; session+auth synced there,
  hub security waits for that tree to take the court7/8 delta whole —
  never half-copied.
- Test/evidence: hub security_test.go (A-01, A-02, A-03, A-06, A-07,
  A-08, A-11), court8 TestSaleRouteTableA04, session
  TestNegativeIDAndOldFormatsRefused, loginlink confirm tests; full
  panel Go suite green 2026-12-31 (local, fake data).
