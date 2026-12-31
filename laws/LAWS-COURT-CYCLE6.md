# Court cycle 6 laws — approved by court 2026-12-31 (48 specialists, 24 jury, 3 judges)

Cycle 6 approved no genuinely new law. It adds the amendments below to
existing laws, plus 12 registry entries (10 adopt, TECH-pg-trgm trial,
TECH-local-bot-api-server hold), from project-court-24h reviews 1 to 4 on
the group B bots ai-credit, digital-shop, downloader and music-bot; the jury
vote and judges' decision are in cycle-6-court-fa.md. Provenance, evidence,
proving tests, related laws, the exact registry entries and the full owner-
decision list are in the detail files at the end.

Standing rules bind every amendment. Work is local only, fake/test data: no
push, no production, no real money or customer data. Subscription only; the
owner is never a money intermediary except the platform's own advertising.
One shared payment path, kit/payments and botpay on TON. English digits
always. Other bots' sources are inspiration only. The news bot stays in the
drawer (LAW-DRAWER-01, untouched this cycle). Owner decisions are recorded
as questions in the court report, never invented; each amendment below names
its own, and the full list is in the registry detail file. Real sale stays
closed and PriceSet=false until the blocking items in these amendments close
and the owner sets real prices; central STT and resolver connections stay
off until the baseprog P0s close.

## LAW-RUN-01 and LAW-SYNC-01 — One shared group B runtime and wiring on the real kit; extraction only after characterization (amendment)

Group B runs on the same shared runtime and kit as the existing bots and
group A, never on four divergent entry points and never on four copied
194-line wiring files; wiring copied per bot is a defect and shared wiring
lives once in the kit. The kit is versioned and every bot startup report
names the kit version and the source hash and tool version it actually runs.
The digital-shop module name matches the other modules. Shared-core
extraction (i18n, wiring, ratelimit, panel) happens bot by bot with a
strangler only after characterization tests of the current copies are
green, with duplication counted before and after; no extraction without a
green characterization test, and each bot's own text and laws stay separate.
One Go version is written for group B and the whole reference trees;
upgrading is module by module with benchmark and race evidence and a radar
entry carrying owner, review date and upgrade or removal criterion, never
one floating version in CI and another in go.mod.

## LAW-NATSACL-01, LAW-QUEUE-01 and LAW-SIGN-01 — Subjects generated from the graph; signed central responses; replay ledger (amendment)

The subject list of every group B bot is generated from one source shared
with the central graph and the ACL, with product prefix and version on every
subject and one name for the central STT service; legacy pay.deduct and
pay.credit subjects are deleted, never kept beside kit/payments. Delivery
class is written per subject: statistics and heartbeat on core, every
mandatory effect (order paid and refund, credit settlement and exhaustion,
music delivery and takedown, subscription activation) on JetStream with a
durable consumer, explicit ack, stable Nats-Msg-Id from the event id,
MaxDeliver with backoff and a replayable DLQ from advisories; a publish
error is never silently ignored. The signed envelope carries a key of at
least 32 bytes, kid, version and revocation, a non-empty EventID, and a
replay ledger for EventID inside the freshness window. Central responses
(downloader resolver, music STT) are signed envelopes echoing the request
EventID with deadline and body cap; unsigned or mismatched central JSON is
rejected, and voice travels by claim-check, never inline without a cap.
Empty subject and capability lists for the group B bots in the graph are a
recorded defect: they are filled from the generated list when this lands,
never hand-invented, and legacy subject names are not registered into the
graph.

## LAW-TENANT-01 — Postgres adapter and complete RLS for every group B bot; actor in the service layer (amendment)

Every group B bot gets the shared platform Postgres adapter (pgstore with
instance identity from the credential and a BYPASSRLS check) behind its
current store interface; the in-memory store is for test and demo only and
never starts in non-demo mode, and the ai-credit whole-ledger JSON snapshot
is test-only once the adapter lands. Every table carries instance_id first
in a composite primary key, policies with USING and WITH CHECK both,
composite foreign keys (instance_id, id) on every cross-table reference so a
cross-tenant reference is rejected in the database, unique idempotency
constraints for orders, credit reservations and downloader job dedupe, CHECK
constraints on quality and counters, and a separate app role that is
neither superuser nor BYPASSRLS. All schemas sit under the shared kit
migration engine with numbered files, checksum, advisory lock, lock and
statement timeouts, expand-only lint and a baseline for existing databases;
the current music-bot schema becomes migration 1 and its corrections
migration 2. Search and hot paths are indexed only with EXPLAIN evidence on
large test data: a stored normalized column and a trigram index for music
title, artist and album first, lyrics only by separate measurement, partial
indexes on active status and due time with instance_id first, keyset
pagination with cursor, and a shared pool builder with mandatory MaxConns,
statement_timeout and application_name naming bot and instance. Every
writing service function takes an actor and checks owner or admin itself;
the global kill switch is platform-role only and daftar-recorded; every
music read path passes the same plan gate and chart caps apply to the total
including private tracks.

## LAW-QUEUE-01 and LAW-WEBHOOK-01 — Update inbox, event outbox and durable downloader queue for group B (amendment)

The cycle-4 update-delivery contract applies to group B: an update is first
stored in the inbox of its instance by update_id, then processed with
status, attempts, dead-letter and idempotent effect. Mandatory outbound
events are written in the outbox table in the same data transaction and
relayed with FOR UPDATE SKIP LOCKED to JetStream. A downloader job is a
durable record: acceptance, quota reservation and queueing in one
transaction, worker claim with lease, and recovery of stranded jobs after
restart with quota released or continued by contract. An uncertain
digital-shop order gets a periodic recovery loop querying the supplier by
client_ref until it reaches a definite state. Retention of inbox, raw body
and outbox is an owner and privacy decision; the court invents no number.

## LAW-IDEMP-01 and LAW-FRAUD-01 — Idempotency fingerprint; refunded keys never re-execute; caps reserved at order creation (amendment)

An idempotency record carries a body fingerprint (instance, user, tier and
prompt hash for ai-credit); a mismatch is a clear error and never returns
another user's settled answer, an empty key is rejected, and a refunded or
in-flight key never executes the provider a second time, it returns the
prior result or waits. A shared downloader flight checks the blocklist of
each waiter's own instance before delivery, and the file_id layer carries
the same check. Digital-shop daily caps are reserved atomically at order
creation, not only counted at quote time, and Quote itself has a rate limit
and an open-quote cap. Callback one-time tokens carry expiry and a per-user
count cap with one stale-menu message. Concurrency bounds from the shared
kit apply to group B: bounded workers with per-chat ordering and per-update
deadline, a waiter cap per viral job with a clear answer past the cap, retry
with exponential backoff and jitter and an attempt cap, panic guard in
workers and periodic loops with a counter, and a shutdown context that
reaches running work. The downloader join-the-running-job pattern is the
shared singleflight usage in the kit for ai-credit and music-bot duplicate
concurrent calls.

## LAW-API-01, LAW-EDGE-09 and LAW-FE-DEMO-01 — One panel body and error contract; one hardened listener; demo only on localhost (amendment)

Every group B panel uses the shared platform Decode (body cap with 413 and
body_too_large code, unknown-field and trailing-data rejection, one error
shape with machine code and trace id) and one shared hardened server builder
with ReadHeaderTimeout, ReadTimeout, WriteTimeout, IdleTimeout,
MaxHeaderBytes and a local default address for every bot and panel listener;
a public listener exists only behind the edge with TLS and a daftar record,
with a documented exception for large-upload endpoints. The demo contract is
one for all 17 bots: demo only on 127.0.0.1 with a clear label, and
digital-shop fails closed without a demo flag like the other three group B
bots, with its demo PriceVerified staying inside demo. CDN destinations take
a closed domain allowlist and central download rejects redirects to private
destinations. Diff review continues the cycle-4 error contract on group B:
panic only at startup with a reason, log.Fatal only in main, no raw
printing, no context.Background in a handler, and any escrow, commission or
customer-money-holding wording in a fresh production diff is red without a
law reference and the advertising exception; old debt is counted in a
baseline and only fresh debt is red.

## LAW-TOKEN-01 and LAW-NIL-01 — One panel token; sealed snapshot and delivery code; named Nil approver (amendment)

All 4 group B bots use the one kit panel-token shape with kid, lifetime cap,
revocation and product audience; a token never travels in a printed URL or
query and is exchanged through a short-lived one-time ticket. The ai-credit
ledger snapshot is either deleted in favour of Postgres or sealed and
versioned with AAD, fully validated on Load, saved after every change under
lock, and never holds the full provider answer; spent credit never revives
on restart. Digital-shop delivery codes and numbers are stored sealed, shown
once, then cleared or shortened, and the panel mask reveals no usable part.
A human Nil approval carries approver identity, time and scope, never a
self-declared boolean. KEK custody stays an owner decision.

## LAW-CACHE-01 — Data classes and memory caps for group B in-process state (amendment)

Every in-process state of every group B bot is listed in the law with a data
class: evictable cache with TTL and entry and size caps (ai-credit answer
cache, downloader and music-bot file_id), conversation state with a message
cap and a written restart behaviour, and counters and quota never in the
evictable class. The downloader layer-1 LRU and TTL pattern moves to the
shared kit and all 4 bots use it; takedown cleanup uses a reverse key index,
never a whole-map suffix scan. Where a real cache is needed its path is the
cache gateway under LAW-CACHE-01 or a written court exception; silence is
forbidden. The Dragonfly licence for sale stays an owner decision and the
technology stays in hold.

## LAW-PRIVACY-01 and LAW-DAFTAR-01 — Retention executed for prompt, search and history; audit on all 4 group B bots (amendment)

The data inventory of each group B bot is generated from its real schema,
store and events: what data, where, until when, deleted how. Every retention
job has a scheduler, an execution report and an alarm when it does not run;
answer cache, conversation history and search carry TTL. The central STT and
resolver contracts state voice, text and media retention and deletion
explicitly, and the shared downloader cache is either per-instance or its
sharing basis is written in the bot law. Every sensitive act of all 4 bots
writes an audit record with actor, act, target, reason and result into the
append-only daftar, and an audit-write failure stops a money act. OwnerGrant
is one atomic transaction with double-entry lines and every step error
returned. Daily reconciliation of credit against provider cost and of orders
against refunds is reported. Retention periods and legal basis stay owner
decisions.

## LAW-PAY-01 and LAW-MONEY-01 — Payment confirmation checks amount and reference; Stars gate fail-closed; digital-shop money model explicit (amendment)

Payment confirmation checks amount, currency, buyer and reference against
the order; a mismatch means pending and an open reconciliation line, never
delivery. The Stars gate sits on the real checkout path and, until the owner
decides the rail, digital-goods sale inside Telegram stays closed in every
currency; the rail choice is an owner legal and money decision. An unpaid
order expires, is cancelled and releases its cap; failed refund and
uncertain orders get a scheduler, an owner and a deadline. Downloader
subscription purchase reserves the attempt atomically, records it durably
and grants idempotently, with the receipt checked against amount and
reference, so concurrent calls and restart never extend twice. OwnerGrant
with a duplicate reference and different parameters returns a clear error.
The digital-shop money model is explicit in its bot law: buyer money goes
directly to the shop owner, platform income is only the bot subscription, no
escrow and no commission, and the sale gate proves no platform holding
exists on that path. Stale escrow wording in group B design documents and
READMEs is removed or quarantined with a header pointing at the governing
law, and Persian digits in those documents are cleaned with a
before-and-after scan.

## LAW-SUBSCRIPTION-01 — PriceSet for group B; a price change revokes verification; one sale gate for all 17 bots (amendment)

A versioned PriceSet with currency and effective date reaches all 4 group B
bots; its absence means do not sell, never a sample price, and money prices
are always integer minor units with float out of the domain. Changing a
price revokes PriceVerified, and price verification takes a real path with
actor and daftar record; zero, negative and overflowing prices are rejected.
An unknown plan means free or rejection, never a silent paid tier; cost caps
and quota carry plan ceilings and zero meaning unlimited exists only by
explicit platform declaration. The free daily quota is drawn from a pool or
the advertising budget with a total instance cap. One sale gate binds all 17
bots with a per-bot checklist: real PriceSet, source and licence, payment
rail, actor and audit, retention and deletion, two-tenant test, and the
versioned legal surface (capability, terms, privacy, paysupport, refund and
consent state) from the server catalog; until every line is green
Sellable=false and no price is shown, including preview prices in non-demo
mode. Virtual numbers, gift cards, the downloader resolver and the music
archive stay quarantined until owner legal and supplier decisions. Real
prices, grace, proration, sale order and market stay owner decisions; the
court proposes order by cost and risk evidence and decides none of it.

## LAW-FRAUD-01 — Speed, amount and cost caps for all 4 group B bots (amendment)

Speed, amount and cost caps live in the shared kit with durable counters for
quote, order, recipient, grant and report. High-fraud digital-shop goods get
review, delivery delay and a new-buyer cap, and virtual numbers stay
quarantined until the owner legal decision. Music quota is per-user and
per-instance both, and every read path including chart, similar, album and
inline search draws quota. A global takedown takes a platform actor, a
daftar record and a reversal path. Numeric thresholds stay owner decisions;
caps start report-only with counters before they gate.

## LAW-OBS-01 — Structured log, trace and RED metrics; hot-path benchmark; readiness, per-instance port and ordered shutdown (amendment)

The kit observability contract reaches group B: structured slog with
instance and trace id across log, NATS header, HTTP and update, RED metrics
with fixed route, subject and op labels never raw path or user id, latency
histograms for store, NATS, Telegram and external providers, and queue
depth, waiter, cache hit-rate, bus state and pool metrics; a log scan shows
no token, key or full delivery code. Hot paths carry a fixed benchmark and
fuzz set with named test data and machine, median of runs, and a profile
endpoint that is internal, operator-authenticated and off by default, with a
per-instance memory cap in config. The shared runtime serves healthz for
process liveness only and readyz for dependencies with short timeout,
hysteresis and a separate degraded state for bus, cache and demo; the port
comes from the instance id and no port is fixed in code; shutdown order is
fixed: readiness red and fresh input closed, drain updates, requests and
jobs inside a time cap, then close pool, cache and bus. Local kill and
restore drills per bot record row counts and sums against the source.
Provider, cost cap, RPO and RTO and load target stay owner decisions; until
then benchmarks and drills report locally and never gate.

## LAW-PRODUCT-01, LAW-GROWTH-01 and LAW-FE-SUPPORT-01 — Server journey state; experiment ledger before any referral; no fake support success (amendment)

The server returns a versioned journey state per instance (created, token
connected, first setting, first real value, subscription active or expired)
and the panel renders only that as a checklist and one next-step card; an
absent product or PriceSet=false shows no price with a clear reason,
resumption continues where it stopped, and no token or free user text enters
an event. Growth starts with an experiment ledger, not an incentive: every
experiment carries name, hypothesis, population, control group,
subscription-cost cap, anti-fraud and end date, judged only by activation
and renewal never raw clicks; subscription-credit referral is simulated in
that ledger with no real credit issued until the owner sets amount, cap,
expiry and market, and no intermediary model or fake member is built. Every
support act either makes a real server request with a server result or its
button is removed; fake success is a defect. The SLA clock is dual, first
response and resolution, pausing while waiting on the customer with a
recorded reason, report-only beside the current clock first; after ticket
close a one-tap CSAT with a skip option, macros carry version and owner, Nil
drafts and a human sends, and pre-ticket deflection only shows related help
and never closes the ticket path. SLA numbers, working hours and CSAT
sampling stay owner decisions.

## LAW-PANEL-01 and LAW-FE-I18N-01 — Route manifest, error reporting, abortable load, shell contract, typed message catalog, bundle budget (amendment)

A route manifest generated from the current Routes is the one source for page
name, customer and manager group and access, and route section derives from
it; PageBoundary reports the render error with route and build id and no user
text; the request layer carries AbortController, dedupe and a freshness
stamp so a stale answer never covers a fresh one. React 19.2 and Activity are
tried only for tabs holding drafts and only after the manifest, never
together with code splitting. The Radix lock becomes a machine inventory:
every ui component names its base, tokens and colour exception, native
confirm is replaced by the shared Dialog, and Base UI is measured only on one
isolated component Radix lacks, in a trial page, so the owner decision
carries evidence; no wholesale migration is approved. Main customer, bot and
ticket cards carry their own container so mobile, side column and desktop
share one card law, with larger touch targets and spacing for coarse
pointers and the bottom bar always counting safe-area; page breakpoints stay
for the shell frame only. The shell frame contract fixes rail and content
widths at 768 and 1100, scroll-padding equal to header and bottom bar, focus
return to the opener, and the shortcut list inside CommandPalette. Panel text
outside i18n moves in counted batches to a typed message catalog so a missing
key fails typecheck, Muse and registry and storeCatalog and chatStore
first, with pseudo-language and bidi tests over mixed Persian, English,
numbers, links and TON units, and the digits check prints its scope so every
Persian-digit line is fixed or carries a named exception. Accessibility proof
is geometry, not only axe: axe with baseline, ARIA snapshot of the main
region, target size and spacing, focus visibility under header and the
floating Nil bar, and forced-colors and high-contrast modes; outline-none is
allowed only with an equivalent focus replacement. Bundle size per customer,
manager, Nil and chart group is measured and budgeted before splitting;
manager, chart and Muse pages go lazy with per-group CSS, file names carry
a content hash with immutable cache and ETag kept for index, and INP, LCP and
CLS report locally with named device and network and never gate production
until the owner sets caps. The motion inventory is locked by an automated
test: the main journey at 390 pixels with reduced-motion on shows main text
and buttons immediately and completely, nothing over the motion budget and no
text stuck at zero opacity, and fresh motion without a calm equivalent is red
in the same diff. Internal panel pages of the 4 group B bots are inventoried
and judged page by page against the same panel law; each page either joins
the main panel or carries a written reason as that bot's own internal page.
Reference panel tree and Radix vs Base UI stay owner decisions, and panel
code waits for the parallel program to free the tree.

## LAW-BOTUI-01 — File and audio delivery contract; one i18n core with golden snapshots; journey parity matrix (amendment)

One file-delivery contract in the kit for every file bot: cached per-instance
file_id first, then multipart upload to the cap, never a URL for a file over
20 megabytes, conversion or a clear rejection for a non-MP3 and non-M4A music
format, caption at most 1024 characters in fa and en, and a clear user
message when a file passes the cap instead of a raw Telegram error; a local
Bot API server for 2000-megabyte upload is an owner option with its cost and
upkeep, never court-built. One i18n core in the kit (language from
language_code with a clear default, English-digit formatting, one escape)
with each bot's text separate on that core; golden text and button snapshots
of every main journey of all 4 group B bots lock in fa and en, with automated
scans for Persian digits, over-budget callback buttons and unescaped user
text, and the cycle-5 command-menu registration sits on the same core. A
generated parity matrix per bot for all 17 bots lists store name and
description, commands and menu, main buttons, stale callbacks and their
answers, terms and paysupport answers, panel return link and activation
step; every web, Creator and bot difference or missing store entry carries a
named reason, a stale button lands the user on today's right page and never
re-executes money or a sensitive act.

## LAW-TEST-01 and LAW-CI-01 — Fuzz and property targets; two-tenant integration; stepped load; real CI with SHA pins (amendment)

Every group B bot carries a fuzz and property target list with a written
property: downloader link parsing and resolver (no panic, no size escape, no
private address), ai-credit ledger (balance never negative, settle and refund
idempotent), digital-shop quote, delivery and refund (delivery only after
confirmed payment and only once), music normalized search (fa and en one
result); every crasher found becomes a fixed regression test and timed fuzz
stays separate from fast CI. The integration matrix runs each group B golden
journey on the local stack with fake data and two simultaneous instances,
proving no leak of data, file_id, credit or order between tenants, on the
cycle-5 shared fake harness with versioned supplier, resolver and
model-provider contracts. Load is stepped and local with thresholds written
before the run: smoke, then load, then spike with the recovery window
measured separately, then a short soak for connection and memory leaks;
hot-path benchmarks use b.Loop and benchstat before any optimisation, never
production and never real money, and the per-instance load cap stays an owner
decision so load reports locally and never gates until then. One CI covers
every reference tree: each group B module in the test matrix, race on
concurrent packages, govulncheck, gofmt and vet with an old-debt baseline
where only fresh debt is red, actions pinned to full SHA with a version
comment, least-privilege permissions, and one written Go version whose
upgrade takes a court decision and benchmark evidence; the cycle-5 release
evidence sits on this CI output.

## LAW-GRAPH-01 — Cycle-6 synonyms: digital shop, refactoring, motion, group B (amendment)

The bilingual synonym set grows by the cycle-6 false negatives, each on its
governing node: the Persian digital-shop name as a bot alias beside the
registered title, the Persian refactoring word as a primary keyword of
LAW-LEGACY-01, the Persian motion word as a primary keyword of
LAW-FE-A11Y-01, and the group B tag in both languages as an alias of the 4
group B bots so the whole group is findable by its cycle name. Support and
ticket already rank LAW-FE-SUPPORT-01 first by primary keyword from cycle 4;
that ranking is re-proven in the cycle-6 query proof instead of being
re-added. Duplicate registry proposals are rejected with the existing node
named, never added as a second truth.

## Detail Files

- `LAWS-COURT-CYCLE6_BACKEND-DETAIL.md` — approval votes, evidence as found,
  proving test and related laws for the backend/money amendments above
  (shared runtime through observability). Open when implementing or auditing
  one of those, or checking whether its finding has closed.
- `LAWS-COURT-CYCLE6_PRODUCT-FRONTEND-DETAIL.md` — approval votes, evidence,
  proving test and related laws for the product, panel, bot-UI, test/CI and
  graph amendments. Open when implementing or auditing one of those.
- `LAWS-COURT-CYCLE6_REGISTRY.md` — exact cycle-6 registry entries with
  status, laws and keywords, the review scope, the two duplicate proposals
  rejected, and the full owner-decision list. Open for a registry entry or
  an owner question.
