# ScreenKit Editions — Feature & Architecture Comparison

> **Release Status:** Release candidate preparation; NOT submitted or approved. Signing, publisher details, hosted privacy URL, real-device testing and store assets remain owner gates.

## Two Independent Products in One Repository

- **GitHub / Experimental Edition:** Root `app/`, `third_party/`, Gradle configuration, and existing APK release workflow.
- **Google Play Edition:** Self-contained inside `playstore/`. Open and build `playstore/` as its own Gradle project; it does not link to root `app/` or root dependencies.
- **Fork Baseline:** Branched from GitHub Edition **2.2.2** (commit `1f22c4f8a4ec61c73a25110e5ed8017c81fa99ca`). The Play Edition starts at **1.0.0 (versionCode 1)** with an independent release sequence.
- **Selective Porting:** Changes in the GitHub Edition do **not** flow automatically to Play. Port selected changes deliberately after reviewing Play policy, permissions, and privacy disclosures, and validate both editions independently.

**Related Play Documentation:** [Play Build & Signing Guide](playstore/README.md) · [Submission Checklist](playstore/publishing/RELEASE_CHECKLIST.md) · [Selective Port Log](playstore/PORTING.md)

## Feature & Capability Matrix

| Feature / Tool | GitHub Edition | Play Edition | Behavior, Limitations & Rationale |
|---|---|---|---|
| Screen recording / pause / resume | Included | Included | User-approved MediaProjection; protected content is not circumvented. |
| Full and cropped screenshots / recording | Included | Included | Normal Android capture; OpenGL used only for cropping. |
| Camera recording, floating Facecam / Flip | Included | Included | Camera permission on use; camera-file recording must stop before flip. |
| Floating bubble drag crash fix | 2.2.2 hotfix | Ported | Tokenized gesture lifecycle; API 28/34 framework regression tests retained. |
| Audio: silent / microphone / device / mixed | Included | Included | Playback capture requires Android 10+ and the source app must allow it. |
| Video trimming / GIF / PNG frames | Included | Included | On-device tools on saved captures; real-device export tests still required. |
| Go Live / platform chooser | RTMP and RTMPS | RTMPS only | Manual server and key. YouTube/Facebook/TikTok hand-off is not account linking. |
| One-tap OAuth account linking | Missing | Missing | No registered OAuth integration or token storage has been added. |
| Brush and touch feedback | Includes system-setting attempts | Local UI touch feedback only | Play does not request accessibility or change Android secure/system settings. |
| Long scrolling screenshots | Approximate three-frame stitch | Omitted | Depends on accessibility scrolling; held out of first Play scope. |
| Auto click / scroll / macros / profiles / jitter / color triggers | Included; partly experimental | Removed | No automation source, accessibility service, related manifest declarations or settings. |
| Smart playback / ad actions | Experimental opt-in | Removed | No cross-app ad-control handling in Play. |
| DNS VPN ad filtering | Experimental opt-in | Removed | No VPN service, DNS proxy or blocklist shipped in Play. |
| Protected-content bypass / web browser / root-shell fallback | Legacy experimental code present | Removed | Not hidden behind a switch; sources and entry points are absent. |
| Magnifier / teleprompter / watermark / shake-key stops | Included; Zoom not in bubble | Deferred | Scope reduction, not a statement that all these features are prohibited. |
| GitHub APK updater / download counters | Included | Removed | No external APK installation/update flow or fabricated counters in Play. |
| UI organization / permission onboarding | All-in-one experimental app | Capture / Library / Live / Settings | Play requests capabilities on use; floating controls remain off until enabled. |
| Privacy and support | Feature-specific disclosures | In-app privacy + configurable publisher/contact/URL | Public policy template and Data safety worksheet still require owner review. |
| Ad monetization / app accounts | Not integrated | Not integrated | No advertising SDK, purchases, app sign-in or account database. |
| iOS companion | Separate ios/ project | Not copied | Google Play folder contains Android only. |
| Build / package identity | Debug APK; com.screenkit.screenrecorder | AAB; com.screenkit.screenrecorder.play | Play debug adds .debug. Both editions can coexist; no automatic settings migration. |
| Android target / minimum | Target 34 / min 24 | Target 36 / min 24 | Play uses its own AGP 8.10.1 and Gradle 8.11.1; target migration needs device validation. |
| Release signing / publishing | GitHub debug-signed APK release | Unsigned CI bundle + guarded manual upload-key build | No automatic Play upload or credentials in source. AAB existence is not approval. |
| Dependencies | Root third_party snapshot | Independent playstore/third_party snapshot | No ../ source imports; security fixes must be ported explicitly to both. |
| Validation | Unit / Robolectric CI; limited device coverage | Independent tests / lint / source policy / AAB ELF checks | See Play Store edition CI. Real phone tests and Play review are NOT substituted. |

## Selective Porting Workflow

1. Implement and test the change in the root GitHub Edition first, and record the source commit hash.
2. Evaluate Play suitability: review required permissions, network data handling, Play policy compliance, and user-facing claims. Never port restricted capabilities behind hidden toggles.
3. Copy or adapt only the required files into `playstore/`; never overwrite `playstore/` with a blanket copy of `app/`.
4. Update Play unit tests, `versionCode`/`versionName` (when releasing), `playstore/edition.json`, publishing/privacy docs, and `playstore/PORTING.md`.
5. Run `python3 playstore/scripts/check_policy.py` followed by `python3 playstore/scripts/update_comparison.py`.
6. Run the independent Play CI suite (unit tests, `bundleRelease`, `lintRelease`), complete physical-device verification, and test the root edition separately if modified.

## Keeping This Document Current

The feature matrix above is curated in `playstore/edition.json`, while the source tree fingerprints below are generated automatically. CI fails if this comparison becomes stale after source changes. Because a SHA-256 fingerprint does not verify semantic feature descriptions, maintainers must keep `playstore/edition.json` accurate and commit both files together.

| Source Tree | Tracked Files | SHA-256 Fingerprint |
|---|---:|---|
| GitHub Edition (`app/`, `third_party/`, root Gradle) | 187 | `4298254aa5f7b828e3fb59d11504d928a79ebc226d4d4b021fd5e845cdbf2bed` |
| Play Edition (`playstore/app/`, `playstore/third_party/`, Play Gradle) | 172 | `7a1ffabd328d0d256fea5261d411c3f35128960007c10723fa49c200607c84b5` |

Per-file baseline hashes in `playstore/upstream-snapshot.json` record provenance only and are not a sync instruction. Publishing checklists separate automated checks from owner, device, and Play Console tasks. **No capability or build is described as Google-approved until actual Play Console approval is granted.**
