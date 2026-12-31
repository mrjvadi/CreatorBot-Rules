# Web project laws (قوانین وب پروژه) — approved by court 2026-12-31

The web project is the panel hub itself: `panel/` Go backend (paneld,
console, hub proxy, auth, session, directory, baseprog) + `panel/web`
React/TypeScript app. Source read: `platform-local-stack/src/panel`
(README, SPEC-OPERATOR, SPEC-PLATFORM-BOTS, internal/console, hub, auth,
session; web/src 323 files, 153 pages), `panel-integration-src/panel`,
`bot-panels-frontend/panel-web` (412 files, 166 pages). Page-level web
capabilities live in LAWS-WEB.md; this file binds the project as a whole.
Scope rule (LAW-NOSKIP-01): a platform capability exists in web + bots
together; a part inside one bot's own panel is checked against that same
bot only; operator infrastructure (servers/edges/monitor) is management
web + backend, stated not-bound for customer bots.

## LAW-WEBPROJ-01 — One reference tree; the other trees are copies, never edited apart
- Status: approved 2026-12-31. Scope: panel backend, panel web, every
  frontend specialist.
- Rule: there is exactly one reference web tree. Evidence: 
  `bot-panels-frontend/panel-web` and `panel-integration-src/panel/web`
  are the newer, larger tree (412 files; Servers.tsx identical in both,
  30330 bytes, 2026-12-30 11:47), while `platform-local-stack/src/panel/
  web` is the older snapshot (323 files; Servers.tsx 15441 bytes,
  10:43) and the trees differ in 184 entries. Court decision: the
  reference is `panel-integration-src` (backend + web together), with
  `bot-panels-frontend/panel-web` as its identical web copy;
  `platform-local-stack/src/panel` is a stale snapshot. Editing a stale
  tree as if it were the product, or fixing one tree and not the
  reference, is the mistake LAW-NOSKIP-01 forbids. Correction owed:
  sync or archive the stale snapshot and say so in its README; until
  then every web fix lands in the reference first and is mirrored, never
  the reverse. Dissent recorded in the court section of LAWS.md.
- Source: tree comparison 2026-12-31 (file counts, sizes, diff).

## LAW-WEBPROJ-02 — Hub proxy: identity is signed per instance, internal address never leaks
- Status: approved 2026-12-31. Scope: panel hub, every product panel.
- Rule: one public door for all rented products' settings. `/bots/
  <instance>/...` proxies only for a logged-in user the directory lists
  for that instance, to its internal `admin_url` (`:8081`), with a
  `panel/v1` token signed that moment with the platform private key
  (60 s life, bound to the instance, ed25519 `X-Panel-Identity` +
  `X-Panel-Prefix`). The session cookie is stripped before proxying and
  any browser-sent `X-Panel-*` header is discarded. The internal address
  never reaches the browser. The product verifies with
  `PRODUCT_PLATFORM_KEY` and itself decides whether the user is its
  admin. A bot's panel pages are that bot's own panel: checked against
  that same bot only, never against other bots (LAW-NOSKIP-01 scope),
  and the panel is never served through the edge (LAW-EDGE-02).
- Source: panel/README.md, panel/internal/hub, platform-contracts/panel/v1.

## LAW-WEBPROJ-03 — Login: Telegram widget or one-time link; console and management separate
- Status: approved 2026-12-31. Scope: panel auth, session, Creator bot.
- Rule: login is the Telegram Login Widget bound to the hub bot
  (signature + auth_date freshness verified) or the one-time link
  fallback (`t.me/<hub>?start=login`, token `base64url(uid|exp|nonce).
  base64url(HMAC)` with an HKDF-separated key, never the cookie key;
  TTL default 5 min, 30 s-1 h; max 5 links/min/user; private chat only,
  groups ignored; token/link never logged; `Referrer-Policy: no-referrer`
  + `no-store`; one-time kept in process memory, so with several
  replicas a link works at most once per replica in its TTL — stated,
  accepted). Session is a signed 12 h cookie, HttpOnly, Secure, Lax, no
  server state, no Domain attribute (host-only, so it cannot leak to a
  customer domain). Customer console and platform management are
  separate domains with the same visual language (LAW-PANEL-01); the
  Creator bot's one-time panel login/password (5 min, rate 5/min,
  private chat) lands in the same console truth.
- Source: panel/README.md, panel/internal/auth, session, loginlink.

## LAW-WEBPROJ-04 — Normal mode is real API; demo is labelled and never mixed
- Status: approved 2026-12-31. Scope: panel web, console backend, store.
- Rule: normal mode talks to the real API only; `?demo=1` fake data is
  visibly demo and never mixed into a real screen. The store must not
  merge local preview/mock plans for products the server lacks, and no
  price is shown that the backend catalog does not hold (sample-price
  disagreement web 6/4/6/5 vs backend 2/1/2/1 TON vs bots Sellable=false
  is a mistake to correct to one truth, LAW-SYNC-01, not a gap).
  Support/tickets/Nil screens that are still local demo are mistakes to
  correct to the real API, labelled demo until they are real.
- Source: LAWS-WEB.md audit, panel/web/src data/api, LAW-SYNC-01 item 3.

## LAW-WEBPROJ-05 — English digits, fa/en RTL, no refresh, full pages, phone first
- Status: approved 2026-12-31. Scope: panel web, every bot panel.
- Rule: LAW-DIGITS-01 + LAW-PANEL-01 applied to the project: locale is
  `fa-IR-u-nu-latn` so every number renders in English digits (123) in
  both languages; input parsers accept Persian/Arabic digits and convert.
  fa/en with RTL logical layout, real shadcn/ui components, full pages
  not popups (named Confirm/sheet exceptions only), no refresh or scroll
  jump on navigation or live updates, single-line complete labels with
  no truncation, spacious phone layout judged against the owner's
  reference screenshots. A page is not done until it is checked at phone
  size with its controls exercised. Stale comments claiming Persian
  digits were corrected in all 3 trees 2026-12-31.
- Source: panel/web/src/i18n.tsx, lib.tsx, LAW-PANEL-01, LAW-DIGITS-01.

## LAW-WEBPROJ-06 — Operator pages and customer pages obey the same one-truth rule
- Status: approved 2026-12-31. Scope: panel web, creator, Creator bot.
- Rule: operator pages (servers, edges, edge inbox, monitor, instances,
  versions, withdrawals, deposits, catalog, access/audit, ads admin,
  agent, baseprog) are management-only stated decisions (LAW-SERVER-07,
  LAW-EDGE-06, LAW-SERVER-08) and hold operator subjects only through the
  panel NATS role (LAW-NATS-03). Every customer capability on a web page
  (store, plan, package, my bots, purchases, balance, renew, domain,
  token change, move single bot to package, wallet topup/history,
  campaigns/publisher) exists in the matching bot too with the same
  names, prices, caps, and states, or the law owning it states why not
  (e.g. withdraw is wallet-bot only, topup/history web + wallet bot).
  Finding one side missing = correct it in the same work (LAW-NOSKIP-01).
- Source: panel/web/src/pages (153 pages), LAWS-WEB.md, LAWS-CREATOR.md.

## LAW-WEBPROJ-07 — Support and Nil in the panel are scoped, never an extraction path
- Status: approved 2026-12-31. Scope: panel support, Nil, tickets.
- Rule: the in-panel support/ticket system and Nil side layer are
  context-aware (current page/ticket/bot, scoped logs, summaries and
  suggestions) and movable; Nil in the panel can never be used to extract
  data beyond that scope, and its bus rights stay LAW-NATS-08. Customer
  console/support is visibly different from platform management. Until
  the real support API lands, the demo state is labelled (LAW-WEBPROJ-04)
  and recorded as a mistake to correct, not a gap.
- Source: owner panel direction 2026-12-30, panel NIL-DESIGN.md,
  platform-nats/roles_nilops.go.

## LAW-WEBPROJ-08 — Build is embedded, guarded, and verified before it is called done
- Status: approved 2026-12-31. Scope: panel build, frontend specialists.
- Rule: the built web app (`dist/`) is embedded in paneld; one binary
  serves API + proxy + app. The digit guard runs in prebuild (negative
  test proven 2026-12-30) so Persian digits cannot ship. Contrast and
  phone checks are part of done: a passing build alone is not done, the
  actual interactions at phone size are exercised first (owner quality
  bar). Bot panel registry entries are labelled real/mock/contract/
  drawer honestly; a mock panel is never presented as a real one, and
  the news bot stays in the drawer (LAW-DRAWER-01).
- Source: panel/README.md, panel/web scripts, LAWS-WEB.md audit.
