# Detail: graph, agent registration, daftar, reference tree, backup

Detail for `LAWS.md`. Open before graph, agent/server, registry,
reference-tree or backup work, and when the history behind
LAW-NOSKIP-01 matters. Standing rules are in `LAWS.md`; full agent
law is in `LAWS-AGENT.md`. Cycle amendments in
`LAWS-COURT-CYCLE*.md` may supersede a correction order below.

## LAW-NOSKIP-01 — why, and the fix it produced

Why (the failure this law answers): token change
(`SubjInstanceToken/Set`), domains (`SubjDomain*`), and moving a
single bot into a package existed in web/backend, but the Creator
bot had no buttons for them. Reasons found in source: (1) token
change was deliberately panel-only; contract comment in
`platform-contracts/creator/v1/token.go` and ACL in
`platform-nats/roles.go` kept both subjects out of the chat role
because a pasted token stays in chat history; (2) domain subjects
were likewise console-only in the ACL ("without the domain
writes"); (3) single-to-package move had no contract/API/store path
at all. The 2026-12-30 court saw all 3 and only wrote them as "Web
only" gaps; nobody applied them. That is the cursorily skipped work
this law forbids.

Fix applied 2026-12-31: Creator bot gains token change (token
message deleted first, sealed, one-time confirm, same handling as a
manual-token purchase), domain list/add/verify/main/remove, and
move-single-bot-to-package; ACL grants the chat role exactly those
customer subjects; contract comment corrected. Evidence in the
2026-12-31 report.

Source, owner 2026-12-31: «قبل از کار تمام وب و سورس‌ها خوانده شود
و هیچ چیز سرسری رد نشود؛ تفاوت وب/ربات باید همان‌جا اعمال شود نه
فقط ثبت gap.»

## LAW-GRAPH-01 — mechanics

Owner instruction 2026-12-30: «یک گراف مرکزی بساز که همه skillها و
قوانین داخلش باشد و برای هر پروژه لازم نباشد دوباره این‌ها را
اضافه کنیم؛ هر پروژه اول گراف مرکزی را می‌خواند.» Exceptions:
none. Skills outside the platform (named in the graph check as out
of scope) stay listed in the graph with that reason, so nothing is
silently missing.

Where it lives: `GRAPH.json`, `GRAPH.md`, `GRAPH.manual.json`,
`graph_build.py`, and `graph-app/` (`app.py`, `index.html`,
`test_graph_app.py`, `README.md`) in
`~/workspace/custom-skills/platform_laws/`.

Adding a skill or a law means adding it in its central home
(`~/workspace/custom-skills/`, `~/workspace/your_files/platform-skills/`,
or a `LAWS*.md` file here), then running `python3 graph_build.py`
to rebuild the graph and `python3 graph_build.py --check` to prove
consistency. The check reports a law with no skill, a skill with no
law, a law without a section, a dangling edge, a stale graph, and,
by auditing both skill homes on disk, any skill source not in the
graph (web-design, bot, backend, web, and court skills alike:
frontend/backend/bot/text-button juries and the chief law court are
graph courts, never left outside). An inconsistency is corrected in
the same work, never left as a gap (LAW-NOSKIP-01).

The graph runs as a program (owner, 2026-12-30): `graph-app/` beside
`LAWS.md` is the local web/CLI app over the central graph:
`cd ~/workspace/custom-skills/platform_laws/graph-app && python3
app.py --port 8765`, then http://127.0.0.1:8765. It searches all
nodes; shows the graph (selected node + neighbours) and the full law
list; edits a law/section title; adds a law (a law without a section
is rejected), a section, a bot, or a web node; adds and removes
law-section edges (removing a law's last section is rejected);
connects a law to a bot or web (`law_bot` / `law_web`,
create-and-link in one step or link an existing node) and removes
that link; and references a law to a place/file/URL
(`law_reference` node + edge). Validation reports every law without
a section and rejects an edge to a nonexistent node, a duplicate
edge, and a wrong-typed edge. Every change saves to `GRAPH.json`
and rebuilds `GRAPH.md` in the same step; manual changes are also
recorded as ops in `GRAPH.manual.json`, which `graph_build.py`
replays on every rebuild, so rebuilding the graph never erases a
manual edit, link, or reference.

Test/evidence as recorded: `graph_build.py --check` (including the
skill-source audit of both homes) and `--self-test` pass locally
(see `GRAPH.md` counts); `graph-app` tests
(`python3 -m unittest test_graph_app`, 11 tests: search, edit,
add/remove law-section, link bot/web, reference, validation
rejections, save/load round-trip with manual-op replay onto a fresh
base, skill audit, HTTP page + API) pass locally, and the server was
started briefly and its page/API answers checked, then closed.
Local only, no push.

Graph correction 2026-12-31 (uploader court): every bot is a
`bot:<slug>` node (17 bots as recorded; see the count warning in
`LAWS-DETAIL-PERBOT-REGISTRY.md`), every bot law is a separate node
(119 as recorded: 98 admitted product + 21 draft platform) with a
`law_bot` edge, governing-law and related-bot edges, subjects,
capabilities, events, correction orders and panel pages as
searchable fields. Ranges expand in the builder; `--check` errors on
an unexpanded range, an admitted law still referenced, a bad/numeric
title, a bot without a node, a bot law without `law_bot`, and a
money bot without the payments skill. Search is Persian/conceptual:
normalization (ي/ك, ZWNJ, digits), word-boundary tokens, AND terms,
fa/en synonyms, ranked; source paths are not searched (no
`your_files`/`member` in `remembered` noise).

Graph clarification, autonomous-run court 2026-12-30: the owner's
Persian search for a platform capability must reach its governing
law; correction orders C-* are searchable keywords. Graph defects
found by query (پکیج، درصد پیشرفت، استخراج، خزانه، جستجو،
داشبورد، انگلیسی، پورت، سلامت، راز مشترک، پشتیبان گیری, panel
dist, sidebar, tablet, dark, popup, truncation, نمایشی، کنسول all
0 results) are corrected in graph_build.py CONCEPTS and re-proven by
the same queries in the same work.

## LAW-AGENT-REG-01 — fixes, mistakes, court

Approved by the court, owner order 2026-12-30. Full text, evidence,
fixes and court: `LAWS-AGENT.md`. Source: owner, 2026-12-30; real
source in `platform-local-stack/src` (agentmanager, creator, edge,
platform-contracts, platform-nats), read in full for this law.
Creator bot has no registration surface (operator-only, stated
decision).

Fixed on the spot 2026-12-30: strict digest allowlist, non-root
user, network refusals + no bridge fallback, wildcard server id
refused, positive CPU/pids caps, allowlist file under ENV_DIR,
audit accept + refuse, one-time edge join, native dev gate; tests
green (agentmanager race suite, contracts, fleet/agentclient,
platform-nats). Details in `LAWS-AGENT.md`.

Mistakes to correct (P0 first, not gaps): 1 server self-registration
by shared-subject heartbeat, no token; 2 unsigned commands, static
HMAC key, master secret on agents; 3 shared product NKey/role, no
per-instance identity; 4 shared edge role, join without expiring
token; 5 install fetch (`curl | sh`) and mutable image tags in
production compose; 6 audit not durable/complete; 7 contract digest
validation looser than admission; 8 agentd runs as root (narrow
caps; exception or non-root owed). Court: chief/backend/frontend/
bot judges approve, jury 11-1, dissent recorded in `LAWS-AGENT.md`.

## LAW-DAFTAR-01 — implementation, tests, limits, court

Approved, court 2026-12-31. Owner order 2026-12-31: build a
registry office (دفترخانه); SQL not required, any storage. The
standing rule, why and exceptions are LAW-DAFTAR-01 in `LAWS.md`.

How the parts work together: shared Go package `shared/pkg/daftar`
(stdlib only, no SQL) is the one implementation every service/bot
imports: `Open`, `Append(actor, action, subject, detail)`,
`Query(Filter)`, `Verify()`, `Head()`; `Delete`/`Update` exist only
to refuse with `ErrImmutable`. Storage: append-only JSON-lines file,
0600, dir 0700, O_APPEND + fsync per record + dir fsync on creation,
flock single-writer, whole chain verified on every Open (tampered
file refuses to open). Existing per-service audit tables (creator
panel audit migration 0034, ads audit log, apimanager/botmanager
AuditLog) stay as their local views but are not a second truth:
their writers must also report to the daftar (correction order
below). Where it lives: `src/shared/pkg/daftar/daftar.go` +
`daftar_test.go` in platform-local-stack (local, no push). Import
path `github.com/mrjvadi/creatorbot/shared/pkg/daftar`. Source:
owner instruction 2026-12-31; existing audit sources read in full
before building (creator/internal/store/access.go,
ads/internal/store/publishers.go AuditRow, apimanager handler
auditAdminAction, botmanager core AuditLog), all per-service SQL,
none hash-chained, none shared; daftar is built once in shared
instead of a duplicate per service.

Test/evidence: `go vet` clean; `go test -race -count=1
./pkg/daftar/` PASS (9 tests): sequential append + chain + query;
edited previous record detected (TamperError seq 1, Open refuses);
deleted middle record detected; restart keeps data and chain
continues from same head; Delete/Update refused; secret-shaped
detail and empty actor refused and not stored; 10x20 concurrent
appends = 200 records, unique seq, chain verifies; second writer
refused (ErrLocked); torn tail recovered and reported (Recovered),
complete records kept.

Mistakes to correct (no gaps; correction orders with proof owed):
(1) C-DAFTAR-WIRE: wire every existing writer to report to the
daftar (creator access/support, ads settle/publish, apimanager,
botmanager, wallet/botpay debits, edge node add/remove, panel
operator actions, Nil ops) and add the panel + Creator-bot
read/search surface over the same registry; proof = each writer's
test shows a daftar record, panel/bot show the same record.
(2) C-DAFTAR-ANCHOR: scheduled Head() anchoring outside the file
(owner-visible), alarm on backwards head. (3) C-DAFTAR-SVC: when
services run as separate processes/hosts, one daftar writer service
owns the file and others report over NATS (LAW-TENANT-01, bus
contracts); the package API does not change. Until wired, green
local tests never mean the platform already reports.

Court 2026-12-31: chief judge admitted (no conflict with
LAW-MONEY-01/PAY-01, the registry records money actions, never
moves money; TENANT-01 subject-scoped reads; DIGITS-01; SYNC-01 one
registry; not a duplicate of per-service SQL audits). Backend judge:
append-only file + fsync + flock + chain-verify on open is sound;
single-writer limit explicit, NATS writer service is the correction
order. Frontend judge: read/search surface owed on panel and
Creator bot together (C-DAFTAR-WIRE); LAW-PANEL-01 when built. Bot
judge: bots report through the same package; no bot-local registry
fork. Customer: understandable, "everything is written in the دفتر,
nothing is erased." Tester: every clause has a failing-first test.
Defensive hacker: edit/delete/reorder detected; secret shapes
refused; tail truncation closed only by Head() anchoring
(C-DAFTAR-ANCHOR), dissent recorded until anchoring is live.
Programmer: stdlib only, no new dependency. Jury 12: admit +
correction orders 11-1. Dissent: anchoring should land with the
first wiring, not after.

## LAW-RUN-01 — why, mistakes, evidence

Approved, court 2026-12-30 (autonomous run court plan). Why: all 3
audits of 2026-12-30 hit divergent copies and stale daemons (daemons
from 18:43, source to 20:58; paneld serving a stub; dist older than
src; product-bot copies differing in 9 to 16 files), so no
cross-side claim could be judged. LAW-WEBPROJ-01/08 bind only the
web; this law binds every section. Source: court verdict 2026-12-30
over the 3 audit reports in autonomous-platform-run; LAW-NOSKIP-01,
LAW-SYNC-01.

Mistakes to correct: panel reference tree decision and sync/archive
of the other two trees, paneld embeds the real dist; one source per
product bot, archive creatorbot-products-src and new-products-build
copies; rebuild/restart all daemons and bots together and prove the
running binary; one port registry; name or stop the second
Dragonfly. Test/evidence: process list with binary time/hash vs
source time, health 200 per service, diff of copies = 0 or archived
README.

## LAW-BACKUP-01 — why and mistakes

Approved, court 2026-12-30 (autonomous run court plan). Why: 12 of
14 product bots had no backup at all and only vpn/uploader had
partial rules (LAW-BOT-VPN-06, C-UPBACKUP); no law required it for
all. Backup before the first customer is cheap; after real data,
dear. Source: court verdict 2026-12-30 over
audit-14-bots-uploader-fa.md. Mistakes to correct: build
backup/restore for the 12 bots without it, complete C-UPBACKUP, fix
guardian backup test pointing at a missing script; proof = restore
drill on an empty store per bot. Exceptions: none; anonymous-chat
module data backs up with its host.

## LAW-BACKUP-02 — where it lives, tests, mistakes

Approved, owner order 2026-12-31. Why: owner, a customer who
forgets renewal must not lose everything; on re-charge the backup
comes back automatically. Source: owner instruction 2026-12-31;
LAW-BACKUP-01, LAW-TENANT-01, LAW-BOTADMIN-01. Exceptions: none.

Where it lives: `kit/expirybackup` (shared engine + contract +
tests); uploader adapter over its existing complete backup/restore
(users, wallet balances, ledger, subscriptions); vpn adapter over
its existing export; guardian/member/promo contract adapters
(snapshot seam declared, store export still to build, stated, not
silent). Telegram delivery is the shared contract
`kit/expirybackup` TelegramBackup (Deliver/RestoreFile), one file
for all bots and platform; uploader wired over its complete
snapshot/restore seam, other bots supply their seam.

Test/evidence: kit/expirybackup tests: expiry backup verified
before stop, renewal restore, double renewal no double money,
corrupt backup refused, cross-instance refused, backup failure
refuses stop. Results recorded in expiry-backup-restore-fa.md.

Mistakes to correct: guardian/member/promo store-level snapshot
export; production backup storage service and daftar wiring; owner
retention/storage-cost decision.

## Related files

- `LAWS.md` — standing laws for graph, agent registration, daftar, reference tree and backup.
- `LAWS-AGENT.md` — hard agent registration in full.
- `GRAPH.md`, `GRAPH.json` — central graph (LAW-GRAPH-01).

