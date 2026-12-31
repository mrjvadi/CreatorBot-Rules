# Edge laws (قوانین سرورهای لبه) — approved by court 2026-12-31

Source read whole: `platform-local-stack/src/edge` (README, DESIGN ADR-001,
SPEC-FLEET, SPEC-PAYMENT-INBOX, cmd/edged, cmd/edgenode, internal/proxy,
edgenode, certstore, inbox, tunnel), `creator/internal/domains`,
`creator/internal/edges`, `creator/internal/api/edges.go`,
`platform-contracts/creator/v1/edges.go`, `platform-nats/roles.go` (edge
role), panel `Edges.tsx`/`EdgeInbox.tsx`/`edgesApi.ts`, Creator bot
`botui/manage.go`. No guessing; every law cites its source.
Scope rule (LAW-NOSKIP-01): edge fleet management is operator-only, so it
belongs to the management web + backend together and is stated not-bound
for customer bots; customer domain capability belongs to web + Creator
bot together; a bot's own panel is checked against that same bot only.
Backend-to-backend (edged/edgenode/creator/monitor) obeys both sides' laws.

## LAW-EDGE-01 — Main server address is never visible; tunnel is production
- Status: approved 2026-12-31. Scope: edge, creator, panel, monitor.
- Rule: production is `TLS_MODE=tunnel`. Only the separate edge server
  (`edgenode`) has a public address; `edged` on the main server opens no
  public port and itself dials each edge (WireGuard userspace, keepalive).
  The edge holds no platform secret and no setting naming the main server:
  only its own tunnel key and the main side's public key. One key pair per
  edge. Platform's own traffic (Telegram, wallet, prices, database, Nil)
  never passes through an edge.
- Source: edge/README.md, edge/SPEC-FLEET.md (owner request 2026-12-25).

## LAW-EDGE-02 — Certificate only on creator's explicit yes; panel never via edge
- Status: approved 2026-12-31. Scope: edge, creator, domains, panel.
- Rule: on-demand TLS (CertMagic) issues a customer-domain certificate
  only after `svc.v1.creator.edge.allow` answers yes (3 s deadline; yes
  cached 5 min, no 30 s; any error = no). Default subdomains use one
  wildcard for `*.BOTS_DOMAIN` (DNS-01 Cloudflare), managed from the
  start, never on-demand; two-level names are refused. `BOTS_DOMAIN` is a
  registered domain separate from the panel domain. The admin panel is
  served only on the platform domain; edged connects only to the instance
  public port (`:8082`), never the panel port (`:8081`). Inbound
  `X-Forwarded-*`/`Forwarded`/`X-Real-IP` are stripped and rebuilt;
  unknown host = 404, creator error = 502; body capped (`MAX_BODY_BYTES`,
  413); port 80 = HTTP-01 + permanent redirect to https; no HSTS preload.
- Source: edge/README.md, edge/DESIGN.md sections 1, 4, 7, 12.

## LAW-EDGE-03 — Customer domain lifecycle, same in web and Creator bot
- Status: approved 2026-12-31. Scope: creator, web, Creator bot, edge.
- Rule: default subdomain `<slug>.<BOTS_DOMAIN>` (random stable slug, not
  the bot name) needs no customer action. Customer domain: CNAME to
  `edge.<BOTS_DOMAIN>` (apex: A) + TXT `_platform-verify` token, token
  rotates on every re-add. States `pending -> verified -> active ->
  dangling -> removed`; rechecked every 6 h; dangling gets no new
  certificate and stops being served after the grace; subscription end or
  removal deletes certificate and route. Plan `max_domains` quota is
  enforced by creator. List/add/verify/main/remove exist in BOTH the web
  bot page and the Creator bot (fixed 2026-12-31 under LAW-NOSKIP-01;
  verified in `creator/internal/botui/manage.go` + `buttons.go`), with the
  same names and states. Base-domain/edge settings are operator-only
  (LAW-EDGE-06), stated not-bound for customers.
- Source: edge/DESIGN.md section 5, creator/internal/domains/service.go,
  platform-contracts/creator/v1 (SubjDomain*).

## LAW-EDGE-04 — Closed SUB/payment list, enforced on both ends
- Status: approved 2026-12-31. Scope: edgenode, edged, vpn product panel.
- Rule: through an edge only the closed list in
  `edge/internal/proxy/subonly.go` passes: GET/HEAD without body on
  `/s/{token}` (+`/feed`, `/logo`), `/app/` files and `/app/api/` reads,
  and the named `/app/api/` POSTs (body max 64 KB; receipt only 6 MB,
  2 min upload deadline), including the named payment paths
  (SPEC-PAYMENT-INBOX). Everything else, body without length, and every
  management path = 404. Both edgenode and edged enforce the list
  independently. Per-customer rate limits live in the vpn subscription
  page (2/s burst 40; unknown address 0.2/s burst 8) on the IP edgenode
  forwards. This is that bot's own panel surface, checked against that
  bot only (LAW-NOSKIP-01 scope).
- Source: edge/README.md, edge/internal/proxy/subonly.go.

## LAW-EDGE-05 — Requests out leave from an edge, never from the main server
- Status: approved 2026-12-31. Scope: edged, products, creator, web.
- Rule: a bot's requests to a customer's own panel go out through its
  assigned edge (HTTP CONNECT in edged, instances only, per-instance
  credential, no shared password; per-instance connection/byte limits and
  timeouts; counters by instance and edge, never the full address in a
  log). The edge resolves and refuses loopback/private/link-local/
  metadata/CGNAT/multicast/its own and the main server's address, after
  resolution and against rebinding. TLS stays end-to-end bot-to-panel;
  the edge sees only the name. The exit address the panel sees is shown to
  the operator, an egress change is notified to the customer, and the
  instance's stay choice (`SubjEdgeStay`) keeps it on its address when
  its edge stops answering.
- Source: edge/SPEC-FLEET.md, platform-contracts/creator/v1/edges.go
  (EdgeExit, EdgeStayRequest), creator/internal/outgoing.

## LAW-EDGE-06 — Fleet is managed from the main panel only, operator, audited
- Status: approved 2026-12-31. Scope: panel management, creator, edged.
  Not bound: customer console and customer bots (stated decision: fleet
  is platform infrastructure, no customer capability is missing).
- Rule: page «سرورهای لبه» beside «سرورها» lists name, address, place,
  state (waiting/connecting/connected/not_answering/paused/draining),
  last seen, version, today's SUB requests/bytes, panel requests, bots
  tied, RTT, egress IP, payment inbox state, and the DNS records needed
  now beside what the world sees. Add = name + public address, panel
  shows ONE paste command for clean Ubuntu 24.04 (opens only 22/80/443 +
  tunnel port, image pinned by digest, key made on the edge, prints a
  short join code = public key + port, no secret); pasting the code
  finishes it. The platform never asks for or stores an edge SSH password
  or key. Pause, drain (no new bots), remove (drained, or explicit
  confirmation naming affected bots), rename, and the two switches
  `sub_in` / `requests_out` are operator actions with audit and step-up
  like other operator actions. Changing/switching off a base domain in
  use needs confirmation (`base_domain_in_use`).
- Source: edge/SPEC-FLEET.md, platform-contracts/creator/v1/edges.go,
  creator/internal/edges, panel Edges.tsx/edgesApi.ts.

## LAW-EDGE-07 — Shared certificate storage; random-name abuse is capped
- Status: approved 2026-12-31. Scope: edged, edgenode, creator.
- Rule: certificates/challenges are shared through certmagic storage
  served by edged through the tunnel, with locking, so a name keeps
  working when it moves edge and HTTP-01 works with several A records.
  Stated risk: an edge can read the certificates of the names it serves.
  A name that cannot be a slug under the base domain is refused by
  edgenode itself; "no" is cached 30 s (max 4096 names) and fresh asks
  are rate-limited per client (IPv4 or /64: 20 then 1/s; global 100 then
  10/s), so random names cannot burn Let's Encrypt quota (50 certs/7 days
  per registered domain; DNS is checked before issuance).
- Source: edge/README.md, edge/SPEC-FLEET.md, edge/DESIGN.md section 5,
  edge/internal/certstore.

## LAW-EDGE-08 — Edge health is monitored; edge role can ask nothing else
- Status: approved 2026-12-31. Scope: monitor, creator, platform-nats.
- Rule: edged asks creator which edges to dial (`SubjEdgeNodes`, telling
  its public tunnel key), reports state/traffic/inbox (`SubjEdgeReport`),
  and re-asks on `EvtEdgesChanged` and on a timer (a lost event only
  delays). monitord alerts on `SubjEdgeHealth`; only it and operators ask
  it. The NATS `edge` role may publish only the edge subjects
  (allow/route/nodes/report/stay) and subscribe only its inbox +
  `evt.v1.creator.edges` (queue `edge`) — nothing else (LAW-NATS-08).
- Source: platform-contracts/creator/v1/edges.go, platform-nats/roles.go
  `edge()`, monitor/internal/alert/edges.go.
- Evidence 2026-12-31: `go test ./internal/proxy/ ./internal/edgenode/`
  ok; creator domains tests ok. `creator/internal/edges` has no test
  files — mistake to correct (add tests), not a gap.
