# Security close laws — per-instance identity, core RLS, legacy payment removal

Source: security court of part 5 of the remaining-work program, 2026-12-31
(secretary extraction, security, data, payment and test specialists, defensive
hacker, judge and a jury of 12; vote 11 to 1 to execute, security dissent kept).
These laws extend LAW-TENANT-01, LAW-NATS-04, LAW-NATS-05, LAW-NATS-09,
LAW-SIGN-01, LAW-DBSEC-02, LAW-DBSEC-03, LAW-SEC-01 and LAW-SEC-02. Where an
older text still describes a shared master secret or the legacy `pay.*`
surface as live, this file wins and the older text is corrected when next
touched. Law text is English; owner reports are Persian (LAW-GEN-15). Sale of
every bot stays closed until the P0 list in the part report is closed.

## LAW-SECCLOSE-01 — هویت هر سرویس و هر نمونه — Per-service and per-instance identity
- Keywords: هویت هر نمونه، کلید جدا، secret مشترک | per-instance identity, per-service key, shared secret
- Rule (EN): Every service and every rented bot instance holds its own Ed25519 private signing key and no other service's or instance's key. No shared master secret exists in the normal path: `SERVICE_HMAC_SECRET` and any key derived from a shared secret are forbidden as authentication. Responders hold only a registry of public keys. Identity comes from the verified credential, never from an identity field inside the payload; a payload claim that differs from the verified signer is refused.
- Explanation: Compromising one bot must not let it forge the panel, an operator or another instance. A public-key registry can be distributed freely; a master secret cannot.
- Scope: Creator, wallet and ads core bots and services, every central service on the bus, and every rented product instance.
- Exception: None. A process without its own key and the public registry refuses to start or refuses every request; it never falls back to a shared secret or to no authentication.
- Test: Negative tests forge another service and another instance, tamper with the signed body, send unsigned, and claim a different caller than the signer; all are refused before the handler runs.

## LAW-SECCLOSE-02 — امضای هر پیام و ضد replay — Signed message and anti-replay
- Keywords: امضای پیام، replay، nonce | signed envelope, anti-replay, nonce
- Rule (EN): Every request, reply and event on the bus is signed over the subject, the payload hash, a random nonce of at least 16 bytes, issued-at and expiry with a lifetime of at most 5 minutes. The receiver verifies signature, subject binding and expiry, then records the nonce and refuses a second delivery of the same envelope. A static bearer key in a payload is not authentication.
- Explanation: A captured money or admin request must not be reusable, and a reply must not be believable from the wrong responder.
- Scope: The shared NATS transport (`platform-sdk-go/natsx`) and every subject it carries.
- Exception: Subjects that already carry their own signed contract (link, sponsor, panel identity, archive) keep their contract signature in addition; the transport signature does not replace it.
- Test: Replaying the exact envelope, moving it to another subject, expiring it and flipping a payload byte are all refused in transport tests.

## LAW-SECCLOSE-03 — نقش NATS هر نمونه — Per-instance NATS role
- Keywords: نقش ناتس هر نمونه، ACL نمونه | per-instance NATS role, instance ACL
- Rule (EN): A rented instance gets its own NATS role named for that instance, with its own inbox prefix and only the subjects a product may use. The shared `product` role is not issued to a real instance. Provisioning creates the instance NKey and signing key together and registers only the public keys; revoking an instance removes its role and registry entry.
- Explanation: Bus ACL and message signature are two independent walls; a shared role makes one instance able to read another instance's replies.
- Scope: platform-nats roles and generation tool, agent provisioning, product runtime wiring.
- Exception: Local fake-data tests may use a dev-only role that is marked dev-only and never issued in production.
- Test: Role tests prove two instance roles have different names and inboxes and neither holds admin, wallet-money or another instance's subjects.

## LAW-SECCLOSE-04 — RLS هسته و نقش runtime — Core RLS and runtime role
- Keywords: RLS هسته، نقش runtime، مستأجر دیگر | core RLS, runtime role, other tenant
- Rule (EN): Every core table (creator, wallet, ads) has row level security enabled and forced, with a policy only for that service's runtime role (`creator_app`, `wallet_app`, `ads_app`). The runtime login is never superuser, never BYPASSRLS and never the table owner; migrations run as the owner and the runtime only gets the table grants it needs. A core service refuses to start on a superuser, BYPASSRLS or owner connection. Row ownership by user and instance stays enforced in the service layer on top of RLS.
- Explanation: Core services serve every customer, so their tenant wall is the service role itself: another service's or instance's login reaching the same cluster sees and changes nothing, and a leaked runtime login cannot disable RLS or read other services' tables.
- Scope: creator, wallet and ads databases and store startup.
- Exception: None. Backup and migration use the owner role outside the runtime path and are never the service DSN.
- Test: Two-tenant tests on a real local Postgres with fake data prove the runtime role works, another tenant role sees zero rows and cannot write, the runtime role is not superuser or BYPASSRLS, and forced RLS applies even to the owner without a policy grant.

## LAW-SECCLOSE-05 — حذف legacy پرداخت — Legacy payment removal
- Keywords: حذف legacy پرداخت، pay قدیمی | legacy payment removal, old pay subjects
- Rule (EN): The legacy `pay.*` subjects, `pay.completed.*`, `wallet.updated` and the `botpay-workers` queue do not exist in code, contracts, clients or NATS roles. Money moves only on `svc.v1.wallet.*` with integer minor units; float money on the bus is forbidden. A removed capability that has no v1 equivalent fails explicitly as unsupported, never silently through a legacy path.
- Explanation: A second money path with float amounts bypasses withdrawal policy and debit policy and cannot be audited as one ledger surface.
- Scope: wallet service, shared clients, botmanager and apimanager clients, tools, platform-nats roles.
- Exception: Historical documents may name the removed subjects as history, marked removed; no live code, role or client may.
- Test: Negative tests prove no role may publish or subscribe to a legacy subject and the wallet serves no legacy subject; grep counts for the legacy subjects in live code are reported before and after.

## LAW-SECCLOSE-06 — P0 و فروش بسته — P0 list and closed sale
- Keywords: P0، فروش بسته، پول واقعی | P0, sale closed, real money
- Rule (EN): Closing an identity, RLS or legacy item does not open sale. Sale and real money stay closed until every P0 in the part report is closed with evidence, including production key provisioning and revocation, treasury cap by owner decision, real Telegram journey, panel dist and the per-bot P0 items. An item that needs an owner decision is listed with its options, never decided by the court.
- Explanation: Partial security work must not be reported as sale readiness.
- Scope: All 18 bots, core and existing bots first.
- Exception: None.
- Test: The part report lists each P0 as closed with its test or open with its exact blocker and owner; the inspector checks the list against source.
