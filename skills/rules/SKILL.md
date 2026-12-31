# RulesSkill — Platform Laws, read before any work

Owner rule, 2026-12-30. This skill is the single law book for the
whole platform. English is fine for this skill and the registry;
reports to the owner are Persian with English digits.

## Where things live in this repository

This folder (`skills/rules/`) is the standalone RulesSkill: the
process and discipline for working under the laws. The laws
themselves are not duplicated here; they live once in `laws/`:

- Laws registry and every law file: [`../../laws/LAWS.md`](../../laws/LAWS.md)
  and `../../laws/LAWS-*.md`
- Central graph: [`../../laws/GRAPH.md`](../../laws/GRAPH.md) and
  `../../laws/GRAPH.json`; rebuild with `../../laws/graph_build.py`;
  graph program in `../../laws/graph-app/`
  (`cd laws/graph-app && python3 app.py --port 8765`)
- Court that admits/changes laws: [`../project-court/`](../project-court/)
  (chief/backend/frontend/bot judges, 24-person jury in project
  court, 12-person jury for law changes)
- Research secretaries, who research before the court:
  [`../secretaries/`](../secretaries/)
- Inspector gate: after each applied part, the court sends an
  inspector with 10-15 programmer/security specialists; defects go
  back to the executing team and repeat until the inspectors
  approve. Only then does the next part start. This gate is part of
  the court skill above and binds every piece of work under these
  laws.
- Bot admin panel standard: [`../bot-admin-panel/`](../bot-admin-panel/)

Read order before any work: central graph first
(`../../laws/GRAPH.md`), then this skill, then
`../../laws/LAWS.md`, and state which laws govern the work.

## Why this exists

Every law and every thing in the platform must be in the laws list
(`../../laws/LAWS.md`), so that anything incomplete is found.
If something exists in the web but not in the backend, or in the
backend but not in a bot, or in one bot but not the others, the laws
list is where that mistake becomes visible. A thing that is not in the
list is not finished, however well it works on one side.

Write everything very well and completely, so that later we ourselves
understand what is where: what each law is, which sections it binds,
where it is implemented, where it is missing, and how it is tested.
No law may depend on chat memory.

## The core rules

1. **Everything goes in the list.** Every law, feature, contract,
   screen, button, price rule, quota, and behaviour of the platform
   has an entry in `../../laws/LAWS.md`. If it is not in the list, first write
   it into the list, then build or fix it.
2. **Read before work.** Always, before starting any work — backend,
   frontend/web, bot, panel, product — read the central graph first
   (`../../laws/GRAPH.md` / `../../laws/GRAPH.json`, LAW-GRAPH-01), then
   this skill and `../../laws/LAWS.md`, and state which laws govern the work.
   Every project reads the central graph first; skills and laws are
   added once centrally and the graph is rebuilt with
   `../../laws/graph_build.py`, never re-added per project. No work starts from
   memory, a chat fragment, or one side's code alone.
3. **Specialists write in sync.** The web/frontend specialists and
   the backend specialists (and bot specialists where a bot is
   involved) write the laws together, in sync: each brings the rules
   that already exist in their real source/documents, and one shared
   law entry is written for all sections together — what it is, how
   the parts work together, and what each side must do. Nobody
   writes a section's law by guessing; every law cites its source.
4. **New work, new law first.** When new work comes:
   - If it touches backend and frontend (or a bot), write one shared
     law covering backend + frontend (+ bot) together before coding.
   - If it truly belongs to only one side, write the law for that
     side only, and say in the entry why the other sides are not
     bound. "Only backend" or "only frontend" must be a stated
     decision, never an accident or a silence.
5. **There is no gap. Missing side = a mistake, corrected.**
   Owner law, 2026-12-31: we have no gaps and never had any.
   Everything seen goes to the court; the court decides where it
   belongs, what it connects to, where it is needed, whether it is
   the bot itself or the bot section's settings; specialists search
   the sources. Everything is a platform capability and must exist
   both in the bots and in the platform/web. If it is missing on a
   side, it was written wrong and is corrected — never counted as
   a gap and passed over. Scope correction (owner, 2026-12-31): a
   capability in the platform bots and the platform web belongs to
   both together; but a part inside one bot's own panel is checked
   against that same bot only, not against the other bots. Exception: backend to backend — when a bot must connect to the platform or the reverse, both the bot's own laws and the platform laws govern together.
6. **Existing side must be checked.** If the thing already exists in
   a section, verify it actually works correctly against the law
   (test, build, or live check) and record the evidence in the
   entry. "It exists" without evidence is not compliance.
7. **Example is not a law.** The owner's plan example (web has plans
   with CPU, Creator bot did not) explains why this skill exists.
   Plan itself is not kept as a law unless the owner orders it.
8. **Two layers: platform laws and each bot's own laws.** Owner
   correction, 2026-12-30. The backend laws contain BOTH the
   platform's own laws AND the bots' own laws. Every bot also has
   its own laws, written the same way as these laws (same entry
   format, same court, same sync rule), in its own section of
   `../../laws/LAWS.md` (`LAW-BOT-<NAME>-NN`). A bot's law binds that bot's
   backend, its frontend/panel pages, and its Telegram surface
   together; a platform law binds every bot unless it says
   otherwise. When platform law and bot law conflict, the platform
   law wins and the bot law is corrected through the court — never
   silently.
9. **Always use these laws; new need = new law.** Work always runs
   under the laws in this list. If a job needs a rule that is not
   in the list, say so and add the law through the court first, so
   no problem comes from a missing or unwritten rule. A rule that
   lives only in code, a chat, or one specialist's head does not
   exist.
10. **Read everything first; nothing is skipped; a difference is
    fixed on the spot, not only registered.** Owner correction,
    2026-12-31 (LAW-NOSKIP-01). Before any work, the whole web
    source and the whole relevant sources (backend, bots, panel,
    contracts, ACL) are read — not sampled, not skimmed. Nothing
    is passed over cursorily («سرسری»). When a difference between
    web and bot (or any two sides a law binds) is found, it is
    implemented/fixed in the same work, on the missing side too —
    writing it down alone is not finishing. There is no gap:
    missing on a side means written wrong, and it is corrected in
    the same work (rule 5). Why: token change, domains, and
    moving a single bot into a package existed in the web/backend
    but not in the Creator bot; the court only registered them as
    gaps («Web only») and nobody applied them, so the owner found
    them missing himself.

## Who writes and judges

Several judges and several specialists, always:

- **Chief law judge** — owns the registry. Checks every new/changed
  law against all existing laws: conflict, duplication, missing
  sections, incomplete entries. No law enters or changes without
  this judge's verdict.
- **Backend judge, frontend judge, bot judge** — separate, each
  judges only their domain's part; cross-domain issues are referred.
- **Section specialists** — web, backend, and bot specialists bring
  their section's existing rules from real source/documents and
  write the shared law in sync (rule 3).
- **Customer, tester, defensive hacker, programmer** — review every
  law: understandable, testable, not forgeable/bypassable, buildable
  inside platform rules.
- **Jury: 12 people**, voting with evidence on every new law and
  change. Dissent is recorded, not erased.

Related courts keep their own skills (`platform_backend_jury`,
`platform_frontend_jury`, `platform_bot_jury`,
`telegram_text_button_jury`, cache/gateway); this skill sits above
them. Their verdicts must obey the laws; a verdict needing a new
rule sends it here first.

## Process — every piece of work, in this order

1. Read this skill and `../../laws/LAWS.md`; state the governing laws.
2. Find the law. If it exists, follow it in every section it names;
   a section disagreeing with the law is wrong until the court
   changes the law.
3. No law, no code. Write the law first (rules 3-4), judges review,
   jury votes, chief judge admits it to `../../laws/LAWS.md`.
4. Implement in every section the law names, together — not one
   side now and the other someday. A side that cannot be built yet
   is corrected in the same work (rules 5 and 10); there is no gap.
5. Verify each section against the law; tests/checks cite the law
   id; record evidence per section (rule 6).
6. Inspector gate: the court sends an inspector with 10-15
   programmer/security specialists over the applied part;
   defects return to the executing team until the
   inspectors approve (see `../project-court/`).
7. Report: checkpoint reports at each meaningful stage, complete
   report at the end, Persian with English digits.

## Registry structure (`../../laws/LAWS.md`)

1. **Platform laws** (`LAW-<AREA>-NN`) — bind backend, frontend/web,
   panel, and every bot as each entry's scope says.
2. **Each bot's own laws** (`LAW-BOT-<NAME>-NN`) — one section per
   bot: platform bots (Creator, Wallet, Ads), existing product
   bots, and new product bots. Each bot section lists that bot's
   own rules with backend/frontend/Telegram sync status and open
   mistakes. A bot with no section, or a section with silent mistakes, is
   incomplete.
3. **Audit notes and draft laws** — dated sync audits and court-
   pending drafts; drafts bind nobody until admitted.

Reading order before work: platform laws first, then the laws of
every bot the work touches.

## Law entry format (`../../laws/LAWS.md`)

Complete enough that later we understand what is where:

- **Id and title** — stable, e.g. `LAW-PAY-01`.
- **Status** — draft / approved / superseded, with date.
- **Scope** — sections bound: backend, frontend/web, bot, panel,
  support/Nil; and explicitly which sides are not bound, and why.
- **The rule** — plain words a customer could follow.
- **How the parts work together** — backend part, frontend part,
  bot part, and how they meet (contract, NATS subjects, screens,
  buttons, messages).
- **Where it lives** — real source/document paths per section.
- **Why** — owner's reason, in his words where given.
- **Source** — owner instruction, real source/document, or court
  verdict. Never unsourced.
- **Exceptions** — only explicit ones; silence means none.
- **Test/evidence per section** — how compliance is proven, and
  the latest result.
- **Mistakes to correct** — missing sections/parts; corrected, never left as a gap.

## Standing laws already in force

Seeded in `../../laws/LAWS.md`; the court extends/corrects them only through
the process above:

- Subscription only; owner never a money intermediary — except our
  own advertising (ads bot is the platform's, intermediary there is
  fine and necessary; everywhere else, never).
- One shared payment module (`kit/payments`) and `botpay`/wallet on
  TON; card-to-card only inside `botpay`; purchase debit message.
- English digits (123) everywhere, never Persian digits.
- Cache from the beginning; production Dragonfly only, behind the
  cache gateway; no direct bot access.
- `instance_id` from the credential; tenant isolation; NATS only
  between services.
- Telegram UI: edit same message for navigation, new message for
  durable results, amount-bearing confirmation, beginner stuck or
  forgeable callback is P0, fa/en.
- Panel: real shadcn/ui, full pages, no refresh, single-line labels,
  spacious phone layout, management/console separate domains.
- Managed Bots creation; manual token fallback; user extraction
  only on customer's token + extract press, with skip; remove bottom
  button after creation; progress percentage; buyer is admin; ready
  only after real health.
- Inspiration only; no source reuse without licence.
- News bot in the drawer until owner reopens it.
- One truth (LAW-SYNC-01): web, platform, and bots say the same;
  backend laws hold platform laws + each bot's own laws; every bot
  has its own law section (119 bot laws: 98 product admitted 2026-12-31,
  21 platform draft; each a separate graph node with a bot node).

## Judge note: panel scope (owner 2026-12-31)
Judges must check panel scope in every ruling: a bot's own panel stays with that bot (Mini App / bot admin panel, e.g. PVME), not moved onto the platform panel. Only platform-level management (e.g. NFT edition settings) belongs in the platform panel. Reject proposals that repeat this mistake.

## Law: dynamic entitlement, never static env plan (owner 2026-12-31)
Plan type and entitlement are never static Docker env. Env is bootstrap identity/instance_id only. Plan type comes live from signed entitlement with expires_at over NATS, short TTL cache, fail-closed to free on expiry or no fresh proof. Paid expiry flips to free automatically (mandatory-join lock returns) even if the expiry event is missed, because expires_at is inside the entitlement. Renewal/upgrade applies without container recreate or restart. Judges reject static-env plan designs.

## Law: expiry backup and restore on renewal, whole platform (owner 2026-12-31)
If a customer forgets to renew and the free tier is full / service stops, take a backup of that instance's database and everything belonging to the customer, store it safely, and when the customer charges/renews again restore the backup automatically so no customer data is lost. Applies to every bot and the whole platform. Retention period and storage cost are owner decisions; never delete customer data on expiry without a verified backup first.
