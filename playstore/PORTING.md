# Selective Port Log & Process

## Initial Fork Baseline

- **Upstream Source:** GitHub Edition `v2.2.2`, commit `1f22c4f8a4ec61c73a25110e5ed8017c81fa99ca`
- **Summary:** Copied an isolated source snapshot into `playstore/`, including the v2.2.2 bubble touch-dispatch hotfix and RootEncoder TLS/logging security patches, without modifying root `app/` sources. Removed Play-excluded modules (VPN ad filter, accessibility automation, web bypass, in-app updater), introduced an independent package ID (`com.screenkit.screenrecorder.play`), targeted API 36, added privacy/publication configuration, and enforced RTMPS-only streaming.

---

## Mandatory Checklist for Future Ports

Every selective port from the root GitHub edition into `playstore/` must use a dedicated PR and record:

1. **Source Provenance:** Upstream commit hash and description of the feature or fix.
2. **File Inventory:** Exact files copied or adapted, including Gradle dependencies, resources, and `AndroidManifest.xml` changes.
3. **Policy & Security Review:** Impact on Android permissions, Data Safety disclosures, Play policy compliance, and transport/storage security.
4. **Verification Evidence:** Automated unit/lint/policy tests run and CI build link, plus separate physical-device test results.
5. **Documentation Sync:** Updated user-facing behavior/limitations in `playstore/edition.json`, regenerated `README_EDITIONS.md` (via `python3 playstore/scripts/update_comparison.py`), and updated publishing/privacy docs.
6. **Release Metadata:** Incremented `versionCode`/`versionName` (when releasing) and any required Play Console declaration updates.

## Porting Rules

- **Never** blanket-copy `app/` over `playstore/`.
- **Never** reintroduce excluded capabilities behind hidden toggles, dynamic modules, or remote flags.
- **Never** assume an existing Play Console declaration covers newly added permissions or foreground service behaviors.
- **Security fixes are mandatory:** Whenever a vulnerability or crash fix is discovered in either edition, assess both snapshots and document whether each requires the patch.
