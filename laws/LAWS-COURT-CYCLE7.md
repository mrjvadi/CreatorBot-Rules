# Court cycle 7 laws — approved by court 2026-12-31 (48 specialists, 24 jury, 3 judges)

Cycle 7 approved no genuinely new law. It adds the amendments below to
existing laws, plus 5 registry entries (all adopt), from project-court-24h
reviews 1 to 4 (48 proposals); the jury vote and judges' decision are in
cycle-7-court-fa.md. Counts in the amendments are as at approval on
2026-12-31. Approval votes, evidence as found, proving tests, related laws,
the exact registry entries, the full owner-decision list and the healthy
parts not to rebuild are in the detail files at the end.

Standing rules bind every amendment. Work is local only, fake/test data: no
push, no production, no real money or customer data. Subscription only; the
owner is never a money intermediary except the platform's own advertising.
One shared payment path, kit/payments and botpay on TON. English digits
always. Other bots' sources are inspiration only. The news bot stays in the
drawer (LAW-DRAWER-01, untouched this cycle). Owner decisions are recorded
as questions in the court report, never invented; amendments name theirs
where they have them, and the full list is in the registry detail file. Real
sale stays closed and PriceSet=false until the blocking items in these
amendments close and the owner sets real prices.

Owner correction 2026-12-31 03:15 binds this and later cycles: approved
proposals are added to documents, laws and the central graph, completed,
built and applied locally, tested, and only then reported; a queue-only
report is not a finished cycle. Only a real owner decision, a licence, a real
price, production or real money may block application, reported with clear
options. Owner order 2026-12-31 03:17: after the cycle 7 report, the
complete approved list of cycles 1 to 7 is written in one place and reworked
end to end (documents, laws, graph, local build and application, tests),
reporting only real defects or blockers with options.

## LAW-CI-01, LAW-RUN-01 and LAW-LEGACY-01 — One supported Go line, module boundaries, twin panel trees, radar calendar (amendment)

Panel, apimanager, shared, dbmigrate, nilagent and baseprog run one written
Go version on a supported line; upgrading is module by module with full
tests, benchmark and race evidence, never one floating version in CI and
another in go.mod. The shared module boundary is written: shared contracts
and adapters stay shared, service-owned logic stays with its service, and no
module ships with zero tests. The two identical 428-file panel trees are
applied to together and kept byte-identical until the owner names the
reference tree; only then is the twin generated from the reference or
archived with a README and date. Large files are split only after green
characterization, visual and ARIA baselines, along law boundaries. Every
trial or hold technology carries an owner, a review date and an upgrade or
removal criterion; Vite 8 and React Compiler are tried only on a separate
panel copy with build, bundle and lab INP measured before any migration,
because the old compiler configuration silently does not run on Vite 8.

## LAW-API-01 and LAW-SYNC-01 — One body and error contract, hardened listeners, capability catalog with honest 501 (amendment)

Panel, apimanager and baseprog use the shared hardened decode and listener:
body cap with 413 and body_too_large, unknown-field and trailing-data
rejection (report period first, then hard rejection), one machine error
shape with trace id, and ReadHeaderTimeout, ReadTimeout, WriteTimeout,
IdleTimeout and MaxHeaderBytes on every listener, with named exceptions only
for large upload and live streams. The 18 honest 501 hub responses are
registered in the server capability catalog with status and reason; web and
Creator show the same truth, never an empty page or fake success, and no page
exists without a matching capability. Browser security headers are one hub
middleware: strict CSP (report-only first), frame-ancestors none, nosniff,
Referrer-Policy, Permissions-Policy and HSTS on https only; same-origin
checks read Sec-Fetch-Site first and reject cross-site and same-site on
mutating methods, with Origin as backup. Proxy destinations are a closed list
of registered internal addresses per instance or service, with no redirect to
another host and a daftar record for destination changes; platform service
URLs require https or a named local exception with a startup warning; ads
media gets a rate cap, cache and unguessable or signed names. No claim that a
panel fix is visible without rebuild from the reference source and live
binary and health proof.

## LAW-NATSACL-01, LAW-QUEUE-01 and LAW-SIGN-01 — Generated subject and ACL list, mandatory outbox and inbox, end of the shared secret on the panel path (amendment)

Subject, delivery-class and ACL lists for panel and baseprog services are
generated from the same shared source as the central graph; core is only for
statistics and heartbeat, and every mandatory effect rides JetStream with a
durable consumer, explicit ack, stable Nats-Msg-Id, MaxDeliver and a
replayable DLQ; no new subject is created outside the generated list.
Mandatory outbound events are written to an outbox table in the same data
transaction and relayed with FOR UPDATE SKIP LOCKED; mandatory inbound events
are stored in an inbox first and their effect is idempotent; returning to
direct publish needs a court verdict with the loss risk recorded. The panel
path joins per-instance identity and NKey and the shared HMAC secret is
removed from paneld, with a usage counter and a removal date reported until
then; identity signing keys carry kid and a public-key list with rotation
overlap so rotation needs no outage, and customer API tokens gain optional
expiry, per-service scope and a stale-token warning. The full owner queue
cycle (Dragonfly gateway, per-instance NATS identity, ads key registry,
support API, group A and B wiring) still starts only after both current
programs finish; this amendment prepares its lists and contracts without
starting that cycle early.

## LAW-TENANT-01 and LAW-WEBPROJ-06 — Complete RLS on platform tables and a customer-route ownership matrix (amendment)

Every one of the 64 dbmigrate tables is classified tenant, platform or
reference. Tenant tables carry instance_id first in a composite key, policies
with USING and WITH CHECK both, ENABLE and FORCE ROW LEVEL SECURITY, an
application role without BYPASSRLS and without table ownership, and composite
foreign keys carrying instance_id; platform tables carry a written reason and
a separate role, so silence never remains. The panel customer surface gets a
generated ownership matrix: every customer route with its guard, identity
source and answer for another tenant's bot, methodless proxy routes included
in the same coverage test so a new route cannot register unguarded, a boundary
test for the public-to-internal id translation exception, and a daftar record
with reason when an operator opens a customer panel, visible on the customer
page.

## LAW-MIGRATE-01, LAW-API-01 and LAW-CACHE-01 — Migration engine hardening, connection budget and keyset, end of direct Redis (amendment)

The existing checksum migration engine gains an advisory lock, default
lock_timeout and statement_timeout, concurrent-index and NOT VALID plus
VALIDATE patterns for busy tables with invalid-index cleanup, and a recorded
duration per migration; its tests cover empty database, re-run, two
concurrent runners, changed applied file and existing-database baseline. Hot
panel lists use keyset pagination with cursor and page cap; pools come from
one builder with mandatory MaxConns, statement_timeout and application_name
carrying service and instance; hot-path query plans are recorded on large
fake data before any new index. Every current direct Redis key in panel,
shared and baseprog is inventoried with data class, owner, TTL and size cap
(deletable cache, counter, quota and entitlement fail-closed), no new direct
key is created, and migration behind the cache gateway is prepared for the
owner queue cycle; the Dragonfly licence stays an owner question and the
technology stays on hold.

## LAW-OBS-01 and LAW-BACKUP-01 — Bounded concurrency, hot-path benchmarks, trace and RED metrics, readiness and restore drills; reliability synonyms (amendment)

Panel and baseprog share one kit pattern for bounded concurrency with a
limited queue and clear full behaviour, a deadline per request and per
periodic job, exponential backoff with jitter and attempt cap, panic guard in
workers and loops with a counter, shutdown context reaching running work, and
per-key ordering instead of a global lock. Hot paths carry fixed fake-data
benchmarks and fuzz on body decode, callback and untrusted input; the profile
endpoint is internal, operator authenticated and off by default, every
service writes its memory cap, and log.Fatal stays only at the entry point
before serving. Observability is one contract: structured slog with instance
and trace id across log, HTTP header and NATS, RED metrics with fixed route,
subject and op labels (never raw path or user id), latency histograms for
database, NATS and external services, and a hardened internal-only metrics
listener; the OpenTelemetry exporter stays a trial, and provider and cost cap
are owner questions. Runtime separates healthz liveness from readyz
dependencies with short timeouts, hysteresis and a degraded state for bus,
cache and demo, one fixed shutdown order, and periodic local drills killing
database and NATS mid-journey and restoring from backup onto an empty
database with row counts and sums equal to the source; recovery targets are
owner questions. The Persian reliability query reaches these laws, not only a
report.

## LAW-WEBPROJ-03 and LAW-TOKEN-01 — Revocable panel sessions and step-up authentication for money actions (amendment)

Panel sessions are revocable server-side: a per-user session version lives in
the panel-auth store and rides in the cookie, and logout, password change,
permission reduction and a close-all-sessions action bump the version so a
copied cookie dies at once. Idle cap and the absolute 12-hour cap both run
server-side, the cookie name takes the __Host- prefix with a transition read
of the old name, and kid joins the payload so the session secret rotates
without logging everyone out. Money actions and bot token swaps require fresh
authentication in a short window; non-positive ids are rejected in Telegram
auth and session read. Idle duration and the step-up window are owner
questions; the court invents no number.

## LAW-SERVER-05, LAW-WEBPROJ-08 and LAW-PRIVACY-01 — Deterministic web install, embedded dist proof, panel data inventory and browser-storage cleanup (amendment)

Web dependencies install deterministically in CI from the lockfile with
lifecycle scripts off except an allow list, audit and signature reports in
the cycle report (report first, then gate), and package manager, Node and Go
versions pinned in one place and named in the startup report. The embedded
dist hash and web source hash ride in the binary and startup report, the twin
web trees have an automated equality test, and the stale third tree gets a
sync or archive decision with README. The panel data inventory is generated
from real routes and pages (what data, where, until when, deletion how);
logout clears every panel sessionStorage and localStorage key, chat and
ticket drafts get a short life and a shared-device label, the sidebar cookie
takes Secure and SameSite, and CSV download, invoice view and internal-note
view write audit records. Retention periods, legal basis and whether internal
notes are shown to the customer are owner questions.

## LAW-DAFTAR-01, LAW-IDEMP-01 and LAW-FRAUD-01 — Audit before money, idempotency fingerprint on every panel money action, panel action caps (amendment)

The refund pattern binds every panel money, permission and token action: a
request line in audit before the action, a result line after, and no audit
means no action. Sensitive reads (invoice, ledger, CSV, internal note, ads
user reports) carry audit records from a closed list; records carry previous
and next values of allowed fields and a structured target id, never a secret,
and the append-only daftar connection with Head anchor is proven. Every panel
money action carries an idempotency key with a body fingerprint (action,
target, amount, currency, recipient, reason), and a mismatch is a clear error,
never the previous result; customer topup gains a key, asset and method allow
lists and an amount cap, charge decisions gain a key and mandatory reason,
and ads settlement release, cancellation and instant settle gain reason,
amount confirmation and key, with unknown results reconciled before any new
key. Durable rate caps cover bot creation, token swap, campaign creation and
charge, topup, extraction and Telegram getMe; operator money actions gain a
daily amount cap and second approval above a threshold, with step-up
authentication on top; sensitive reads and CSV gain rate caps. Caps and
thresholds are owner questions; mechanisms start report-only with counters,
then enforce.

## LAW-SUBSCRIPTION-01, LAW-WEBPROJ-04 and LAW-WEBPROJ-06 — PriceSet in the panel, end of sample prices on the real path, one console and bot truth, sale-opening order (amendment)

A versioned PriceSet with currency and effective date reaches panel catalog
and purchase; without it nothing is sold and no price is shown, never a
sample price. Mock products are not purchasable on the real path and mock
purchase answers only inside labelled demo; creator unavailable means the
catalog errors, never mock with a success response. Demo opens only with a
build flag or operator login, and the demo mark stays on every money page.
Plan controls stay labelled preview until the creator contract executes them,
and unexecuted auction and caps are never shown as live. Web money is integer
minor as a string end to end; float leaves money display and sums. The panel
sale-opening order is written: reference tree and rebuild and binary proof,
then PriceSet and plan-control contract, then session, audit and idempotency
P0s, then a full fake-data customer journey on a phone, and real sale only
after owner prices and legal decisions. Every customer web capability appears
with its matching bot in the one-truth matrix; extraction, support and Nil
carry a demo label or lose their button until a real backend exists. Real
prices, grace, proration, Stars vs TON, first market and first industry
template are owner questions.

## LAW-PRODUCT-01 and LAW-GROWTH-01 — First-value definition per bot and experiment validity gate (amendment)

Every bot (17 at approval) carries a generated first-value row from its own
law and graph capabilities: the first-value event, required steps before it,
exit reason per step and a report-only time-to-first-value cap; a fake-data
journey acceptance pack per group covers creation, mid-way cut, resume
without re-entry, first value, expiry and renewal; the absence of creator,
wallet and ads from the store catalog takes a named reason or they return.
Every growth experiment is pre-registered before it starts (hypothesis,
primary metric, minimum acceptable effect, required sample, fixed end date,
stop only for harm) and its report shows SRM and a confidence interval; until
the sample lands the result reads not yet known, never a winner. Referral
simulation runs on fake data behind this gate, and no real credit issues until
the owner sets amount, cap, expiry and market. No intermediary model and no
fake members are built.

## LAW-FE-SUPPORT-01 and LAW-PRIVACY-01 — Real ticket attachments, consistent help, versioned consent receipts and per-bot legal evidence packs (amendment)

Ticket attachments are real uploads with size cap, allowed-type list,
pathless file names, download only for the ticket owner and allowed support,
and deletion with the ticket under retention; the help and ticket entry sits
in one fixed shell place reachable in one step from every page, carrying page
context without free text and without secrets. Support and ticket graph
queries already rank LAW-FE-SUPPORT-01 first in both languages and are
proven, not rebuilt. Every bot carries a generated legal evidence pack:
terms, privacy, paysupport and refund versions, consent basis, next review
date and a complete, incomplete or expired status per item; user acceptance
writes a versioned consent receipt (which version, when, which bot, web or bot
surface) without free text; sale and price display stay closed until the pack
is complete, a real PriceSet exists and the owner decides the payment rail.
Attachment limits and retention, SLA and CSAT sampling, final legal texts,
jurisdiction and consent basis are owner questions.

## LAW-PANEL-01 and LAW-FE-STATE-01 — One form mutation contract, component behaviour contracts, mobile return and offline, print and wide tables (amendment)

Every form submission carries a stable idempotency key for that form, a
disabled and aria-busy submit while sending, timeout and abort, a server
error bound to its field, and success announced only from the server answer,
never from the click; money, bot-creation and ticket forms migrate first and
the rest in counted batches. Every ui component carries a contract row (base,
tokens, required states, keyboard and focus behaviour, RTL and 390px
behaviour, named exceptions), native confirm is replaced by the shared
dialog, and behaviour tests cover the risky components with keyboard, RTL and
light and dark; no wholesale Base UI migration is decided here. Mobile return
is one contract: theme-color and a light manifest without a heavy service
worker, a clear offline and slow-network state keeping tokenless drafts, and
timers sleeping while the page is hidden and refreshing once on return. Main
reports (subscription, ledger, ticket, campaign) print cleanly with header,
date and totals and no sidebar or buttons, English digits and correct
direction; wide tables carry a sticky key column, marked horizontal overflow,
complete caption and scope and a card state at narrow width.

## LAW-FE-I18N-01, LAW-DIGITS-01 and LAW-FE-A11Y-01 — One number and date format path, closed digits gate, accessible forms and sign-in (amendment)

Numbers, TON amounts, dates, durations and percents format only through one
path with fixed fa-IR-u-nu-latn and en locales and the unit after the number
in Persian; the digits check prints its scope and catches Persian digits
outside i18n files too, with a named owner exception per remaining line,
starting report-only with a counted baseline then hard rejection; text
outside i18n moves to the message catalog in counted batches, with Muse,
registry, storeCatalog and chatStore first. Every field carries a bound
label, hint and error through aria-describedby, error state through
aria-invalid with a text message (never colour alone), and focus to the first
error; sign-in and bot creation never re-ask known information and never block
paste, password managers or autofill; every main page carries one h1 and a
skip link, and target geometry, focus visibility and forced-colors are
measured on this contract with only new errors gating.

## LAW-FE-PERF-01 and LAW-BOTUI-01 — Local INP, LCP and CLS measurement before code splitting, web and bot deep-link contract (amendment)

Local measurement comes before any code splitting: PerformanceObserver for
LCP, CLS and INP events labelled by route and build without user text,
development and local report only; then per-group sizes for customer, admin,
Nil and charts are recorded and the bundle budget locks onto those numbers,
and splitting with content hash follows measurement, with a skeleton fallback
and a single-bundle build flag to return. Hidden timers sleep so they never
spoil INP. Every web-to-bot and bot-to-web deep link carries destination,
version, expiry and access level with no token or secret in the link; an
expired or forged link lands on today's safe page with a clear reason; stale
buttons and callbacks never re-run money or sensitive actions and route the
user to today's correct step; every bot answers /terms and /paysupport with a
versioned reply, and the parity matrix is generated from this contract.
Bundle and INP budgets and the target device and network are owner questions;
until answered, measurement is a local report and never a production gate.

## LAW-WEBHOOK-01, LAW-BOTUI-01 and LAW-FE-CARD-01 — Bot API 10.5 compatibility contract, one text and button budget scan, motion budget (amendment)

One kit compatibility contract on the capability matrix covers the BotFullInfo
shape from getMe with contract tests on a fake Telegram server, managed-bot
creation with getManagedBotToken and replaceManagedBotToken and the
managed_bot event, webhook registration with secret_token, exact
allowed_updates per bot and a written drop_pending_updates choice, and an
explicit unused-capability list with reasons so silence is never mistaken for
absence; no real token and no production call in tests, and the Bot API
watcher proposes each new version diff to this contract first. One text and
button budget scan covers both surfaces: panel button and card labels
untruncated in fa and en at 390px, amount-bearing confirmation for money and
destructive actions with no native confirm, Telegram buttons under the
callback budget with escaped user text, and golden text snapshots of the main
panel and Creator journeys side by side on the typed message catalog. Panel
motion moves from counting to a budget: every motion listed with duration,
path and calm equivalent, a written cap on duration and simultaneous motion in
the main journey, a bounded View Transition trial on one separate page change
against current motion, and any new motion without a calm equivalent red in
the same diff.

## LAW-TEST-01 and LAW-CI-01 — Design critique of all 166 pages, panel test pyramid, integrated harness, staged load, one CI with release evidence (amendment)

Design critique is layered over all 166 panel pages, every customer and money
page and a fixed admin sample, at 390, 768 and 1440 in light and dark and fa
and en, scored in writing for spacious cards, labels, focus, contrast and
empty, error and stale states, with visual and ARIA baselines built on the CI
platform and no baseline update without reading the diff; every page takes a
verdict with evidence or a fix with owner and order, none left undecided. The
test pyramid is written per section with share and runtime: current check
scripts first, component and api contract tests on fake data second, the main
phone journey third, and one skip ledger across all Go trees and the panel so
no skip lacks a reason and an owner; t.Parallel opens only on stateless tests
with race green. The integrated panel harness runs on a versioned fake API
with fake data: main customer and admin journeys, fast page switching with
request abort and stale-answer rejection, two simultaneous instances proving
no data or storage-key leak, labelled separate demo, and a browser-storage
key inventory with owner and reason per key. Load work is staged local smoke,
load and spike with a separate recovery window, large admin and customer
lists, simultaneous timers and page switching, and lab INP, LCP and CLS at
390px against pre-written thresholds as a local report only, never a
production claim or gate until the owner answers budget and target device;
hot-path Go benchmarks with benchstat precede any optimization. One CI on the
reference tree runs the Go module matrix with race, govulncheck, gofmt and vet
against a counted legacy baseline, the Node step with typecheck, every panel
check script and build, actions pinned to full SHA with version comments and
least-privilege permissions, one written Go version, and release evidence per
build with output digest, SBOM from the real output and build provenance
verified before any upgrade; the signing provider and its cost cap stay owner
questions, and evidence stays local without an external-signature claim until
answered.

## LAW-GRAPH-01, LAW-DIGITS-01 and LAW-NOSKIP-01 — Generated document counts, written digits exception, machine diff review, graph synonyms (amendment)

Document counts are generated from source (files, pages, bots, laws, graph
nodes) and hand-written documents keep only verdicts and reasons; the
Persian-digit exception for normalization character classes and the digits
guard itself is written with its file list and reason so a raw scan never
reports false debt; the known-limitations ledger is generated from each page
and bot law so document and law say one truth. Machine review runs on fresh
panel diffs: a new lint-disable only with reason, owner and review date;
console.log, native confirm, outline-none without a focus-visible replacement
and unsanitized inner HTML turn red; any escrow, commission or
customer-money-holding word in a fresh diff without a law reference and the
ads exception turns red; legacy debt is a counted baseline and only fresh debt
gates. Graph search reaches the governing law by the owner's own words in both
languages: session, consent, web panel, cycle 7 and load test concepts are
wired to their laws in this cycle and proven by Persian and English queries
after rebuild; the bare load word alone stays ambiguous and is not wired, the
full load-test phrase is.

## LAW-NOSKIP-01 and LAW-TEST-01 — Owner inspector law: independent inspection and approval gate after every applied part (amendment)

Owner inspector law 2026-12-31 03:19 Asia/Tehran, recorded by court cycle 7
and binding on the central graph, every cycle, the cycles 1 to 7 rework and
all other work. After each applied part, the court sends one inspector with
10 to 15 programmer, penetration-testing and security specialists. They check
the whole project, not only the changed files: tests carry no defect, the
database carries no problem, every external connection carries no problem,
and the programmers confirm the code is optimal and written to a good
standard. If code changes or heavy duplication are needed, the programmers
state them and the court returns that part to the executing team. The loop
repeats until the inspectors give their approval to the court; only after
that approval may work move to the next part. No part is finished, and no
cycle report is final, without the inspector approval for that part or a real
blocker reported with clear options (real owner decision, licence, real
price, production or real money).

## Detail Files

- `LAWS-COURT-CYCLE7_BACKEND-DETAIL.md` — approval votes, evidence as found,
  proving test and related laws for the backend, security and money
  amendments above (one Go line through the PriceSet sale-opening order).
  Open when implementing or auditing one of those, or checking whether its
  finding has closed.
- `LAWS-COURT-CYCLE7_PRODUCT-FRONTEND-DETAIL.md` — approval votes, evidence,
  proving test and related laws for the product, panel, bot-UI, test/CI,
  graph and inspector amendments. Open when implementing or auditing one of
  those.
- `LAWS-COURT-CYCLE7_REGISTRY.md` — exact cycle-7 registry entries with
  status, laws and keywords, the review scope, the full owner-decision list,
  and the healthy parts not to rebuild. Open for a registry entry or an owner
  question.
