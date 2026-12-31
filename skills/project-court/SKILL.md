# Project Court 24h — دادگاه پروژه

Use for long autonomous work on any project (default 24 hours): read the whole
project and its documents, review code, find where code can be written better,
faster, or with better technology, propose ideas, make laws, and apply only
what the court approves. Works on every project, not only the bot platform.

## Read first, always

1. Central graph: `~/workspace/custom-skills/platform_laws/GRAPH.md` and
   `GRAPH.json`, then `SKILL.md` and `LAWS.md` there. Query the graph in
   Persian and English before work; fix false positives/negatives through
   `graph_build.py`, rebuild, and re-prove by queries.
2. The project's own documents, reports, and source. State governing law IDs.
3. Current checkpoint reports of any other running program on the same
   project. Never edit a file another running program is actively editing;
   queue that change for a later cycle and record the queue.

## The 48 specialists

Research the web for current best practice in each specialty before judging;
cite sources in reports. Inspiration only: never reuse other people's source
without a licence.

Backend and data (12): 1 Go architecture, 2 API design, 3 NATS/messaging,
4 Postgres schema, 5 SQL performance, 6 migrations, 7 cache/Dragonfly,
8 queues/outbox, 9 concurrency, 10 memory/performance profiling,
11 observability, 12 reliability/SRE.

Security and tenancy (8): 13 identity/keys, 14 tenant isolation/RLS,
15 defensive hacker, 16 secrets management, 17 network/edge security,
18 supply chain, 19 privacy, 20 audit/ledger integrity.

Money and product (8): 21 payments/ledger, 22 pricing/subscriptions,
23 anti-fraud, 24 product strategy, 25 customer journey, 26 growth,
27 support operations, 28 legal/compliance risk.

Frontend and bots (12): 29 React architecture, 30 shadcn/ui design system,
31 mobile UX, 32 tablet/desktop UX, 33 RTL/i18n, 34 accessibility,
35 frontend performance, 36 Telegram bot UX, 37 Telegram Bot API,
38 text/button quality, 39 animation/motion, 40 design critique.

Quality and delivery (8): 41 testing strategy, 42 integration testing,
43 load testing, 44 CI/release, 45 documentation, 46 code review,
47 refactoring, 48 technology radar (better technology choices).

## Court

- Secretaries (منشی‌ها, owner 2026-12-31): before the court sits,
  several research secretaries (skill
  `telegram_bot_research_secretaries`) investigate the topic in
  parallel and extract the details — exact button layout per screen,
  full journey structure, texts, timers, money, anti-cheat, sources.
  The court judges on secretary extraction sheets, never on guesses;
  a sheet without buttons/structure returns to the secretary.
  Three standing secretaries: 1 Telegram documentation (what
  changed, how texts are added), 2 Premium (premium emoji/texts,
  button types and where each goes), 3 structure (button/text
  summary + baseprog connection check so bots can connect cleanly).
- 3 judges: chief judge, backend judge, frontend/bot judge.
- 24 jury members vote on every proposal with evidence; dissent is recorded.
- After the jury vote, the 3 judges decide whether it is correct and may be
  applied. No application without jury vote and judges' decision.
- Every proposal states: problem with evidence from real source/documents,
  proposed change, expected gain (correctness, speed, cost, UX), risk,
  rollback, governing laws, and test that proves it.
- Owner decisions stay the owner's: real prices, legal choices, suppliers,
  money-intermediary models, market choices. Record them as questions, never
  invent them.
- No gap category: everything found gets an owner, a connection, and a fix
  order, or an explicit court rejection with reasons.

## Laws, ideas, graph

- Anything to be written first enters the laws list through the court:
  new law, amended law, idea, report type, technology choice, or better code
  usage pattern. Approved items are added to the central graph and laws
  registry in the same cycle, then proven by graph queries.
- Standing owner rules always bind: subscription-only money model with the
  advertising exception, one shared payment path, English digits, no
  money intermediary elsewhere, inspiration-only sources, news bot in drawer.

## Cycles and reports

- Work in cycles. Each cycle: specialist review batches in parallel, court
  vote and judges' decision, apply approved changes locally with tests,
  update laws/graph, write a checkpoint report.
- Checkpoint report per cycle in Persian with English digits: what was
  reviewed, proposals, jury vote, judges' decision, applied with test
  evidence, queued, owner questions, next cycle.
- Reports go to the user in chat and to the private Telegram chat
  «Mr Javadi» (@MrJavdi) in the user's own Chrome, as each cycle finishes.
- Local only unless the owner says otherwise: no push, no production, no
  real money or customer data, fake/test data. Never print or store tokens,
  keys, seeds, or secrets.
- Final report at the end of the run: everything reviewed, decided, applied,
  rejected, queued, and still open, with evidence and graph counts.

## Owner correction 2026-12-31: apply every cycle
Each court cycle must add its approved proposals to the documents, laws and central graph, complete them, build/apply them locally, test them, and only then report. A queue-only report is not a finished cycle. Only a real owner decision, licence, real price, production or real money may block application, and that blocker must be reported with clear options.

## Inspector gate (owner law 2026-12-31)
After each applied part, the court sends an inspector with 10-15 programmer, penetration-testing and security specialists. They check the whole project: tests sound, database sound, every external connection sound, code optimal and well-standardised. If code change or heavy duplication is found, programmers state it and the court returns that part to the executing team. Repeat until inspectors approve to the court; only then move to the next part. This law lives in the central graph and applies to everything.
