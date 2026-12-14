# ScreenKit — Google Play Edition

> **Status:** Independent Android release candidate — **NOT submitted or approved**. The full-featured GitHub edition remains at the repository root. Start with the [Edition Feature Comparison](../README_EDITIONS.md).

---

## Project Layout & Package Identity

Open **`playstore/`** directly in Android Studio (not the repository root). It is a self-contained Gradle project with its own app module, vendored RootEncoder transport, unit tests, privacy UI, and Play publishing documentation. No source sets import root `app/` code, and there is no automatic feature sync.

| Property | Value |
|---|---|
| **Release Application ID** | `com.screenkit.screenrecorder.play` *(confirm before first upload; changing it later creates a separate Play listing)* |
| **Debug Application ID** | `com.screenkit.screenrecorder.play.debug` |
| **Version** | `1.0.0` (`versionCode = 1`) — independent from GitHub `2.2.2` (`versionCode = 13`) |
| **SDK / Toolchain** | `minSdk = 24`, `targetSdk = 36`, `compileSdk = 36`, JDK 17, Gradle `8.11.1`, AGP `8.10.1` |
| **Coexistence** | Can be installed alongside the GitHub edition; no automatic settings migration occurs. |

---

## Included, Removed & Deferred Tools

### Included Tools & Capabilities

- **Capture Tab (`ScreenCaptureService`, `CameraCaptureService`):** Full-screen and cropped screen recording (with Pause/Resume), full and cropped PNG screenshots, camera recording, floating **Facecam** (`116dp × 154dp`) with **Flip** (blocked during active camera-file recording), and 4-mode 48 kHz AAC audio (**Mute**, **Mic**, **Device** on Android 10+, **Mix**).
- **Floating Bubble (`FloatingOverlayService`):** Opt-in `42dp` messenger-style floating bubble with the v2.2.2 tokenized gesture crash fix, **Brush** annotation overlay, and local-only **Touch** feedback.
- **Library Tab (`VideoStudioDialog`):** On-device post-capture tools for **MP4 Trimming**, **Animated GIF Maker**, and **PNG Frame Extraction**.
- **Live Tab (`LiveStreamSession`):** **RTMPS-only** screen broadcasting (`rtmp://` cleartext rejected) with manual server URL and stream key entry, plus YouTube, Facebook, TikTok, and Custom platform guidance.
- **Settings Tab (`PlayPrivacyCard`):** On-use permission onboarding, custom save destinations (MediaStore, SD card, SAF), and in-app privacy/support links.

### Removed or Deferred

- **Removed from source & manifest:** DNS VPN ad filtering (`AdBlockVpnService`), cross-app smart playback/ad actions, Accessibility automation/macros/auto-click/auto-scroll (`ScreenKitAutoService`), long scrolling screenshots, protected-content bypass/web browser/root-shell fallback (`WebCaptureActivity`, `BlackScreenBypass`), and GitHub APK updater/download counters (`UpdateAndStatsManager`).
- **Deferred from initial Play scope:** Magnifier loupe, teleprompter, creator watermark badge, and shake/volume-down emergency stop.
- **Not integrated:** App accounts, OAuth token storage, ad monetization SDKs, and automatic cloud backups (`allowBackup = false`).

---

## Local Verification & Build

Install Android SDK Platform 36, Build-Tools `36.0.0`, JDK 17, and Gradle `8.11.1`.

```bash
# From repository root: verify source boundaries and comparison freshness
python3 playstore/scripts/check_policy.py
python3 playstore/scripts/update_comparison.py --check

# From playstore/: run unit tests, debug APK, unsigned release AAB, and release lint
cd playstore
gradle --no-daemon :stream-common:testDebugUnitTest :stream-rtmp:testDebugUnitTest :app:testDebugUnitTest :app:assembleDebug :app:bundleRelease :app:lintRelease

# Verify AAB ELF alignment and 64-bit libraries
python3 scripts/check_bundle.py app/build/outputs/bundle/release/app-release.aab
```

> **Note:** Without signing properties, `bundleRelease` produces an **unsigned** optimized AAB for analysis—not an upload-ready bundle. Debug APKs are for testing only. Play CI builds and tests only `playstore/` and never replaces GitHub release APKs.

---

## Configuring a Signed Release Candidate

Never commit keystores, passwords, or private signing details to Git or chat. Supply them via environment variables or untracked local Gradle properties:

| Variable | Purpose |
|---|---|
| `PLAY_UPLOAD_STORE_FILE` | Absolute path to your upload keystore (`.jks` / `.p12`) |
| `PLAY_UPLOAD_STORE_PASSWORD` | Keystore password |
| `PLAY_UPLOAD_KEY_ALIAS` | Upload key alias |
| `PLAY_UPLOAD_KEY_PASSWORD` | Key password |
| `PLAY_PUBLISHER_NAME` | Verified publisher / developer name |
| `PLAY_SUPPORT_EMAIL` | Monitored user support email address |
| `PLAY_PRIVACY_POLICY_URL` | Hosted `https://` privacy policy URL matching the app and publisher |
| `PLAY_REQUIRE_SIGNING=true` | Fails closed if any signing or publisher setting is missing |

```bash
# Validate signing-candidate readiness, build signed AAB + lint, and verify signatures
python3 scripts/check_release_ready.py --signing-candidate
PLAY_REQUIRE_SIGNING=true gradle --no-daemon :app:bundleRelease :app:lintRelease
jarsigner -verify app/build/outputs/bundle/release/app-release.aab
python3 scripts/check_bundle.py app/build/outputs/bundle/release/app-release.aab
```

Enable **Play App Signing** in Google Play Console and back up your upload key securely. Do not use a debug keystore. The optional manual **Play signed bundle** workflow uses a protected `google-play-release` environment and never uploads automatically to Play Console. All readiness attestations in `publishing/readiness.json` default to `false` and must only be marked `true` after completing the underlying work.

---

## Owner Gates Before Publication

See [RELEASE_CHECKLIST.md](publishing/RELEASE_CHECKLIST.md) for the complete pre-submission checklist, including:

- Google Play Console developer account verification
- Final publisher name, support email, and hosted HTTPS privacy policy
- Upload signing configuration and physical-device regression testing
- Final 512×512 icon, 1024×500 feature graphic, and real-device Play Store screenshots
- Console Data Safety, Content Rating, and Foreground Service declarations + demo videos
- Internal/closed testing tracks and Google Play review

---

## Porting & Security Maintenance

Read [PORTING.md](PORTING.md) before porting changes between editions. Runtime third-party notices live in `app/src/main/assets/third_party_notices.txt` and `playstore/third_party/rootencoder/`. Security fixes must be evaluated and applied explicitly to **both** the root and Play snapshots.
