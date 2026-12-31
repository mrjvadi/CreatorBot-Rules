# Deduplication law application: one source for the shared trees

Court ruling of 2026-12-31 (secretaries for code, law and build first, then
code/Go, frontend/webkit, build/Docker/CI, defensive-hacker, customer/tester
and law/graph specialists, judge and a jury of 12; vote 11-1, dissent recorded
in the part report). Evidence: a sha256 scan of CreatorBot and
CreatorBot-Products found 975 exact-duplicate file groups, 961 of them across
the two repositories, almost all in `products/kit`, `products/webkit`,
`platform-contracts` and `platform-sdk-go`; the two copies had also diverged,
each side holding newer capabilities the other lacked, so deleting either
side would delete capability. Law text and explanation are in English;
reports to the owner are in Persian. Search keywords stay in Persian and
English.

## LAW-FILEPKG-02 — کد تکراری ممنوع، بخش مشترک package مشترک، منبع واحد آینه تولیدی — No duplicate code, shared package, single source generated mirror
- Keywords: کد تکراری ممنوع، پکیج مشترک، ماژول مشترک، منبع واحد، آینه تولیدی، تک‌منبع، همگام‌سازی kit webkit | no duplicate code, shared package, shared module, single source, generated mirror, deduplication, shared-mirror manifest
- Scope: All code and all parts of a set; here the shared trees `products/kit`, `products/webkit`, `platform-contracts` and `platform-sdk-go` across CreatorBot and CreatorBot-Products.
- Rule (EN): Duplicate code is forbidden; every shared part becomes one shared package or module that everyone uses, built once if missing, and only the project-specific part stays in the project. For the four shared trees the one hand-edited source is CreatorBot. The copies in CreatorBot-Products are a generated mirror, produced only by `scripts/shared-mirror.py sync` from the canonical source, pinned file by file in `shared-mirror.manifest`, and verified in CI in both repositories (`verify` in each, plus `check` across the two in CreatorBot). Hand-editing the mirror, or editing the canonical source without regenerating the manifest and syncing the mirror in the same change, is a defect that CI rejects.
- Explanation: Before this ruling the two copies were maintained by hand and had already diverged in 39 places, each side missing capabilities of the other. The union of both sides now lives in the canonical source; no capability was deleted. A generated, hash-pinned mirror keeps CreatorBot-Products building independently and offline (its Dockerfiles copy the shared trees) while making manual duplication impossible to land silently.
- Exception: Explicit exception under this law, approved by the court above on 2026-12-31. Reason: physically deleting the mirror today requires renaming the three Go modules to real repository paths, rewriting imports in about 1900 consumer files (including identity, payment and group A/B bots outside this part's scope), changing every go.mod and Dockerfile, and tying the independent and Docker builds of CreatorBot-Products to network downloads and, if a repository becomes private, to a token; webkit likewise has no published npm package. Compensating control: one canonical source, generated mirror only, sha256 manifest identical in both repositories, CI verification in both repositories and cross-repository comparison in CreatorBot CI. Maximum duration and review date: this exception expires on 2027-01-31; at review the mirror is either physically removed by the module-rename change with the owner's decision, or this exception is renewed by a new court ruling. After the review date without renewal, the law applies in full.
- Test: `python3 scripts/shared-mirror.py verify` passes in both repositories and `check` proves the 1012 mirrored files identical; a hand edit on either side fails verification. Go vet and tests of kit, platform-contracts and platform-sdk-go pass in both repositories, and a consumer module in each repository still builds. Search for duplicated shared capability and prove every part uses the one shared source.
