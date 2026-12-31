# Court cycle 8 laws — approved by court 2026-12-31 (48 specialists, 24 jury, 3 judges)

Cycle 8 approved no genuinely new law in its own amendments. It adds the
amendments below to existing laws, plus 5 registry entries (4 adopt, 1 trial),
from project-court-24h reviews 1 to 4 (49 proposals); the jury vote and
judges' decision are in cycle-8-court-fa.md. Two queued-cycle parts were
applied later the same day and are recorded at the end: part 1, the regional
Dragonfly cache gateway, and part 3, LAW-ADS-REG-01. Counts in the
amendments are as at approval on 2026-12-31. Approval votes, evidence as
found, proving tests, related laws, the exact registry entries, the full
owner-decision list and the healthy parts not to rebuild are in the detail
files at the end.

The central finding behind this cycle, proven by fresh source scans: the
cycle 7 court7 contract packages were built and unit-tested but almost never
wired to a real path (backend: only hardened server, security headers and
trace in paneld; frontend: src/court7.ts has 13 exports and 0 importing
files), and several
keep state in in-process memory maps (session, idempotency, rate cap, outbox)
that vanish on restart and are not shared between replicas. Cycle 8 is
therefore wiring, durable state, route-level negative tests and inspector
approval, not new contracts. Wiring an in-memory contract as-is onto a money,
session, rate-cap or delivery path is forbidden: durable state first, then
wiring, then route test, then inspector.

Standing rules bind every amendment. Work is local only, fake/test data: no
push, no production, no real money or customer data. Subscription only; the
owner is never a money intermediary except the platform's own advertising.
One shared payment path, kit/payments and botpay on TON. English digits
always. Other bots' sources are inspiration only. The news bot stays in the
drawer (LAW-DRAWER-01, untouched this cycle). Owner decisions are recorded as
questions in the court report, never invented; the full list is in the
registry detail file. Real sale
stays closed and PriceSet=false until the P0s below close with inspector
approval and the owner sets real prices.

Owner correction 2026-12-31 03:15 and inspector law 2026-12-31 03:19 bind
every entry: approved proposals are added to documents, laws and the central
graph, completed, built and applied locally, tested, and only then reported;
after each applied part an inspector with 10 to 15 programmer,
penetration-testing and security specialists checks the whole project and
approves to the court before the next part starts. Only a real owner
decision, a licence, a real price, production or real money may block
application, reported with clear options. The owner queue cycle was not to
start early in cycle 8 itself, which only prepared its counters, inventories
and closed growth of debt; its part 1 (Dragonfly gateway) and part 3 (ads
key registry and signed settlement) were then applied locally on 2026-12-31
and are recorded below, while per-instance NATS identity, the real
support/ticket/Nil API and group A and B runtime wiring remain queue work
prepared here, not completed here.

## LAW-NOSKIP-01 and LAW-TEST-01 — What "applied" means: built, wired, route-tested, inspector-approved (amendment)

A proposal, contract or law is "applied" only when all four columns are
proven with evidence: built, wired into the real customer or operator path,
negative-tested at route level on that path, and approved by the inspector
gate to the court. A built and unit-tested contract package with no real
caller is built, not applied, and no cycle or final report may count it as
applied. The final report of the 24-hour court lists every approved proposal
of cycles 1 to 8 with these four columns and no row is green without
evidence. The sale-opening gate is an executable checklist, not a document:
real owner PriceSet, durable session, live RLS, audit-before-money, durable
idempotency and PriceSet wiring each with route tests and inspector approval,
the owner queue cycle items, and the Stars/TON legal answer; until every
item is green, buying stays closed in code and no price is shown. Graph
search reaches this rework by the owner's words in both languages (بازکاری,
rework, چرخه 8, cycle 8), and the other cycle 8 false negatives are closed in
the same work: یکپارچگی and integration to LAW-TEST-01, موشن and motion to
the motion law and report, بازبینی کد and code review to the governing law,
کارایی فرانت and frontend performance to LAW-FE-PERF-01, ربات تلگرام and
Telegram bot UX to LAW-BOTUI-01.

## LAW-BOTADMIN-01, LAW-QUEUE-01 and LAW-DAFTAR-01 — Standard admin panel applied bot by bot (amendment)

LAW-BOTADMIN-01 is applied to every bot in the cycle 8 rework, bot by bot
against that bot's own real source, with the small per-bot differences
recorded in that bot's own law section, and the inspector gate approves each
bot before the next bot starts. Order per bot: dashboard counters and last
error from the per-instance backend store, never the browser; broadcast
message, forward, pin/unpin and delete through the shared queue/outbox
contract with per-instance rate limits, count confirmation, segment,
progress, cancel, delivery report and schedule, never a direct unbounded
send loop; then admin controls, block/unblock, mandatory channel join with
check button and resume of the pending action, user list/search/detail and
settings with preview. Every admin action writes an audit row; a forged
admin callback is rejected; a stale button never acts on fresh state. No
second payment path and no money-intermediary model is created; purchase,
payment and support sections go through kit/payments and botpay only. Owner
law 2026-12-31, corrected same day: not only payment — for everything the
shared platform files/modules are used first; if a shared module does not
exist it is created once as a shared platform module for all bots/panels, and
only the user/bot-specific part lives inside the bot, so code stays smaller
and more optimal. Payment instance: kit/payments and botpay/wallet, never a
per-bot payment implementation written automatically. A copied/forked shared
implementation found in the admin-panel matrix is a defect returned to the
executor by the inspector. The news bot stays excluded while LAW-DRAWER-01
stands.

## LAW-CI-01, LAW-RUN-01 and LAW-LEGACY-01 — One supported Go line everywhere, one CI, twin panel endgame (amendment)

The whole platform runs one written Go version on a supported line. The
judges correct C8-01: unifying on go 1.25.0 is rejected because the 1.25 line
is out of support at the end of 2026; unification is module by module onto
the supported line with build, vet, full tests, benchmark and race per
module, an exact patch pin, no hand-pinned GOMAXPROCS, and no module left
with zero tests (log-collector smoke test included). The two live CIs merge
into one: matrix over all 10 panel modules with race, vet, pinned
govulncheck and gofmt baseline, Node step with deterministic install,
typecheck, every prebuild check and panel build, every action pinned by full
40-character SHA with a version comment and updated by reviewed automation,
pinned runner, least-privilege permissions, no floating version and no
swallowed security step, one written Go version, and release evidence
(output digest, SBOM from the real output, build provenance, dist and source
and toolchain hashes in the binary and startup report) verified before any
upgrade. A fake SHA is never written; the real SHA is read from the action's
official repository. The twin panel trees stay byte-identical and every fix
lands on both until the owner names the reference tree; only after green
characterization, visual and ARIA baselines and the owner's verdict does one
tree remain and the other become generated or archived with README and date,
and large files split only along law boundaries with before/after counts.
The two side webs (apimanager/web, nilagent/web) get an explicit verdict
each: upgrade, archive, or reasoned exception; no web stays verdictless.
Vite 8 and React Compiler are tried only on a separate panel copy with
build, bundle and lab INP measured and compiler execution proven before any
migration.

## LAW-API-01, LAW-SYNC-01 and LAW-WEBPROJ-02 — Shared contract wired to every handler, CSP enforced, closed proxy destination (amendment)

Every panel, apimanager and baseprog handler decodes through the one shared
contract (body cap, unknown-field and trailing-data rejection after a report
period, machine error code, trace id) and every listener comes from the
hardened server, with named documented exceptions only for large upload and
live streams; a CI scan turns red on a fresh raw body read or raw listener
outside the exception list. The 18 honest 501 surfaces are wired to the live
capability catalog so web and Creator show the same truth. The reference
tree is completed so paneld builds from it, the live binary and dist hashes
are recorded at startup, CSP violation reports are collected in the
report-only period and CSP is then enforced with chart, font and socket
proven at phone and desktop widths, and route tests cover all 6 security
headers and Fetch Metadata rejection on money and permission paths. Every
proxy (customer bot, platform service, agent and baseprog) checks its
destination against the closed registered internal list for that instance or
service, never redirects to another host, and records destination changes in
the daftar; the local exception stays explicit and recorded. Ads media gets
a rate cap, cache and unguessable names. No fresh direct Redis or Dragonfly
connection outside the gateway is added; the existing direct-connection
counter is reported each cycle until the owner queue cycle migrates it.

## LAW-NATSACL-01, LAW-QUEUE-01 and LAW-SIGN-01 — Generated subject list, durable outbox, shared-secret counter and kid rotation (amendment)

Subject, delivery class and ACL lists for panel and baseprog are generated
from the same shared source as the central graph and a CI scan turns red on
any subject outside the generated list; core is only for statistics and
heartbeat and every mandatory effect rides JetStream with a durable
consumer, explicit ack, stable message id, MaxDeliver and a replayable DLQ.
The in-memory court7 outbox is replaced, never wired as the delivery
guarantee: mandatory outbound events are written to an outbox table in the
same data transaction and relayed with row locking that skips locked rows,
mandatory inbound events land in a durable inbox first with an idempotent
effect, and poison work goes to dead-letter with replay. Returning to direct
publish needs a court verdict with the loss risk recorded. The shared-secret
usage counter per service and its removal date are reported every cycle so
the owner queue cycle starts from a number; identity tokens carry kid and
verifiers accept a public-key list with a two-key overlap so rotation needs
no outage, wired to the real verifier or the dead key-ring code is removed;
customer API tokens gain per-service scope, optional expiry and a
stale-token warning. Full per-instance identity and shared-secret removal
stay in the owner queue cycle and are prepared here, not completed here.

## LAW-TENANT-01, LAW-MIGRATE-01 and LAW-CACHE-01 — Tenant context in code, live RLS proof, policy shape, cache key inventory (amendment)

Live RLS migration is forbidden on any service until its code sets the
tenant context: one shared transaction builder takes instance_id from the
credential, never the request body, and sets it transaction-local so it
never leaks to the next pooled connection; every store of a service with
policies goes through it and a query without tenant context turns the test
red. The application role has no BYPASSRLS and no table ownership, the
migration role is separate, and every service checks its connection role at
startup and refuses to start on a bypass role, the uploader pattern for all.
Policies are rewritten by fresh migration so the setting is computed once
per query and cast on the setting value, never on the column, with the
policy column first in an index on every tenant table; the shared pool
builder forces a connection cap, statement timeout and an application name
carrying service and instance; hot lists move to keyset cursors with a
recorded query plan on large test data, and a fresh index needs a plan and a
measurement. Migrations are proven live on the local test stack with fake
data only: from an empty database, rerun with no effect, two concurrent
runners, changed file with a different checksum, existing-database baseline,
then the two-tenant test on the executed schema for every tenant table, with
duration and locking recorded; the concurrent-index and
not-valid-then-validate patterns for full tables are written into the
migration law. The route-ownership matrix becomes a generated test: every
instance-bearing customer route is hit as the second user and answers the
same not-found, and a fresh route without a guard turns it red. The cache
key inventory is completed per path (deletable cache, counter, quota and
entitlement classes with owner, TTL and size cap, money and quota and
entitlement fail-closed) and a CI scan turns red on any fresh direct cache
connection outside the recorded list, so the debt stops growing; the
owner queue cycle gateway below was built on this inventory.

## LAW-WEBPROJ-03, LAW-DAFTAR-01, LAW-IDEMP-01, LAW-SUBSCRIPTION-01 and LAW-FRAUD-01 — Durable session, audit before money, durable idempotency, PriceSet wiring, durable caps (amendment)

The in-memory court7 session, idempotency and rate-cap maps are test
doubles, never the production guarantee. Sessions carry a per-user session
version in the durable panel-auth store inside the cookie payload; logout,
password change, permission reduction and close-all-sessions raise the
version and the copied cookie dies on the next request, across restart and
replicas; the cookie takes the __Host- prefix and a kid for secret rotation
without logging everyone out, with a counted transition period for the old
name; a server-side idle cap joins the absolute cap, non-positive ids are
rejected in session read and Telegram login, and money, bot-token and
permission actions require fresh authentication in a short window with the
last fresh-auth time recorded. Audit comes before the act on every money,
permission and token path, the refund pattern for all: request line first,
result line after, and no audit means the act does not happen; sensitive
reads (statement, ledger, CSV download, internal notes) carry an audit
record from a closed list; records carry structured target and allowed
before/after values with no secret, connect to the append-only daftar with
its head anchor, and the lost-audit-line counter is zero in every cycle
report. Idempotency for money is a durable store in the money database:
unique on account, action and key, with the canonical body fingerprint,
in-progress state, stored final response for replay and an expiry; the same
key with a different body is a clear error, a concurrent duplicate makes no
second effect, and the key travels to botpay; every money action in panel
and bot takes the contract, topup takes an asset and method allow-list and
an amount cap, settlement release takes a reason and amount confirmation,
and a scan plus negative test prove legacy pay subjects move no money on any
live path with the counter at zero. PriceSet is wired versioned with
currency and effective date into catalog and buying in panel and Creator; no
PriceSet means no sale and no price shown, never a sample price; mock
products are not purchasable on the real path and a mock purchase answers
only inside labelled demo; an unavailable creator makes the catalog an
error, never mock with success; demo opens only with a build flag or
operator login and keeps its badge on every money page; web amounts are
integer minor strings end to end with no float display or summation. Rate and
amount caps are durable and windowed in the shared store (the cache-gateway
path of the owner queue cycle, the panel-auth store until then),
report-first with counters, then enforced with the owner's numbers; operator
money actions take a daily per-operator cap and second approval above the
owner's threshold, with fresh authentication on top; campaign price, budget
and currency caps are checked in the panel before ads.

## LAW-OBS-01, LAW-BACKUP-01 and LAW-TEST-01 — Bounded concurrency, hot-path numbers, trace on the real path, readiness and restore drill (amendment)

The shared bounded-concurrency pattern is wired into the real loops and
workers of panel and baseprog: concurrency cap and bounded queue with
written full behaviour, a deadline on every request and periodic job, retry
with exponential backoff, jitter and an attempt cap, a panic guard in worker
and loop with a counter while the rest keep working, shutdown context
reaching running work, and per-chat and per-instance ordering by key lock,
never a global lock; a CI scan turns red on a fresh background context in a
request path. Hot paths get fixed benchmarks with test data (catalog and
lists, body decode, NATS contract, hot query, RLS policy) and fuzz on decode,
callback and untrusted input outside the contract package too; the profile
endpoint is internal, operator-authenticated and off by default; every
service writes its memory cap in config; fatal-exit logging stays only at
the entry point before the service starts and becomes a returned error on
the running path. One trace id follows a journey from web through panel,
NATS headers and database logs; structured logs carry instance and trace id
and never a secret; RED metrics carry fixed route, subject and operation
labels, never a raw path or user id, with latency histograms for database,
NATS and external services and a written cardinality cap; the metrics
listener is internal and hardened like every listener. Readiness is real on
every service listener: liveness is process only, readiness checks
dependencies with a short timeout and hysteresis and a separate degraded
state for bus, cache and demo; shutdown order is fixed (readiness red, close
fresh input, drain in a time cap, then close pool, cache and bus); paneld is
rebuilt from the reference source and the live binary and health are proven
before any panel-fix visibility claim; a periodic local drill kills database
and NATS mid-journey and restores from backup onto an empty database with
row counts and sums equal to the source. Load proof is a local stepped
scenario on fixed test data (smoke, load, spike with a separate recovery
window, thresholds written before the run that turn it red, arrival-rate
model for APIs, response correctness checked not only status codes, lab INP,
LCP and CLS at phone width labelled local with machine, device and network
named, never a production or real-user claim and never load on production or
a third party), with hot-path benchmarks and fake-clock tests for retry and
expiry before any optimisation.

## LAW-PRIVACY-01 and LAW-WEBPROJ-06 — Real tenant deletion and browser-storage purge on logout (amendment)

Logout purges every panel browser-storage key through the shared purge
contract, chat and ticket drafts take a short life and a shared-device
warning, and the sidebar cookie takes Secure and SameSite. Tenant deletion
is a real executable path: the per-bot data inventory from real documents,
deletion or anonymisation of every tenant table under that tenant's own RLS
context, removal of tokens, sessions and drafts, and a daftar record that
does not keep the deleted data itself; backups purge on a written expiry
cycle. Deletion needs a second confirmation and a written grace, and the
customer is told before deletion that deleted data does not come back;
retention periods and the legal basis stay owner questions and the court
invents no number.

## LAW-PRODUCT-01, LAW-GROWTH-01, LAW-FE-SUPPORT-01 and LAW-PRIVACY-01 — Activation surface, anonymous events, honest demo support, consent surface (amendment)

The activation checklist renders only from the server response (first-value
row and instance state), never a local tick, with honest empty, error and
stale states; the first step of every bot is its recorded first value and
stays open until the server confirms it. Product events are a closed list
(bot creation started, first value reached, subscription started,
subscription renewed) carrying only event name, instance id and time, no
user text and no raw Telegram id, sent only through the panel API path with
sampling and a server kill switch, feeding the cycle 7 experiment validity
gate; any fresh event needs a court review, and referral amount, cap, expiry
and market stay owner decisions with no real credit issued. Until the real
support API of the owner queue cycle is wired, every demo support surface is
removed or carries a clear not-sent label with sending disabled, the
fixed-help and page-and-ticket context contract for Nil is prepared so
wiring day is only wiring, and no fake SLA success is built. The versioned
consent page reads its text from the server, shows the version and wires
acceptance to the backend receipt; terms and paysupport commands in the bots
point at the same versioned text; the final legal text stays with the
owner's counsel and the Stars decision is recorded with its three options
(off-Telegram sale on TON, Stars inside the same shared kit/payments and
botpay path, or dual sale with separate prices), never decided by the court
and never a second payment path.

## LAW-PANEL-01 and LAW-FE-STATE-01 — Frontend contract adoption counters and baseline burn-down (amendment)

The frontend contract is adopted, not redefined, and adoption is counted:
the prebuild check prints how many forms are not yet on the shared mutation
contract and growth turns red, money, creation and renewal forms first
(stable key, timeout, abort, success only from the server), then the rest in
batches, each batch separately revertible. The component base is recorded in
components.json so the tooling recognises it; every baseline debt item gets
an owner and a removal order and the baseline burns down instead of being
held: native confirm becomes the amount-bearing confirmation dialog, stray
logging and outline removal without a visible focus ring and reasonless lint
disables burn to zero, and the scan scope widens from src to the whole panel
tree so debt outside src is counted too. Real timers move to the
visibility-aware interval, an honest offline banner comes from the offline
contract with no sensitive cache, logout and account switch call the storage
purge, and a manifest with icon, name and theme colour and no sensitive
service worker allows home-screen return without claiming real offline.
Print and download on report and subscription invoice pages wire to the
print contract with header, date, English digits and a closed
printable-field list, and wide tables are measured at tablet and desktop
widths with horizontal overflow red. Number and date formatting takes the
one shared path everywhere, Persian text outside the message catalog burns
down in batches with a prebuild counter whose growth is red, and existing
direction isolation is measured, not disturbed. Money, creation and login
forms wire label, description and error to the field with focus to the first
error, then the rest in batches; every outline removal gains a visible focus
ring, every page carries one top heading, and an axe or ARIA snapshot gate
joins CI. Web-vitals measurement wires in development with light sampling
and local reporting, either through the web-vitals library or with the same
BFCache and visibility edges proven by test in the hand-written measurer,
before any code splitting; the good-INP reference is 200 milliseconds at the
75th percentile and the final budget stays the owner's. Deep links take one
shared versioned builder and reader with no secret in the link, old buttons
stay without sensitive effect and answer with guidance, and shared web and
bot texts (package name, subscription state, next step) read from one
catalog. Motion is executed, not only inventoried: every panel motion is
measured in the browser with duration, path and calm equivalent, the golden
journey runs at phone width with reduced motion on and off and main text
visible immediately in both, duration and simultaneous-motion caps are red
thresholds, a fresh motion without a calm equivalent turns its own diff red,
and a View Transition trial stays on one separate page change with numeric
comparison, never a general migration. The visual and ARIA baseline is built
on the CI platform for every customer and money page and a fixed sample of
admin pages at phone, tablet and desktop widths, light and dark, fa and en,
with fixed data, font and clock, dynamic content masked and animation off
for the shot; updating a baseline without reading the diff is forbidden, a
missing baseline is red, and every page carries a written verdict against
the owner's spacious phone card, single-line label and full-page standard or
a correction with owner and order. Text and button budgets run on every bot:
fa and en labels untruncated at phone width, callback data under its cap,
user text escaped, and golden snapshots of the panel and Creator journeys
side by side.

## LAW-BOTUI-01, LAW-WEBHOOK-01 and LAW-CREATE-01 — Bot API registry wired bot by bot (amendment)

Every bot passes through the one Bot API compatibility registry: getMe read
in its current full-info shape, managed-bot creation with token fetch and
rotation, the managed-bot event and access settings, webhook registration
with secret token, the exact allowed updates of that bot and a written
pending-update decision, commands and settings from one source, and an
explicit verdict with a reason per bot for every unused capability.
Execution is bot by bot against a fake Telegram server with test data, never
a real token and never a production call; group A and B main wiring stays in
the owner queue cycle, so until those files free up this cycle completes the
contract and fake-server test of every bot and keeps the main connection in
that queue, recorded, never silently dropped. A stale fake server turns red
in the same cycle through the Bot API radar diff.

## LAW-TEST-01, LAW-CI-01 and LAW-GRAPH-01 — Behaviour tests, generated counts, machine review (amendment)

The panel gets its first behaviour tests: check scripts stay the first
layer, the first component and API-contract tests run on one golden journey
with test data against a versioned fake server, the browser test tool is
chosen by a bounded trial on that one journey, mutation runs only on changed
lines of money, tenant and callback packages with survivors reported in
review and no global score, one skip ledger covers every tree with owner,
reason and deadline per skip, and parallel tests run only on stateless tests
with race green and before/after timing; coverage alone is never a gate and
is reported by governing law and diff. Every document count is generated
from source (files, pages, bots, laws, graph nodes and edges, modules,
tables) and hand-written text keeps only verdict and reason; governing-law
headers and internal links are scanned, contract and runbook examples
compile and run so a stale example turns red, and the known-limitations
ledger and release notes of every bot generate from that bot's own laws.
Machine review runs on the fresh diff of every tree with a real lint tool
chosen by bounded trial so a lint disable means something: every fresh
disable needs reason, owner and review date, fresh stray log, native
confirm, outline removal without replacement and unsanitised raw HTML turn
red, and any escrow, commission or customer-money-holding word in a fresh
diff without a law reference and the ads exception turns red; legacy debt is
a counted baseline burning down under the adoption rule and only fresh debt
gates; mutation survivors arrive as review findings, not a score.

## LAW-CACHE-01 and LAW-TENANT-02 — Queued cycle part 1: regional Dragonfly gateway built (amendment)

Applied locally 2026-12-31. The shared kit/cache gateway is regional:
credential carries product, instance_id and region, a gateway serves exactly
one region and refuses cross-region and unknown-product credentials (default
deny), keys are kc:v2:{instance}:region:product:namespace:purpose:class:hash
with the instance hash tag for one cluster slot, only lookup is evictable
and fail-open while money, quota, entitlement, lock, idempotency, session
and sensitive rate limits are no-eviction and fail-closed, TTL and value
size are capped per purpose, the gateway re-authorizes every key against
the credential, rate-caps per instance, audits metadata only, invalidates by
closed event set, shares only lookup inside one region, and a shard registry
picks accepting shards with free capacity in the instance region only. Every
graph bot has one contract in the shared registry with baseline plus bot
namespaces, enforced on every key; bots never connect to Dragonfly and never
hold its credential, and the gateway store refuses plaintext or
password-less Dragonfly outside a local fake. Circuit breaker with half-open
probe fronts the store; lookup falls back to source, sensitive purposes stay
fail-closed. Dragonfly licence stays an owner question and the technology
stays on hold; PriceSet=false is untouched.

## LAW-ADS-REG-01 — Queued cycle part 3: per-instance ads key registry and signed settlement

Applied locally 2026-12-31; registered in the central graph by the
integrator in the queued bring-up part, as the part report requested. Ads
settlement only from a view/membership event signed with the registered key
of that same instance, with a one-time nonce and the price taken from the
platform price table (the event carries no amount), from system:ads to the
publisher instance only. Unsigned, forged, replayed, cross-instance-signed,
unknown-instance and revoked-key events never settle and never even pend; a
forged event never burns a legitimate nonce. One public key belongs to
exactly one instance (no cross-tenant alias), rotation has a grace window
for the old key, revocation is immediate and fail-closed, and a full replay
store refuses instead of evicting live nonces. A view settles once per
(campaign, user) platform-wide, a positive membership once per (instance,
chat, user), member=false verifies and claims only with no income. The
intermediary exception is only these two ads event types (LAW-BOT-ADS-02);
no other intermediary path exists. Until the owner sets prices (PriceSet)
and the real wallet ledger is wired, real ads money is forbidden: with
PriceSet=false a valid event stays pending, the ledger stays empty and
releasing pending is refused. The canonical form and the -10m/+2m window are
the already-applied sponsor signing contract, not a second signing scheme;
at production wiring the canonical form must be imported from the contract
package so no duplicate remains.

## Detail Files

- `~/workspace/custom-skills/platform_laws/LAWS-COURT-CYCLE8_BACKEND-DETAIL.md`
  — approval votes, evidence as found, proving tests and related laws for the
  backend, security, money, privacy and queued-cycle amendments above. Open
  with `muse.read` when implementing or auditing one of them, or checking
  whether a finding has actually closed.
- `~/workspace/custom-skills/platform_laws/LAWS-COURT-CYCLE8_PRODUCT-FRONTEND-DETAIL.md`
  — approval votes, evidence as found, proving tests and related laws for the
  product, frontend, bot-UX and quality amendments above. Open with
  `muse.read` when implementing or auditing one of them, or checking whether
  a finding has actually closed.
- `~/workspace/custom-skills/platform_laws/LAWS-COURT-CYCLE8_REGISTRY.md` —
  review scope and the C8-13A/C8-13B renumbering, the full owner-decision
  list, the healthy parts not to rebuild, and the
  exact 5 registry entries added this cycle with their laws and keywords.
  Open with `muse.read` for a registry entry, an owner decision, or what not
  to rebuild.
