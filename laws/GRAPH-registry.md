# فناوری‌ها، ایده‌ها و نوع‌های گزارش — جزئیات گراف مرکزی

جدول 50 فناوری، 20 ایده و 58 نوع گزارش گراف مرکزی به تاریخ 2026-12-31
(451 گره، 4225 یال)، هر کدام با وضعیت و قانون‌های حاکمش. عنوان دو گزارش
`bot-journey-parity` و `compliance-checklist-17-bots` هنوز 17 ربات
می‌گوید؛ شمار درست ربات‌ها 18 است. بعد از بازسازی گراف با
`graph_build.py`، این جدول را با `GRAPH.json` تازه بسنج. نمایه‌ی کوتاه
گراف در `GRAPH.md` کنار همین فایل است.

## فناوری‌ها

| شناسه | عنوان | وضعیت | قانون‌ها |
|---|---|---|---|
| axe-core | axe-core accessibility gate | trial | LAW-FE-A11Y-01 |
| base-ui-vs-radix | Panel component base Base UI or Radix, owner confirms | hold | LAW-PANEL-01, LAW-RUN-01 |
| bot-api-radar | Machine-readable Bot API radar with owner and review date per entry trial | trial | LAW-BOTUI-01, LAW-CI-01, LAW-GRAPH-01 |
| cache-gateway | Cache gateway as the only cache path | adopt | LAW-CACHE-01, LAW-TENANT-01 |
| container-query | Container query trial for cards in narrow columns beside the breakpoint law | trial | LAW-FE-A11Y-01, LAW-FE-CARD-01, LAW-PANEL-01 |
| core-web-vitals | Core Web Vitals budget LCP, INP, CLS | adopt | LAW-FE-PERF-01 |
| deadcode-u1000 | deadcode and U1000 unused code scan with import boundary rules | trial | LAW-LEGACY-01, LAW-RUN-01, LAW-TEST-01 |
| dragonfly | Dragonfly cache, licence question open | hold | LAW-CACHE-01 |
| envelope-encryption | Envelope encryption with DEK, KEK and key_version | adopt | LAW-PRIVACY-01, LAW-TOKEN-01 |
| expand-contract | Expand-contract migrations, concurrent index | adopt | LAW-MIGRATE-01 |
| fetch-metadata | Browser Fetch Metadata and Sec-Fetch-Site origin defence | adopt | LAW-API-01, LAW-EDGE-09, LAW-WEBPROJ-02 |
| flight-recorder | Go Flight Recorder for last-seconds trace | trial | LAW-OBS-01 |
| go-1-25 | Go 1.25 end of support 2026-08-19, radar hold court cycle 2 | hold | LAW-CI-01, LAW-RUN-01, LAW-TEST-01 |
| go-1-26 | Go 1.26 live line, module-by-module upgrade with benchmark | trial | LAW-CI-01, LAW-RUN-01, LAW-TEST-01 |
| go-1-27 | Go 1.27 live line target, exact patch pin, module by module | trial | LAW-CI-01, LAW-RUN-01, LAW-TEST-01 |
| golangci-lint | golangci-lint with staticcheck and gosec | trial | LAW-CI-01 |
| govulncheck | govulncheck reachable-vulnerability gate | adopt | LAW-CI-01 |
| green-tea-gc | Green Tea GC experiment, benchmark-gated only | trial | LAW-OBS-01, LAW-RUN-01 |
| jetstream | NATS JetStream durable consumer, dedupe, replayable DLQ | adopt | LAW-NATS-02, LAW-QUEUE-01 |
| json-v2 | Go json v2 compatibility trial with benchmark and review date | trial | LAW-API-01, LAW-RUN-01, LAW-TEST-01 |
| k6 | k6 local load test with thresholds, report first | trial | LAW-CACHE-01, LAW-TEST-01 |
| keyset-pagination | Keyset pagination on (created_at, id) | adopt | LAW-API-01, LAW-TENANT-01 |
| local-bot-api-server | Local Bot API server for large file upload held for owner cost decision | hold | LAW-BOTUI-01, LAW-CACHE-01, LAW-TENANT-01 |
| motion-reduced-motion | Motion reducedMotion=user with motion budget | adopt | LAW-FE-A11Y-01, LAW-PANEL-01 |
| mutation-diff | Mutation testing on changed lines of money tenant callback packages | trial | LAW-CI-01, LAW-PAY-01, LAW-TENANT-01, LAW-TEST-01 |
| nkey-per-instance | NKey identity per service and per instance | adopt | LAW-NATS-02, LAW-SIGN-01, LAW-TENANT-01 |
| opentelemetry | OpenTelemetry trace, metric, log with semconv | trial | LAW-OBS-01 |
| pg-trgm | Postgres trigram index trial for normalized music search title artist album | trial | LAW-MIGRATE-01, LAW-OBS-01, LAW-TENANT-01 |
| playwright | Playwright visual regression at 390, 768, 1440 | trial | LAW-FE-A11Y-01, LAW-PANEL-01, LAW-TEST-01 |
| pprof | pprof on internal operator-only endpoint | adopt | LAW-OBS-01 |
| property-rapid | Property testing on integer money idempotency callback parser invariants | trial | LAW-IDEMP-01, LAW-PAY-01, LAW-TEST-01 |
| react-19 | React 19 exact security patch pin on reference panel tree | trial | LAW-FE-PERF-01, LAW-PANEL-01, LAW-RUN-01 |
| react-activity | React Activity trial on one tabbed page, draft and scroll kept | trial | LAW-FE-PERF-01, LAW-FE-ROUTE-01, LAW-FE-STATE-01, LAW-PANEL-01 |
| react-compiler | React Compiler, profile-gated trial only | trial | LAW-FE-PERF-01 |
| renovate | Renovate grouped dependency updates trial with digest pinning | trial | LAW-CI-01, LAW-RUN-01, LAW-SERVER-05 |
| safe-fetcher | One shared safe-fetcher for user URLs, dial-time IP check | adopt | LAW-EDGE-09, LAW-SERVER-04, LAW-TENANT-01 |
| sbom-cosign | SBOM, image digest and cosign signature before install | trial | LAW-CI-01, LAW-RUN-01, LAW-SERVER-05 |
| sbom-provenance | SBOM and provenance bound to the shipped binary digest trial | trial | LAW-CI-01, LAW-RUN-01, LAW-SOURCE-01 |
| singleflight | Singleflight and bounded workers with backpressure | adopt | LAW-CACHE-01, LAW-OBS-01, LAW-TENANT-01 |
| synctest | Fake-clock testing for retry expiry grace and retry_after | trial | LAW-BOTUI-01, LAW-IDEMP-01, LAW-TEST-01 |
| tanstack-query | TanStack Query server state, one low-risk section trial only | trial | LAW-API-01, LAW-FE-PERF-01, LAW-FE-STATE-01 |
| telegram-bot-api-10-5 | Telegram Bot API 10.5 in shared kit client | adopt | LAW-BOTUI-01, LAW-CREATE-01, LAW-WEBHOOK-01 |
| telegram-stars | Telegram Stars for digital goods, owner legal decision open | hold | LAW-MONEY-01, LAW-PAY-01, LAW-PRIVACY-01 |
| transactional-outbox | Transactional outbox and inbox | adopt | LAW-IDEMP-01, LAW-QUEUE-01 |
| uuid-stdlib | Go standard library uuid trial with review date | trial | LAW-RUN-01, LAW-TEST-01 |
| view-transition | View Transition trial for panel page change with motion budget | trial | LAW-FE-A11Y-01, LAW-FE-PERF-01, LAW-PANEL-01 |
| vite-8-rolldown | Vite 8 with Rolldown trial behind panel performance budget | trial | LAW-CI-01, LAW-FE-PERF-01, LAW-PANEL-01 |
| vitest-browser-mode | Vitest browser mode trial for one component test path | trial | LAW-FE-A11Y-01, LAW-PANEL-01, LAW-TEST-01 |
| wcag-2-2 | WCAG 2.2 AA panel standard | adopt | LAW-FE-A11Y-01, LAW-PANEL-01 |
| web-vitals | web-vitals library trial for INP, LCP and CLS with BFCache and visibility edges | trial | LAW-FE-PERF-01, LAW-PANEL-01, LAW-PRIVACY-01 |

## ایده‌ها

| شناسه | عنوان | وضعیت | قانون‌ها |
|---|---|---|---|
| abortable-load-layer | Abortable deduplicating panel request layer with freshness stamp | adopt | LAW-FE-CACHE-01, LAW-FE-STATE-01, LAW-PANEL-01 |
| activation-checklist | Activation checklist 3 to 5 steps, time to first value | adopt | LAW-PRODUCT-01 |
| anonymous-product-events | Closed anonymous product event list with no user text and no raw Telegram id feeding the experiment gate | adopt | LAW-GROWTH-01, LAW-PRIVACY-01, LAW-PRODUCT-01 |
| bounded-worker | Bounded workers, backpressure and deadlines everywhere | adopt | LAW-CACHE-01, LAW-OBS-01, LAW-TENANT-01 |
| cert-fingerprint-pin | Customer VPN panel certificate fingerprint pin with rotation process | trial | LAW-BOT-VPN-02, LAW-EDGE-09, LAW-TOKEN-01 |
| code-review-checklist | Court code-review checklist with evidence per item | adopt | LAW-CI-01, LAW-NOSKIP-01, LAW-PAY-01, LAW-TENANT-01 |
| connection-budget | Per-instance database connection budget | adopt | LAW-TENANT-01 |
| golden-journey | Golden fa and en button journey per bot with fake Telegram server | adopt | LAW-BOTUI-01, LAW-DIGITS-01, LAW-FE-I18N-01, LAW-TEST-01 |
| industry-template-demo | Industry template with labelled live demo instead of cash referral | adopt | LAW-FE-DEMO-01, LAW-GROWTH-01, LAW-PRODUCT-01 |
| mutation-contract | One form mutation contract with stable idempotency key, abort, timeout and field-bound errors | adopt | LAW-API-01, LAW-FE-STATE-01, LAW-IDEMP-01, LAW-PANEL-01 |
| per-chat-ordering | Per-chat ordered parallel update processing with bounded workers | adopt | LAW-IDEMP-01, LAW-OBS-01, LAW-TENANT-01 |
| risk-score | Risk score and rate caps on money and ads paths | trial | LAW-MONEY-01, LAW-PAY-01, LAW-SIGN-01 |
| sale-gate-checklist | Sale gate checklist in the graph, no sale before P0 closure | adopt | LAW-GRAPH-01, LAW-MONEY-01, LAW-RUN-01, LAW-SUBSCRIPTION-01 |
| shared-callback-template | Shared signed callback template in kit with callback data budget | adopt | LAW-BOTUI-01, LAW-SIGN-01, LAW-TEST-01 |
| signed-short-link | Short-lived signed revocable link for public CDN files | adopt | LAW-EDGE-09, LAW-TENANT-01, LAW-TOKEN-01 |
| subscription-experiment-ledger | Subscription growth experiment ledger with control group before any referral | adopt | LAW-FRAUD-01, LAW-GROWTH-01, LAW-MONEY-01 |
| subscription-growth-loop | Subscription growth loop without intermediary | adopt | LAW-GROWTH-01, LAW-MONEY-01 |
| typed-message-catalog | Typed panel message catalog so a missing i18n key fails typecheck | adopt | LAW-DIGITS-01, LAW-FE-I18N-01, LAW-SYNC-01 |
| update-inbox | Durable Telegram update inbox with dedupe before offset acknowledgement | adopt | LAW-IDEMP-01, LAW-QUEUE-01, LAW-WEBHOOK-01 |
| versioned-price-catalog | Versioned immutable price catalog, one PriceSet | adopt | LAW-PAY-01, LAW-SUBSCRIPTION-01 |

## نوع‌های گزارش

| شناسه | عنوان | وضعیت | قانون‌ها |
|---|---|---|---|
| activation-events | Activation funnel aggregate events, no message text | adopt | LAW-PRIVACY-01, LAW-PRODUCT-01 |
| admin-panel-matrix | Admin panel matrix per bot against LAW-BOTADMIN-01 with inspector approval per bot | adopt | LAW-BOTADMIN-01, LAW-BOTUI-01, LAW-DAFTAR-01, LAW-PANEL-01 |
| adr-runbook | Architecture decision record and runbook per section with compiling examples | adopt | LAW-GRAPH-01, LAW-NOSKIP-01, LAW-RUN-01 |
| aria-snapshot | ARIA structural snapshot and axe report at 390, 768, 1440 | adopt | LAW-FE-A11Y-01, LAW-PANEL-01, LAW-TEST-01 |
| bot-api-capability-matrix | Bot API capability matrix per bot with unknown update tolerance | adopt | LAW-BOTUI-01, LAW-CREATE-01, LAW-WEBHOOK-01 |
| bot-journey-parity | Generated web Creator bot journey parity matrix for all 17 bots | adopt | LAW-BOTUI-01, LAW-PRODUCT-01, LAW-SYNC-01 |
| breakpoint-inventory | Generated breakpoint inventory for panel CSS hooks and tablet law | adopt | LAW-FE-A11Y-01, LAW-FE-ROUTE-01, LAW-PANEL-01 |
| bundle-budget | Bundle budget per route group with content hash and local INP measurement | adopt | LAW-FE-PERF-01, LAW-PANEL-01, LAW-RUN-01 |
| code-review | Code review report with checklist evidence | adopt | LAW-CI-01, LAW-NOSKIP-01 |
| compliance-checklist-17-bots | Telegram compliance checklist for all 17 bots | adopt | LAW-PAY-01, LAW-PRIVACY-01 |
| contract-replay | NATS and HTTP contract tests with anonymised recorded update replay | adopt | LAW-API-01, LAW-NATS-01, LAW-TEST-01 |
| daily-reconciliation | Daily ledger reconciliation against botpay and TON | adopt | LAW-LEDGER-01, LAW-PAY-01 |
| design-visual-critique | Visual design critique screenshots 390, 768, 1440 | adopt | LAW-FE-A11Y-01, LAW-FE-CARD-01, LAW-PANEL-01 |
| docs-health | Documentation health: digits, links, governing law header | adopt | LAW-DIGITS-01, LAW-GRAPH-01, LAW-SYNC-01 |
| duplication-count | Duplicate file group count before and after refactor | adopt | LAW-LEGACY-01, LAW-RUN-01, LAW-SYNC-01 |
| endpoint-limits | Endpoint and subject inventory with timeout cap and deadline per entry | adopt | LAW-API-01, LAW-BASEPROG-01, LAW-NATS-06 |
| failure-restore-drill | Failure injection and restore drill with timings | adopt | LAW-BACKUP-01, LAW-OBS-01, LAW-RUN-01 |
| first-value-definition | First-value definition and journey acceptance pack per bot | adopt | LAW-CREATE-01, LAW-PRODUCT-01, LAW-SUBSCRIPTION-01 |
| flaky-test-history | Test result history and flaky quarantine with owner and deadline | adopt | LAW-CI-01, LAW-TEST-01 |
| flood-queue-ledger | Flood and send queue ledger per bot with per-chat and per-instance fairness | adopt | LAW-BOTUI-01, LAW-FRAUD-01, LAW-OBS-01 |
| fraud-caps | Anti-fraud cap breaches and unsigned event rejections | adopt | LAW-DAFTAR-01, LAW-FRAUD-01, LAW-SIGN-01 |
| frontend-contract-adoption | Frontend contract adoption counters: unwired forms, baseline burn-down, outside-i18n text per cycle | adopt | LAW-FE-STATE-01, LAW-PANEL-01, LAW-TEST-01 |
| fuzz-property-targets | Fuzz and property target list per bot with written invariant and crasher ledger | adopt | LAW-FRAUD-01, LAW-TENANT-01, LAW-TEST-01 |
| graph-query-proof | Persian and English graph query proof per cycle | adopt | LAW-GRAPH-01, LAW-NOSKIP-01 |
| growth-experiment | Growth experiment report judged by activation and renewal with control group | adopt | LAW-FRAUD-01, LAW-GROWTH-01, LAW-PRIVACY-01 |
| hot-path-benchmark | Hot-path benchmark before and after | adopt | LAW-OBS-01, LAW-RUN-01 |
| identity-key-inventory | Identity and key inventory per instance role and subject allow-list | adopt | LAW-NATS-01, LAW-SIGN-01, LAW-TOKEN-01 |
| inspector-approval | Inspector approval gate after every applied part with 10 to 15 programmer, penetration and security specialists | adopt | LAW-GRAPH-01, LAW-NOSKIP-01, LAW-TEST-01 |
| intermediary-paths-inventory | Escrow and refund paths outside ads inventory | adopt | LAW-MONEY-01, LAW-SIGN-01 |
| journey-state | Server journey state per instance rendered as checklist and next-step card | adopt | LAW-CREATE-01, LAW-PRODUCT-01, LAW-SUBSCRIPTION-01 |
| known-limitations-release-notes | Known limitations ledger and release notes per bot generated from the laws | adopt | LAW-GRAPH-01, LAW-NOSKIP-01, LAW-SYNC-01 |
| law-diff-coverage | Coverage by governing law and diff never one global percentage | adopt | LAW-CI-01, LAW-NOSKIP-01, LAW-TEST-01 |
| law-test-matrix | Law to proving-test matrix | adopt | LAW-GRAPH-01, LAW-NOSKIP-01, LAW-TEST-01 |
| legal-gate | Per-bot legal gate from server catalog capability terms privacy paysupport refund consent | adopt | LAW-PAY-01, LAW-PRIVACY-01, LAW-SUBSCRIPTION-01 |
| living-mutant | Living mutant report from diff-scoped mutation runs | adopt | LAW-CI-01, LAW-TEST-01 |
| local-load | Local load report with p95 and error rate | adopt | LAW-OBS-01, LAW-TEST-01 |
| migration-witness | Migration witness with duration concurrent index and rollback evidence | adopt | LAW-BACKUP-01, LAW-MIGRATE-01, LAW-RUN-01 |
| money-path-inventory | Money path inventory proving one shared kit payments and botpay path | adopt | LAW-LEDGER-01, LAW-MONEY-01, LAW-PAY-01 |
| panel-motion-inventory | Panel motion inventory transform and opacity only with reduced-motion equivalent | adopt | LAW-FE-A11Y-01, LAW-FE-PERF-01, LAW-PANEL-01 |
| query-plan-measurement | Query plan measurement before RLS policy or index change | adopt | LAW-MIGRATE-01, LAW-OBS-01, LAW-TENANT-01 |
| release-evidence | Release evidence: digest, SBOM, signature, running commit | adopt | LAW-CI-01, LAW-RUN-01, LAW-SERVER-05 |
| rework-witness | Rework witness for cycles 1 to 8: built, wired, route-tested and inspector-approved columns per proposal | adopt | LAW-GRAPH-01, LAW-NOSKIP-01, LAW-TEST-01 |
| rls-matrix | RLS matrix per tenant table | adopt | LAW-TENANT-01, LAW-TEST-01 |
| sale-gate | Sale gate evidence per checklist item | adopt | LAW-GRAPH-01, LAW-SUBSCRIPTION-01 |
| secret-leak-scan | Secret leak scan of config responses list responses and logs each cycle | adopt | LAW-BASEPROG-01, LAW-PRIVACY-01, LAW-TOKEN-01 |
| section-sale-gate | Sale gate evidence per section with owner law and test per item | adopt | LAW-GRAPH-01, LAW-MONEY-01, LAW-RUN-01, LAW-SUBSCRIPTION-01 |
| session-inventory | Panel session inventory with revocation, idle cap and step-up proof | adopt | LAW-DAFTAR-01, LAW-TOKEN-01, LAW-WEBPROJ-03 |
| shell-layout-baseline | Panel shell layout baseline rail content scroll-padding focus return shortcuts | adopt | LAW-FE-A11Y-01, LAW-FE-ROUTE-01, LAW-PANEL-01 |
| skip-ledger-fake-harness | Skip ledger with owner and deadline and shared versioned fake Telegram and TON harness | adopt | LAW-BOTUI-01, LAW-PAY-01, LAW-TEST-01 |
| storage-key-inventory | Browser storage key inventory holding no secret and no second truth | adopt | LAW-BOTUI-01, LAW-FE-CACHE-01, LAW-SYNC-01 |
| subject-acl-equality | Subject and ACL equality proof generated from one list with closed product names | adopt | LAW-NATS-01, LAW-NATSACL-01, LAW-PAY-01 |
| subject-acl-inventory | Subject and ACL inventory, legacy removal count | adopt | LAW-LEGACY-01, LAW-NATS-05, LAW-SIGN-01 |
| support-sla-csat | Support SLA and CSAT report | adopt | LAW-FE-SUPPORT-01 |
| tenant-deletion | Tenant and user deletion proof across services and backup | adopt | LAW-BACKUP-01, LAW-PRIVACY-01 |
| text-button-matrix | Text and button matrix per bot, fa and en keys | adopt | LAW-BOTUI-01, LAW-DIGITS-01, LAW-FE-I18N-01 |
| update-delivery-proof | Update delivery proof: kill restart dedupe and callback answer evidence | adopt | LAW-QUEUE-01, LAW-TEST-01, LAW-WEBHOOK-01 |
| version-reference-matrix | Go version and reference-tree matrix | adopt | LAW-CI-01, LAW-RUN-01 |
| webhook-proof-ledger | Webhook proof ledger per bot secret allowed updates dedupe negative test | adopt | LAW-BOTUI-01, LAW-TENANT-01, LAW-TEST-01, LAW-WEBHOOK-01 |

