# ScreenKit — Google Play edition

**Independent Android release candidate, NOT submitted/approved.** The original GitHub app stays at the repository root. Start with [the edition comparison](../README_EDITIONS.md).

## Layout and identity

Open **this directory** in Android Studio, not the repository root. It has its own app, Gradle configuration, vendored transport, tests, privacy UI and publishing documents. No source sets/project directories import root code. There is no automated feature sync.

- Release package: `com.screenkit.screenrecorder.play` (confirm before the first upload; changing it later creates another app).
- Play debug package: `com.screenkit.screenrecorder.play.debug`.
- Initial version: `1.0.0`, code `1`; separate from GitHub `2.2.2` / code `13`.
- Android min 24 / target and compile 36. JDK 17, **Gradle 8.11.1**, AGP 8.10.1.
- Both editions can coexist. Existing GitHub installs/settings are not upgraded/migrated by this package.

## Kept and removed

Kept: normal screen/camera capture, audio modes, Facecam/Flip, fixed bubble, brush/local touch feedback, crop, video trimming/GIF/frames, and **RTMPS-only** live screen broadcasting using manual credentials.

Removed from sources and manifest: VPN/DNS filtering, cross-app ad actions, accessibility automation/macros, long screenshots, protected-content bypass/web browser/root-shell capture, external APK updater/counters. Creator tools and shake/global-key shortcuts are deferred for a smaller first release. User interfaces are organized into Capture, Library, Live and Settings. Floating controls are opt-in. There are no app accounts, monetization SDKs, automatic cloud backups or OAuth integrations.

## Verify/build locally

Install SDK platform 36/build tools 36.0.0 and JDK 17. Use a trusted Gradle 8.11.1 installation (or generate a wrapper with that version locally).

```sh
# from repository root
python3 playstore/scripts/check_policy.py
python3 playstore/scripts/update_comparison.py --check
cd playstore
gradle --no-daemon :stream-common:testDebugUnitTest :stream-rtmp:testDebugUnitTest :app:testDebugUnitTest :app:assembleDebug :app:bundleRelease :app:lintRelease
python3 scripts/check_bundle.py app/build/outputs/bundle/release/app-release.aab
```

With no signing settings, `bundleRelease` deliberately produces an **unsigned** optimized AAB for analysis—not an upload-ready bundle. Debug APKs are not production artifacts. New CI **Play Store edition** builds/tests only this folder and never replaces GitHub release APKs. **Edition comparison** catches stale documentation when either source tree changes.

## Configure a real release

Do not put signing files/passwords in Git or chat. Configure these as environment variables, or private local Gradle properties (not tracked `gradle.properties`):

- `PLAY_UPLOAD_STORE_FILE`: absolute path to your upload keystore.
- `PLAY_UPLOAD_STORE_PASSWORD`, `PLAY_UPLOAD_KEY_ALIAS`, `PLAY_UPLOAD_KEY_PASSWORD`.
- `PLAY_PUBLISHER_NAME`: actual publisher identity.
- `PLAY_SUPPORT_EMAIL`: monitored contact address.
- `PLAY_PRIVACY_POLICY_URL`: real public HTTPS policy page matching the app and publisher.
- `PLAY_REQUIRE_SIGNING=true`: fail closed when required signing/publication configuration is missing.

```sh
# After configuring the values securely; this example contains no keys or passwords.
python3 scripts/check_release_ready.py --signing-candidate
PLAY_REQUIRE_SIGNING=true gradle --no-daemon :app:bundleRelease :app:lintRelease
jarsigner -verify app/build/outputs/bundle/release/app-release.aab
python3 scripts/check_bundle.py app/build/outputs/bundle/release/app-release.aab
```

Configure **Play App Signing** in your own Console, retaining your upload key backup. Do not use a debug keystore. The optional manual **Play signed bundle** workflow uses a protected `google-play-release` environment, repository/environment secrets and variables; no Play upload occurs automatically. All readiness attestations default false. The signing-candidate gate requires confirmed identity, contact and a hosted policy; the full submission gate also requires signed-device testing and store declarations. Never mark an attestation true without completing the underlying work.

## Owner gates before publication

See [RELEASE_CHECKLIST.md](publishing/RELEASE_CHECKLIST.md). Still required: developer account and verification, real publisher/contact details, hosted privacy policy, signed release configuration, final icons/feature graphic and **real device screenshots**, physical-device regression/testing-track evidence, Console Data safety/content/foreground-service declarations, production access if required, and Google review. No review outcome or timeline is guaranteed.

The existing vector launcher icon is not a finished Play listing asset pack. No screenshots have been fabricated. Signed artifacts/keystores are not included in this folder.

## Porting and security maintenance

Read [PORTING.md](PORTING.md). Runtime transport licenses/notices are in `app/src/main/assets/third_party_notices.txt` and `third_party/rootencoder/`. Root and Play snapshots must both receive relevant security fixes; updates in one do not flow to the other automatically. This trade-off is intentional to keep the Play edition controlled and reproducible.
