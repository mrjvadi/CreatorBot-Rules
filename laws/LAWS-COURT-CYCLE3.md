# Court cycle 3 laws — approved by court 2026-12-31 (48 specialists, 24 jury, 3 judges)

Source: project-court-24h cycle-3 reviews 1 to 4 (50 proposals), jury vote and
judges' decision in cycle-3-court-fa.md. Local only, fake/test data, no push,
no production, no real money or customer data. Cycle 3 centred on baseprog,
the agent/edge services, panel acceptance specs and quality/delivery. Most
proposals are execution specs under laws approved in cycles 1 and 2; this
file adds only what is genuinely new: one new law, ten amendments, and the
registry entries the court approved. Owner decisions (real prices, grace and
proration, legal choice on Stars vs TON vs off-Telegram sale, Dragonfly
licence, reference panel tree, Radix vs Base UI, suppliers and signing
provider, market, retention and privacy jurisdiction, SLA numbers, load
targets, anti-fraud and quota caps, referral amount, recovery targets,
observability provider and budget, whether baseprog is an internal platform
service or a separately sold product, card-to-card scope) are recorded as
owner questions in the court report and are never invented here. Standing
rules bind every entry: subscription only, owner never a money intermediary
except the platform's own advertising, one shared payment path kit/payments
and botpay on TON with card-to-card only inside botpay until the owner rules
on the wording conflict, English digits always, inspiration-only sources,
news bot in drawer (its baseprog service is inventoried only, no news-bot
proposal was made).

## LAW-BASEPROG-01 — baseprog is shared by all the owner's projects, under the same contract

- Status: approved 2026-12-31, court cycle 3 (C3-01, jury 23-1).
  Owner clarification 2026-12-31: baseprog belongs to all of the
  owner's projects, not only to CreatorBot / this platform. A shared
  need (for example prices and the TON rate) is added once in
  baseprog, and every project that needs it consumes that one
  contract; per-project duplicate wiring, a per-project fetcher or a
  copied rate/price path is forbidden. Only the consuming project's
  own business rule (for example its prices and its conversion) stays
  in that project. Whether baseprog is also sold to outsiders stays
  an owner decision; sharing across the owner's own projects is
  settled and is not that decision.
  Owner rule 2026-12-31 (propagation): every law approved in
  baseprog must be given to every consuming project and applied
  there; approval inside baseprog alone is never the end of the
  work. Each consuming project registers the approved baseprog law
  in its own laws and graph, applies it in its code, and reports
  the application status per law (applied, partly applied with the
  exact remainder, or blocked with the exact blocker). A baseprog
  law that a consuming project has not registered is a defect in
  that project, never a gap (LAW-NOSKIP-01). CreatorBot is a
  consuming project: approved baseprog laws apply here and their
  status is reported in the registry below.
- Scope: backend, nats, edge, agent, panel (baseprog-admin). The 12 baseprog
  services (currency, news, movies, music, jokes, fortune, weather,
  dictionary, translation, telegram, cdn, chart) plus baseprog-admin. The
  news service is inventory only under LAW-DRAWER-01.
- Rule: baseprog is not outside the platform contract. Subjects come only
  from versioned contract constants, never raw strings in service code; the
  contract package is light and versioned so baseprog keeps its module
  boundary. Every binary connects with natsx and its own role identity
  (baseprog, baseprog-admin) and TLS, with an exact allow-list: admin
  subjects (admin.keys.*, admin.config.get, admin.trigger, admin.pause,
  admin.resume) are publishable only by the operator role, service subjects
  only by their owning service, private inboxes per role, queue groups for
  responders, and no unauthenticated bridge migration (LAW-NATS-01).
  admin.config.get is removed or returns an explicit allow-list of safe
  fields with every Key/Token/Secret/Password field stripped in the function
  itself and a negative test. Logging is structured slog with trace id, no
  raw secret or full API key in any log, config response, list response or
  error. HTTP and NATS boundaries follow LAW-API-01: server timeouts on all
  three listeners, /readyz separate from /healthz with dependency checks,
  uniform machine-code errors without internal text, unknown-field rejection,
  payload caps before decode, and a deadline on every handler. Data classes
  follow LAW-CACHE-01 and LAW-TENANT-01 (amendments below): keys and quota
  are never silently evictable or fail-open. One live Go version for the
  whole section under LAW-RUN-01 (target in the cycle-3 amendment), exact
  patch pin, module by module with tests. Every baseprog service is named
  here and findable in the central graph under this law; a service missing
  from this list is a mistake to correct, never a gap (LAW-NOSKIP-01).
- Evidence: both baseprog binaries used raw nats.Connect with no identity
  while admin subjects were subscribed with no sender check; the config
  response could return a real provider secret field; raw subject strings,
  149 log.Printf and 0 slog, three Go versions in one section, and the graph
  query for baseprog reached no governing law.
- Test: unauthenticated connection rejected; baseprog role cannot publish
  admin subjects and admin role cannot call money or other bots' subjects;
  config response with a fake secret contains no sensitive field; code scan
  shows no raw subject string and no raw nats.Connect; graph queries in
  Persian and English reach this law; build, vet and tests green per module
  on the one version.
- Rollback: contract constants first carry the current names, renames follow
  with a transition period; rollback is per module and never returns to an
  unauthenticated bus or to raw-secret responses.
- Related: LAW-NATS-01, LAW-NATS-03, LAW-NATS-08, LAW-API-01, LAW-TOKEN-01,
  LAW-TENANT-01, LAW-CACHE-01, LAW-EDGE-09, LAW-OBS-01, LAW-RUN-01,
  LAW-GRAPH-01, LAW-NOSKIP-01, LAW-SYNC-01, LAW-DRAWER-01.
- Application status in CreatorBot (propagation registry, checked
  2026-12-31 against botCreator-baseprog main `76653b7` and
  CreatorBot main `04b7fef`):
  - The baseprog repository itself carries no approved laws registry
    yet: no `laws/` or usage-law document is on its main branch; the
    shared-use contract is documented in `baseProg/API.md`
    (commit `76653b7`). Its own RulesSkill laws are being written
    from its code in the baseprog chat; when they are approved and
    pushed there, each one enters this registry and is applied here
    under the propagation rule above. Until then there is no
    approved baseprog law missing from this registry.
  - LAW-BASEPROG-01 shared contract: applied for the TON rate.
    walletd reads `svc.v1.currency.symbol` (symbol `gram`, IRT)
    from baseprog and answers `svc.v1.wallet.ton.quote`;
    kit/payments takes the rate only through that quote; stale
    (older than 5 minutes) or missing rate fails closed
    (LAW-CATALOG-01, CreatorBot `641de24` and `04b7fef`).
  - Partly applied, exact remainder: creator and panel do not call
    the quote yet, the Products copy of kit/payments does not carry
    the TONRate hook yet, and baseprog answering on the production
    bus is unproven, so the quote stays fail-closed in production
    until that proof exists.
  - Telegram accounts: owner decision and court 2026-12-31 approved
    LAW-TGACC-10 — the accounts part belongs to baseprog, CreatorBot
    only leases (exclusive or timed). Status: blocked, exact blocker:
    baseprog main 76653b7 still has no approved account law, no
    versioned usage document, no account service or lease contract,
    and no mandatory per-consumer identity, ACL, TLS or
    anti-replay (server credential optional, admin connects without
    one), so real-session migration is forbidden
    by the LAW-TGACC-10 interim gate. CreatorBot tgagent stays frozen
    (security fixes only) until the baseprog side is approved, built
    and on main; then CreatorBot migrates and deletes the parallel
    copy under this propagation rule.

## LAW-TOKEN-01 — Customer API keys are hashed, shown once, fail-closed (amendment)

- Status: amendment approved 2026-12-31, court cycle 3 (C3-04 and C3-16,
  jury 24-0 and 24-0).
- Rule added: a customer API key is stored only as a fast hash (SHA-256 or
  HMAC) with a public id and last 4 characters for display; the full key is
  shown once at creation and never returned by list, config, log or error.
  The raw key never appears in a storage key name, rate-limit or usage key
  name, URL query string, or browser localStorage; the admin panel uses a
  short-lived one-time ticket for EventSource instead of a key in the query.
  Lookup is fail-closed: on store error a revoked key stays revoked and a
  valid key gets a clear temporary error; a static fallback may run only
  when the record is absent and the store is healthy, never on store error.
  Provider secrets live only as env references, and connection-error logs
  name the service and error type, never the URL. Existing keys migrate with
  a dual-read transition, then raw storage is deleted.
- Evidence: the raw key was the Redis record name and appeared in rate-limit
  and usage key names and in the list response; lookup fell back to a static
  list on Redis error, reviving a revoked key during an outage.
- Test: store scan shows no raw key; old key works in transition and is
  rejected after; with the store down a revoked key is rejected and a valid
  key gets a temporary error, not silent entry; list and config responses
  and connection logs contain no raw key, secret field or URL.
- Related: LAW-BASEPROG-01, LAW-NATS-07, LAW-PRIVACY-01, LAW-SIGN-01.

## LAW-EDGE-09 — Safe file ids, owner-checked files, safe public serving (amendment)

- Status: amendment approved 2026-12-31, court cycle 3 (C3-04 and C3-15,
  jury 24-0 and 24-0).
- Rule added: a stored-file id accepts only its fixed 32-character hex form
  and the resolved final path must stay inside the store directory; get,
  delete and download reject traversal, absolute paths and outward symlinks.
  Every file has an owner instance and list, get, delete and upload act only
  on that instance's files (LAW-TENANT-01 amendment). External fetch uses the
  one shared safe-fetcher only: scheme, host and port allow-list, resolved-IP
  check at dial time, private, loopback, link-local and metadata rejection,
  redirect re-validation, size and time caps; the existing complete
  safe-fetcher implementation becomes the shared package for every consumer
  instead of a second copy. Public file serving carries nosniff, a sandbox
  content-security policy, and content-disposition for executable types; the
  public URL is built only from the configured public base URL, never from
  the request Host.
- Evidence: paths checked only id length before joining, so an id with ../
  escaped the store and delete could remove an outside file; external fetch
  used a plain client with automatic redirects while a complete safe-fetcher
  already existed in another service; file metadata had no owner.
- Test: traversal, absolute and symlink ids rejected with the outside file
  untouched; fetch to loopback, private address, redirect to metadata and
  DNS rebinding rejected with a fake resolver; uploaded HTML served with the
  safe headers; second tenant cannot list, get or delete the first tenant's
  file.
- Related: LAW-TENANT-01, LAW-SERVER-04, LAW-BASEPROG-01, LAW-NOSKIP-01.

## LAW-TENANT-01 — API key, owner, quota and entitlement are one model (amendment)

- Status: amendment approved 2026-12-31, court cycle 3 (C3-07, C3-14 and
  C3-22, jury 23-1, 24-0 and 23-1).
- Rule added: every API key is bound to one instance; every stored object
  (CDN file first) carries its owner instance; quota comes from the computed
  subscription entitlement (services, quota, end, grace as the owner sets),
  read identically by web, Creator bot and baseprog, and metering enforces
  that quota instead of only counting for future billing. A plan with no cap
  is allowed only where the owner wrote that explicitly for that plan; plan
  caps are never hardcoded in service code. On cache or store outage, paid
  quota paths fail closed with a clear message and free paths degrade to a
  bounded local limit, never to silent unlimited use. Cache data is
  classified: keys and quota are not evictable cache, content data is cache
  with TTL and service-plus-instance key prefix, behind the cache gateway or
  an identity-bearing quota contract, never a direct unscoped connection.
  A service without a relational database (baseprog) is recorded in the RLS
  matrix with that reason and owner-plus-quota isolation, never by silence.
  Table classification from cycle 2 extends to nilagent, monitor and aigate:
  tenant tables get full RLS, platform-owned tables get the written reason
  and compensating checks.
- Evidence: instance_id and quota counts in baseprog were 0; rate limit and
  metering failed open on Redis outage and plan caps were hardcoded; file
  metadata had no owner; 16 migration files of nilagent, monitor and aigate
  had no row-level security and no classification.
- Test: two-tenant test on CDN and gateway; quota exhaustion gives a clear
  cap response; store outage does not make paid use unlimited; another
  instance's key is unreadable; cache pressure never evicts key or quota
  data; RLS matrix covers every table of the three services with class and
  reason, and a bypass role is rejected at startup.
- Related: LAW-CACHE-01, LAW-MONEY-01, LAW-PAY-01, LAW-SYNC-01,
  LAW-PRIVACY-01, LAW-TEST-01, LAW-BASEPROG-01.

## LAW-SUBSCRIPTION-01 — Telegram Stars technical limits inside the one payment path (amendment)

- Status: amendment approved 2026-12-31, court cycle 3 (C3-21, C3-22 and
  C3-28, jury 23-1, 23-1 and 23-1). This records technical limits only; the
  legal and money choice stays the owner's with legal advice.
- Rule added: there is one price truth: the versioned PriceSet catalog.
  baseprog publishes market rates only and never derives a selling price
  with float arithmetic; any TON conversion is integer smallest-unit with a
  written rounding rule, and every subscription purchase passes the same
  kit/payments and botpay path into the same double-entry ledger with an
  idempotency key and a pending state for unknown outcomes. If the owner
  chooses Telegram Stars, it is added inside that same shared path, never
  per bot: a native Stars subscription is only a 30-day period
  (2592000 seconds) and at most 10000 Stars, so a multi-month plan or web
  discount is a one-time duration purchase or a monthly subscription, never
  another subscription_period; refundStarPayment, the telegram payment
  charge id and Fragment settlement state are recorded in the ledger.
  Until the owner sets real prices, PriceSet=false and real sale stays
  closed; until the owner and legal adviser decide, no live Stars code runs.
- Evidence: a second floating price source published platform service prices
  beside the shared path, with no PriceSet, ledger or entitlement in
  baseprog; the native Stars limits were found only in cycle-3 research and
  would have broken multi-month plans if discovered after the owner decision.
- Test: fake subscription purchase creates one balanced ledger record, a
  repeat with the same idempotency key creates no second record, a cut
  gateway response leaves pending and reconciliation closes it, no float
  remains in any amount path, and the silent Stars design sends no payment
  and never sends a multi-month plan as a native Stars subscription.
- Related: LAW-PAY-01, LAW-LEDGER-01, LAW-IDEMP-01, LAW-MONEY-01,
  LAW-PRIVACY-01, LAW-SYNC-01.

## LAW-BOTUI-01 — Bot settings sheet from the bot law, callback mode locked (amendment)

- Status: amendment approved 2026-12-31, court cycle 3 (C3-37-1, jury 23-1).
- Rule added: every bot has a desired-settings sheet derived from its own
  law (privacy, inline, can_join_groups, topics, callback_query_mode
  explicitly default). On startup the bot reads getMe as BotFullInfo through
  the shared telegramapi package, diffs it against the sheet, fixes only the
  difference with setMySettings, and records the fix in the registry;
  running it twice changes nothing the second time. First rollout is
  report-only per bot, then automatic fix bot by bot on fake data with the
  confirmed sheet. callback_query_mode inline stays forbidden until the kit
  contract covers both callback shapes (full message and inline_message_id)
  with contract tests, because inline mode changes the callback shape and
  breaks message-assuming handlers. The HTML widget and Stars stay on hold
  as owner and legal decisions.
- Evidence: setMySettings, BotFullInfo and getManagedBotToken counts were 0
  in all 7 scanned trees; privacy, inline and group settings of all 17 bots
  were manual BotFather state checked against no law.
- Test: contract test with fake getMe BotFullInfo and setMySettings server,
  diff-and-fix and idempotent second run, callback in both shapes, and a
  difference report for all 17 bots before any automatic fix.
- Related: LAW-CREATE-01, LAW-TOKEN-01, LAW-SYNC-01, LAW-WEBHOOK-01,
  LAW-NOSKIP-01.

## LAW-FE-A11Y-01 — Motion contract covers CSS, loops and an on-page pause (amendment)

- Status: amendment approved 2026-12-31, court cycle 3 (C3-39-1, jury 22-2).
- Rule added: reducedMotion=user at the panel root is necessary and not
  sufficient. Every CSS animation and Tailwind animate/transition class
  reaches fade or stillness under motion-reduce or the reduced-motion media
  query; automatic motion longer than 5 seconds carries a pause control on
  the page itself (WCAG 2.2.2), not only the operating-system setting; the
  page motion budget stays at most 250 milliseconds with no layout animation
  on long lists; and the count of uncovered motion is scanned and reported
  each cycle. Until the owner confirms the reference panel tree and the
  parallel program frees the panel, this is scan and list only, no panel
  edit.
- Evidence: both panel roots already had reducedMotion=user, but panel-web
  had 105 CSS animation/transition places and 40 animate/transition classes
  with only 22 reduced-motion places and 0 useReducedMotion in the reference
  tree; MotionConfig closes only transform and layout of motion components.
- Test: Playwright with reduced motion on and off on the main journeys at
  390, uncovered-CSS-motion scan before and after, keyboard test of the
  automatic-motion pause control.
- Related: LAW-PANEL-01, LAW-FE-ROUTE-01, LAW-DIGITS-01.

## LAW-TEST-01 — Proving tests cite their law, matrix is generated (amendment)

- Status: amendment approved 2026-12-31, court cycle 3 (C3-41-1 and
  C3-42-1, jury 22-2 and 23-1).
- Rule added: a proving test cites its law id in its name or comment, and
  the law-to-test matrix is generated from source, with every law either
  carrying a proving-test id or an explicit no-test entry; the matrix count
  of untested laws must fall cycle by cycle. Two report-first, diff-scoped
  layers join fuzz: mutation testing only on changed lines of money, tenant
  and callback packages with a living-mutant report, and property testing on
  integer-money, idempotency, callback and parser invariants. Line coverage
  stays a report, never a gate. The shared integration template runs under a
  separate build tag on a separate local stack with fixed fake data:
  two-instance cross read/write rejected, a bypass or superuser DSN role
  rejected at startup, forged signed event rejected, duplicate payment with
  one idempotency key has one effect; time behaviour (retry, subscription
  expiry, grace, retry_after) is tested with a fake clock, with real sockets
  and mutexes consciously outside the bubble.
- Evidence: the cycle-2 matrix had 28 of 201 laws with a proving report and
  173 explicitly untested; law references appeared in only 3 test files;
  benchmark, fake-clock, property and mutation counts were 0 in every tree
  while real-sleep counts were high.
- Test: mutation run on a real money-package diff records a living mutant
  and the new test that kills it; property test on integer money splitting
  loses no sum; integration template on one group-B bot shows cross-tenant
  rejection, dangerous-role rejection and one duplicate-payment effect;
  regenerated matrix shows fewer than 173 untested laws.
- Related: LAW-NOSKIP-01, LAW-GRAPH-01, LAW-CI-01, LAW-PAY-01,
  LAW-TENANT-01, LAW-SIGN-01, LAW-CACHE-01, LAW-IDEMP-01.

## LAW-RUN-01 — Go target is the live 1.27 line, reference tree per section (amendment)

- Status: amendment approved 2026-12-31, court cycle 3 (C3-45-1, C3-47-1
  and C3-48-1, jury 23-1, 22-2 and 22-2).
- Rule added: the upgrade target is one live version, Go 1.27 with an exact
  patch and toolchain pin, reached module by module with build, vet, test,
  race and hot-path benchmark before and after; stopping on 1.26 is not the
  target because that line leaves support when 1.28 arrives. New standard
  library pieces (fake-clock testing, in-memory test server, json/v2) and a
  new GC default enter only with our own test and benchmark, never by
  assumption. On the reference panel tree React moves to an exact 19.3
  security patch pin with no floating range left; React Compiler stays a
  profile-gated trial. Every section has one named reference tree proven by
  the running binary built from it; other trees are auto-synced or archived
  with a dated README, never deleted without a separate court order, and the
  duplicate-module and direct-Telegram-call counts are reported each cycle
  so progress has a number. The shared kit is the one source for
  telegramapi, daftar, payments and the cache gateway; other trees import,
  never copy.
- Evidence: all 43 go.mod files sat on the 1.24 or 1.25 end-of-support lines
  and CI pinned the dead line; React, vite, typescript and motion floated on
  caret ranges; 21 module names existed in more than one tree and direct
  api.telegram.org calls outside the kit totalled 37 places in 5 trees.
- Test: version matrix of all 43 modules before and after, build, test and
  race on 1.27, member-check and ledger benchmarks before and after,
  govulncheck on the target, duplicate count before and after, and proof
  that the live binary of each section comes from its reference tree.
- Related: LAW-CI-01, LAW-TEST-01, LAW-LEGACY-01, LAW-GRAPH-01,
  LAW-FE-PERF-01, LAW-PAY-01, LAW-BOTUI-01, LAW-SYNC-01, LAW-NOSKIP-01.

## LAW-CI-01 — Live version, separate report-first jobs, panel checks run in CI (amendment)

- Status: amendment approved 2026-12-31, court cycle 3 (C3-44-1, jury
  23-1).
- Rule added: CI runs on the live Go version of LAW-RUN-01, never a dead
  line, and law documents must not keep referencing a dead version as the
  target. Jobs are separate and report-first with a baseline so only new
  debt goes red: race on concurrent and money packages, govulncheck on all
  modules, lint with staticcheck, gosec and errcheck on new debt, and the
  panel build with its existing prebuild checks including digits and i18n.
  CI token permission is minimal and actions are pinned by digest. Release
  evidence is local and report-first this cycle: SBOM, checksum and
  provenance per binary, verified at install on fake data; the external
  signing provider and its cost stay an owner question and no real release
  happens in this cycle. Each job records its duration in the cycle report.
- Evidence: only 2 trees had a workflow and it pinned the dead Go line with
  unpinned actions; race, govulncheck and lint counts were 0 everywhere
  although the law already required them; the reference panel had 8 prebuild
  checks that no CI ran; law text still referenced the dead Go version.
- Test: the same CI commands run locally with duration and findings reported
  before any job becomes a gate; a fake binary is built with SBOM and
  checksum and its install verification is shown on fake data; the docs
  health scan lists the dead-version references and they leave the list
  after this amendment.
- Related: LAW-RUN-01, LAW-LEGACY-01, LAW-DIGITS-01, LAW-SOURCE-01,
  LAW-TEST-01, LAW-SERVER-05.

## LAW-GRAPH-01 — Cycle-3 synonyms: baseprog, edge, quota, settlement, release (amendment)

- Status: amendment approved 2026-12-31, court cycle 3 (C3-01, C3-14,
  C3-16 and C3-48-2, jury 23-1, 24-0, 24-0 and 24-0), applied in the same
  cycle.
- Rule added: the bilingual synonym set grows by the cycle-3 false
  negatives, each on its governing law as a primary keyword: routing and
  its Persian form on LAW-API-01 and LAW-EDGE-01, memory and profiling on
  LAW-OBS-01, quota and its Persian form on LAW-BASEPROG-01, LAW-CACHE-01
  and LAW-TENANT-01, edge and its Persian form on LAW-EDGE-01 and
  LAW-BASEPROG-01, baseprog on LAW-BASEPROG-01, tenant with hamza,
  isolation and their Persian forms on LAW-TENANT-01, webhook in Persian
  joined form on LAW-WEBHOOK-01, settlement and its Persian form on
  LAW-LEDGER-01, release and its Persian form on LAW-CI-01, integration
  test and its Persian form on LAW-TEST-01. Hamza forms normalize to the
  plain form at build time like ZWNJ and Arabic-letter variants. A primary
  keyword belongs only to the governing law of its concept, so the governing
  law ranks first instead of substring noise. English key search runs on
  keywords and aliases, never on raw node JSON text.
- Evidence: cycle-3 queries returned 0 for routing, memory, profiling,
  quota in Persian, tenant with hamza, isolation, webhook in Persian,
  settlement in Persian, release in Persian and integration test in both
  languages; edge in Persian reached only the section, and baseprog reached
  no governing law.
- Test: Persian and English query proof in the cycle-3 court report,
  governing law first for every concept and writing form, graph check with
  0 errors and self-test green.
- Related: LAW-NOSKIP-01, LAW-SYNC-01, LAW-BASEPROG-01.

## Registry entries approved in court cycle 3

- TECH-react-activity — React Activity trial on one tabbed page, draft and scroll kept | status: trial | laws: LAW-FE-ROUTE-01, LAW-FE-STATE-01, LAW-FE-PERF-01, LAW-PANEL-01 | keywords: فناوری, technology, react, activity, درفت, draft, پنل, panel
- TECH-go-1-27 — Go 1.27 live line target, exact patch pin, module by module | status: trial | laws: LAW-RUN-01, LAW-CI-01, LAW-TEST-01 | keywords: فناوری, technology, go, golang, ارتقا, upgrade, نسخه, version
- TECH-safe-fetcher — One shared safe-fetcher for user URLs, dial-time IP check | status: adopt | laws: LAW-EDGE-09, LAW-TENANT-01, LAW-SERVER-04 | keywords: فناوری, technology, امنیت, security, ssrf, لبه, edge, fetch
- TECH-mutation-diff — Mutation testing on changed lines of money tenant callback packages | status: trial | laws: LAW-TEST-01, LAW-CI-01, LAW-PAY-01, LAW-TENANT-01 | keywords: فناوری, technology, تست, test, کیفیت, quality, mutation
- TECH-property-rapid — Property testing on integer money idempotency callback parser invariants | status: trial | laws: LAW-TEST-01, LAW-PAY-01, LAW-IDEMP-01 | keywords: فناوری, technology, تست, test, کیفیت, quality, property
- TECH-synctest — Fake-clock testing for retry expiry grace and retry_after | status: trial | laws: LAW-TEST-01, LAW-IDEMP-01, LAW-BOTUI-01 | keywords: فناوری, technology, تست, test, ساعت جعلی, fake clock, synctest
- IDEA-golden-journey — Golden fa and en button journey per bot with fake Telegram server | status: adopt | laws: LAW-BOTUI-01, LAW-FE-I18N-01, LAW-DIGITS-01, LAW-TEST-01 | keywords: ایده, idea, دکمه, button, متن, text, تلگرام, telegram, سفر طلایی, golden
- REPORT-secret-leak-scan — Secret leak scan of config responses list responses and logs each cycle | status: adopt | laws: LAW-TOKEN-01, LAW-PRIVACY-01, LAW-BASEPROG-01 | keywords: گزارش, report, راز, secret, کلید, key, امنیت, security, نشت, leak
- REPORT-section-sale-gate — Sale gate evidence per section with owner law and test per item | status: adopt | laws: LAW-SUBSCRIPTION-01, LAW-MONEY-01, LAW-RUN-01, LAW-GRAPH-01 | keywords: گزارش, report, دروازه فروش, sale gate, قیمت, price
- REPORT-webhook-proof-ledger — Webhook proof ledger per bot secret allowed updates dedupe negative test | status: adopt | laws: LAW-WEBHOOK-01, LAW-TENANT-01, LAW-BOTUI-01, LAW-TEST-01 | keywords: گزارش, report, وب‌هوک, webhook, تلگرام, telegram, امنیت, security
- REPORT-living-mutant — Living mutant report from diff-scoped mutation runs | status: adopt | laws: LAW-TEST-01, LAW-CI-01 | keywords: گزارش, report, تست, test, کیفیت, quality, mutation
- REPORT-endpoint-limits — Endpoint and subject inventory with timeout cap and deadline per entry | status: adopt | laws: LAW-API-01, LAW-BASEPROG-01, LAW-NATS-06 | keywords: گزارش, report, مسیریابی, routing, api, سقف, limit, baseprog
