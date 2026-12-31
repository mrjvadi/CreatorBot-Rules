> Superseded on identity: `SERVICE_HMAC_SECRET` is removed; per-service/per-instance Ed25519 identity applies (LAW-SECCLOSE-01 in laws/LAWS-SECURITY-CLOSE.md). Mentions below are historical.

# Agent laws — registration and running a bot (LAW-AGENT-REG-01)

Read with `SKILL.md` and `LAWS.md`. Owner order 2026-12-30: hard
registration rules for the agent, so nobody can install anything on it
or make it do anything outside the law. No gap: a side behind this law
is a mistake to correct, never a gap to pass over (LAW-NOSKIP-01).
Persian reports, English digits. Local only, no push.

## LAW-AGENT-REG-01 — Hard agent registration: nothing installs, nothing runs, without permission

- Status: approved by the court below, 2026-12-30. Parts already in
  source are evidence; parts behind are named mistakes to correct
  (section "Mistakes to correct"), each with the exact fix required.
  Until a mistake is corrected, that path must not be used in
  production as if it complied.
- Scope: backend (agentmanager/agentd, creator fleet/placement/
  agentclient, platform-contracts/agent, platform-nats roles, edge
  registry/edgenode), panel/web (server and edge registration screens
  and operator commands), every product bot instance. The Creator
  Telegram bot is not bound to show registration: registering a server
  or edge is operator-only and must never be reachable from a customer
  chat (stated decision; the panel is the operator surface).
- Why (owner): «قوانین ثبت سخت بگذار که کسی نتواند رویش چیزی نصب کند یا
  کاری انجام دهد» — whoever reaches the agent, a server, an edge or an
  instance must not be able to install arbitrary software or make the
  platform run arbitrary work.

### The rule

1. **Registration is operator-granted, one-time and expiring.** A new
   server (agentd), edge (edgenode) or instance exists only because an
   operator created it first. Joining uses a one-time registration
   token/code that expires (at most 15 minutes), is bound to exactly
   one server/edge id and one public key, is stored only as a hash,
   and is dead after first use, after expiry, or after operator
   revoke. No self-registration: a heartbeat, a join code or a
   provision request from an unregistered id is refused and audited,
   never upserted into the fleet. Re-keying is remove + add, never a
   silent key replacement.
2. **Per-server, per-edge, per-instance identity.** Every server,
   edge and instance has its own keypair/NKey; no shared seed, no
   shared role credential, no master secret on an agent. The identity
   in a message comes from the credential (NATS account/ACL subject
   and the signing key), never from a payload field: an agent may
   publish only its own heartbeat subject and answer only its own
   command subjects; an instance may act only as its own
   `instance_id`. A leaked instance key compromises that instance
   only; a leaked agent key compromises that server only, and is
   revocable without touching the fleet.
3. **Commands are signed, scoped and fresh.** Every command to an
   agent (provision, teardown, reconfigure, upgrade, job, restart,
   status, observe) is signed by the caller over the canonical body
   plus command, target server, instance, idempotency key, issued-at
   and expiry (at most 5 minutes). The agent holds only public keys,
   verifies before validation, and refuses unsigned, expired,
   replayed, wrong-server or wrong-instance commands. A static
   bearer/HMAC-of-id key is not a signature. Only named callers
   (creator for commands, monitor read-only for observe) may command;
   `bot_*`/product identities never may.
4. **Only allowlisted images, by full digest, never pulled.** An
   image runs only if its exact `name@sha256:<64 lower hex>` is on
   the operator allowlist for that server and the exact digest is
   already present locally. No tag, short digest, name-only or
   registry resolution; the agent never pulls, builds, loads or
   installs anything, and has no endpoint that can. Create uses the
   local image id that was checked. The allowlist changes only by
   operator action (env or the file under `ENV_DIR`, reloaded by
   SIGHUP); a malformed entry refuses the whole reload and keeps the
   old list. The same digest rule binds agentd's own image, the
   docker-socket-proxy image and the edgenode image in every
   production compose/install command: no mutable tag in production.
5. **Fixed container template, nothing from the request.** HostConfig
   is built by the agent from a fixed template; no security field
   comes from a request, a label, an env file or an image:
   `Privileged=false`, no `CapAdd`, `CapDrop=ALL`,
   `no-new-privileges:true`, read-only rootfs, `/tmp` tmpfs
   `rw,noexec,nosuid` capped, non-root numeric `uid:gid` (never 0,
   never a name, never the image's user), no published ports, no
   devices, no host mounts except the instance's own data dir at
   `/data`, log caps, bounded restarts. A spec that asks otherwise
   is refused before it reaches the engine.
6. **Hard resource caps, always positive.** Memory (request clamped
   to the operator max, swap off), CPU, pids, capacity, memory
   budget and restart count are operator caps; zero/unlimited is
   refused at config and at create. Admission (capacity + memory +
   image + draining) is checked atomically with create; a full or
   draining server refuses, it does not queue silently.
7. **Limited network.** A container joins exactly one named operator
   network (the product network, or the restricted no-egress network
   for proxied instances) — never `host`, `none`, `container:*` or
   the engine-default `bridge` in production, and never a network
   named by the request. No published ports; admin/public upstreams
   are internal-network only. The Docker socket is reachable only
   through the filtered proxy (containers/images list+create verbs
   only; exec, build, volumes, networks, swarm, secrets, auth off),
   and the proxy itself is not reachable from product containers.
8. **Refuse by default, fail closed.** Empty secret/key, unknown
   caller, unknown server, unlisted image, missing image, tombstoned
   instance, malformed id and malformed request are refusals with a
   stable reason, before any state change. Auth is checked before
   validation so a stranger learns nothing about request shape. A
   container the agent did not create (no managed label, wrong
   instance label) is never listed, stopped, removed or adopted.
9. **Audit everything, secret-free.** Every registration, join,
   re-key, revoke, command acceptance and refusal, allowlist reload
   and placement/policy change leaves one durable, secret-free audit
   record: who (credential identity), what, which server/instance/
   edge, image digest, result and reason, when. Tokens, seeds,
   settings, env values and caller keys are never logged. Refusals
   are audited at the same strength as acceptances.
10. **No install surface.** Neither the agent nor the edge install
    path fetches code at registration time: no `curl | sh`, no
    package install, no arbitrary binary path, no plugin. Software
    arrives only as a pre-placed, digest-pinned image the operator
    put there. The native (no-isolation) runner is development-only
    behind an explicit acknowledgement and must refuse to start as a
    production registration path.

### How the parts work together

- Creator (backend) owns the registry: operator creates the server/
  edge in the panel, creator issues the one-time token, the agent/
  edge joins with its own public key, creator binds id + key + ACL
  role, and only then may heartbeat/placement use it. Panel shows
  pending/joined/revoked, expiry and audit; it never shows a token
  twice.
- Agentd answers only `svc.v1.agent.<its-server>.*`, verifies the
  command signature and caller, checks allowlist + local digest +
  admission, and creates from the fixed template. Heartbeat is on
  the agent's own subject, signed/credential-bound, and creator
  refuses a heartbeat whose credential and payload server disagree.
- Edge: operator adds the edge, edgenode's key is bound one-time as
  in rule 1, the tunnel peer is that key only, and the install
  command contains only public values and a digest-pinned image that
  must already be present.
- Instance: provision creates exactly one container for one
  subscription/purchase key; the instance credential is minted per
  instance at provision and dies at teardown (tombstone first).

### Where it lives (real source read 2026-12-30)

- `agentmanager/DESIGN.md` sections 1-3, 9-13; `agentmanager/README.md`.
- `agentmanager/internal/agent/{agent,config,egress,job,upgrade,
  reconfigure,restart}.go` — authorize-first, allowlist + local
  digest, admission, labels, tombstone.
- `agentmanager/internal/docker/docker.go` — fixed HostConfig
  template, local-id create, never pull.
- `agentmanager/internal/auth/auth.go` — caller check (see mistake 2).
- `agentmanager/cmd/agentd/{config,serve,main,observe}.go` — env
  config, subjects, SIGHUP allowlist reload, health.
- `agentmanager/deploy/docker-compose.yml`, `agentmanager/Dockerfile`
  — socket proxy filter, cap_drop + CHOWN/FOWNER/DAC_OVERRIDE only,
  read-only agentd (see mistake 5 for image tags).
- `platform-contracts/agent/v1/{agent,upgrade,restart,egress}.go`.
- `platform-nats/roles.go` — per-server `agent-<server>` role (own
  command subjects + heartbeat publish), creator-only agent command
  publish, shared `product` and `edge` roles (mistakes 3-4).
- `creator/internal/fleet/fleet.go`, `creator/internal/store/fleet.go`
  — heartbeat to server row (mistake 1).
- `creator/internal/edges/{edges,command}.go`,
  `edge/cmd/edgenode/main.go` — edge add/join/install (mistakes 4-5).
- `agentmanager/internal/native/native.go` — no-isolation runner
  (mistake 6).

### Evidence already in source (compliant parts)

- Never pull: create by local image id only; missing image is an
  error (`docker.go`, DESIGN section 1/13). Allowlist exact-match +
  present-locally for provision, upgrade and job (`agent.go`
  admission, `upgrade.go`, `job.go`).
- Fixed template: privileged false, CapDrop ALL, no-new-privileges,
  read-only rootfs, capped noexec tmpfs, memory=swap, NanoCPUs,
  PidsLimit, log caps, one data bind, no ports (`docker.go`
  buildCreate). Socket proxy: CONTAINERS/IMAGES/POST only, exec/
  build/volumes/networks/swarm/secrets/auth off (compose).
- Auth before validation on every command; allowed callers default
  `creator`, monitor observe-only; `bot_*` refused; empty secret
  refuses everything (`auth.go`, `agent.go` authorize).
- Per-server NATS role hears only its own command subjects; only
  creator may publish agent commands (`platform-nats/roles.go`).
- Tombstone before teardown; unmanaged/wrong-label containers never
  touched; idempotency keys per command; draining/capacity/memory
  admission under one lock.
- Edge install command refuses to fetch the edgenode image and
  carries only public values; edgenode holds no platform secret,
  only its own tunnel key (`edges/command.go`, `edgenode/main.go`).

### Fixed on the spot 2026-12-30 (code behind the law, corrected)

1. Digest was only "contains @sha256:": now
   `agentv1.ValidArtifactRef` requires exactly
   `name@sha256:<64 lower hex>` (tag colon refused), enforced in
   agent config, `SetAllowedImages`, agentd `ALLOWED_IMAGES` and
   `ALLOWED_IMAGES_FILE`; native mapping also checks hex.
   `platform-contracts/agent/v1/agent.go`,
   `agentmanager/internal/agent/{config,agent}.go`,
   `agentmanager/cmd/agentd/config.go`,
   `agentmanager/internal/native/native.go`.
2. Root product user was accepted (`0:0`, any name at the docker
   layer): now non-root numeric uid:gid enforced in agent config,
   agentd config and docker spec validation.
3. Network could silently fall back to `bridge`, and `host` was
   accepted: docker spec now requires a named network and refuses
   empty/host/none/container:*; agent config refuses host/none/
   container:*; agentd production config also refuses `bridge`.
4. `SERVER_ID` could be a wildcard (`*`, `>`): now one literal
   subject token (`agentv1.ValidServerID`) in agentd, agent config
   and heartbeat validation.
5. Zero CPU/pids caps were accepted at config: now positive caps
   required in agent and agentd config.
6. `ALLOWED_IMAGES_FILE` could point anywhere: now it must be under
   `ENV_DIR`, as the README already promised.
7. Audit covered only some refusals: now every accepted command and
   every refusal leaves one secret-free audit line
   (`agentmanager/cmd/agentd/serve.go`).
8. Edge join could silently replace a joined edge's key/port: now
   join is one-time — same code is an idempotent retry, a different
   key/port is refused; re-keying is remove + add
   (`creator/internal/edges/edges.go`).
9. Native runner could start as a production path: now it refuses
   unless `RUNTIME_NATIVE_DEV_ONLY=1` explicitly acknowledges no
   isolation (`agentmanager/cmd/agentd/config.go`).
10. Tests: new `registration_test.go` (digest/server-id/heartbeat),
    docker spec refusals (root user, host/none network, short image
    id, no bridge fallback), config refusals (wildcard server, root
    user, bridge/host network, zero CPUs, short digest, allowlist
    file outside ENV_DIR, native in production), audit accept+refuse
    without secrets. Evidence: `go test -race ./...` in agentmanager
    all packages ok; `platform-contracts/agent/v1`,
    `creator/internal/{fleet,agentclient}`, `platform-nats` ok;
    `go vet` on creator edges/fleet/agentclient/api ok. Real-Docker
    tests remain gated (`AGENT_TEST_DOCKER=1`) and were not run.

### Mistakes to correct (behind the law; not gaps, not optional)

1. **Server self-registration, no token (P0).** There is no
   registration token at all: any agent that can publish
   `evt.v1.agent.heartbeat` creates/updates a server row
   (`creator/internal/fleet/fleet.go` Heartbeat ->
   `store.SaveServer` upsert by payload id), and placement then
   trusts its capacity/images. The heartbeat subject is shared by
   all `agent-*` roles, so one agent can heartbeat as another
   server. Correction: operator pre-creates the server, one-time
   expiring token bound to server id + agent public key (hash only
   stored), per-server heartbeat subject/credential binding, creator
   refuses unknown/mismatched heartbeat and audits it; placement
   uses only joined, non-revoked servers. Not fixed here because it
   is a contract + store + panel change that must land together
   (rules 3-4 of the skill); doing half would break fleet reporting.
2. **Commands are not signed; master secret on every agent (P0).**
   Caller proof is `HMAC(SERVICE_HMAC_SECRET, service_id)`, static,
   body unsigned, no expiry/nonce/audience: a captured key replays
   forever for any command/instance, and every agentd holds the
   master secret, so one agent compromise forges creator everywhere
   (`agentmanager/internal/auth/auth.go`, DESIGN section 10 admits
   NATS ACL was the missing boundary; the ACL now exists but the
   HMAC design remains). Correction: per-server keypair, creator
   signs canonical command + server + instance + key + expiry,
   agent holds public keys only, master secret leaves agentd.
   Contract-wide change; must land with creator agentclient.
3. **Per-instance identity does not exist (P0).** All product
   containers share the `product` NATS role and, per
   `agentmanager/README.md`, the same `NATS_NKEY_SEED` from
   `base.env` reaches every instance; `instance_id` is an env claim,
   not a credential (`platform-nats/roles.go` product role admits
   products are not told apart). Correction: mint a per-instance
   NKey/ACL at provision (own inbox/subjects), inject only that
   seed, revoke at teardown; shared seed leaves `base.env`.
4. **Edge identity is shared and join has no expiry.** All edges
   share the `edge` NATS role; the join code is only the public key
   + port pasted by the operator, with no expiring one-time token
   binding it to the pre-created edge (one-time re-join refusal was
   fixed above; expiry/binding was not). Correction: per-edge role/
   key and the same one-time expiring token as rule 1.
5. **Install surface still fetches and uses mutable tags.** The edge
   install script runs `curl https://get.docker.com | sh` and
   `apt-get install` (`creator/internal/edges/command.go`);
   production compose uses mutable tags
   (`tecnativa/docker-socket-proxy:0.2`,
   `registry.example/agentd:dev`, edge `IMAGE_TAG:-prod`). No digest
   was invented here: correction is operator-pinned digests for
   agentd/proxy/edgenode and a no-fetch install (pre-placed Docker),
   verified by a compose/config check that refuses a tag.
6. **Audit is log lines, not a durable record.** Agent audit now
   covers accept+refuse, but it is stdout only, carries no caller
   identity or image digest on every line, and creator-side
   registration/placement audit is partial (server policy audit
   exists; heartbeat acceptance and edge join do not). Correction:
   durable audit table/stream on creator + structured agent audit
   shipped off-box, per rule 9.
7. **Contract validation is looser than admission.** Provision/
   upgrade/job `Validate` still accepts a short digest; the agent
   allowlist exact-match refuses it, so nothing runs, but the
   contract should say the same truth (LAW-SYNC-01). Correction:
   use `ValidArtifactRef` in contract validation together with
   updating creator/agent test fixtures that use fake short digests.
8. **Agentd itself runs as root** (distroless non-nonroot image,
   cap_drop ALL + CHOWN/FOWNER/DAC_OVERRIDE, read-only). Narrow and
   documented, but rule 5's spirit wants the smallest identity:
   correction is a non-root agentd with only the chown path
   privileged, or a recorded chief-judge exception. Dissent below.

### Court 2026-12-30

- **Chief law judge:** admitted as LAW-AGENT-REG-01. No conflict with
  LAW-TENANT-01 (this is its registration half), LAW-NOSKIP-01
  (behind = mistake, corrected or named with the fix), LAW-SYNC-01
  (contract looseness recorded as mistake 7, not left silent).
  Draft LAW-AGENT-01 (container quota/isolation) is absorbed here
  for registration/running; quota numbers stay operator policy.
- **Backend judge:** the fixed template, allowlist, admission and
  per-server ACL are real and tested; mistakes 1-3 are P0 before a
  second production server or any untrusted instance.
- **Frontend judge:** panel must show pending/joined/revoked, token
  expiry and audit, and must never re-show a token; Creator bot
  shows none of it (operator-only, stated). No panel code changed
  here, so the panel side is part of mistake 1's correction.
- **Bot judge:** a customer bot/instance gains no registration or
  command path; `bot_*` refusal and creator-only publish verified
  in source. Per-instance identity (mistake 3) is the bot side's P0.
- **Section specialists (agent, creator/fleet, edge, contracts/
  NATS):** brought the source above; no rule here is guessed —
  every compliant claim cites a file, every mistake cites the file
  that proves it.
- **Customer:** plain reading holds — "only what the operator
  allowed, by exact digest, on a server the operator registered;
  everything else is refused and written down."
- **Tester:** negative tests added for digest, root, network,
  wildcard server, zero caps, allowlist path, native, audit;
  race suite green. Missing: forged-heartbeat and replay tests —
  they belong to mistakes 1-2's correction and must land with it.
- **Defensive hacker:** tried in source: tag/short-digest image
  (refused), privileged/cap/rootfs from request (no field exists),
  host network (now refused), wildcard server id (now refused),
  unmanaged container teardown (label check), edge re-join with a
  new key (now refused). Still open by design until corrected:
  heartbeat as another server, replayed static caller key, shared
  product seed impersonating another instance. Those three are why
  mistakes 1-3 are P0, not notes.
- **Programmer:** the 10 fixes above are local and tested; mistakes
  1-4 need contract + store + panel + ACL together and must not be
  half-landed. No push, local only.
- **Jury (12):** 11 approve, 1 dissent.
  - Dissent (juror 7): agentd-as-root with three caps is acceptable
    permanently because chown needs it; recording it as mistake 8
    invites a risky refactor. Majority: keep it recorded; the court
    may grant a written exception later, silence is not one.
  - Juror 3, approving with note: 15-minute token expiry may be
    tight for a slow operator paste; expiry must be re-issuable by
    the operator, never extendable by the joining side. Accepted
    into rule 1's reading.
- **Verdict:** LAW-AGENT-REG-01 approved and in force. The 10 fixes
  stand. Mistakes 1-8 are corrections owed, in P0 order 1, 2, 3,
  then 4-8; a production registration that relies on a mistaken
  path is non-compliant until its correction lands.
