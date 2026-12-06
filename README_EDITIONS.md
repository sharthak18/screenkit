# ScreenKit editions — living comparison

**Status:** Release candidate preparation; NOT submitted or approved. Signing, publisher details, hosted privacy URL, real-device testing and store assets remain owner gates.

## Two independent products in one repository

- **GitHub/experimental app:** root `app/`, `third_party/`, Gradle files and existing APK workflow. Left in place.
- **Google Play edition:** `playstore/` only. Open/build that folder as its own Gradle project. It does not link to the root app or root dependencies.
- Play was forked from GitHub **2.2.2**, commit `1f22c4f8a4ec61c73a25110e5ed8017c81fa99ca`. Play starts at **1.0.0 / code 1** with its own release sequence.
- A change to the GitHub app is **not** automatically a Play change. Port selected changes deliberately, review policy/privacy implications and test both editions.
- [Play build and signing guide](playstore/README.md) · [Submission checklist](playstore/publishing/RELEASE_CHECKLIST.md) · [Port log](playstore/PORTING.md)

## What is here, there, missing, and how it works

| Feature | GitHub edition | Play edition | Behavior / limitation / reason |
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

## How to move a change to Play

1. Build/test it in the root app first. Record its source commit.
2. Decide whether it belongs in Play. Review permissions, network data, store policy and user-facing claims. Never copy restricted capabilities merely hidden from review.
3. Copy/adapt only the required files into `playstore/`; do not replace the folder with a new blanket copy of `app/`.
4. Update Play tests, version code/name when releasing, `edition.json`, publishing/privacy docs and `PORTING.md`.
5. Run `python3 playstore/scripts/check_policy.py`, then `python3 playstore/scripts/update_comparison.py`.
6. Run the independent Play CI including optimized release bundle/lint. Complete real-device checks before submission. Test root separately if it changed.

## How this README stays current

The matrix above is curated in `playstore/edition.json`; the following fingerprints are generated. CI rejects a stale generated comparison after source changes. A fingerprint is not semantic feature detection: the developer must still update the matrix truthfully. Run the generator after editing either edition, and commit both the inventory and README.

| Inventory | Source files | SHA-256 tree fingerprint |
|---|---:|---|
| Current GitHub source | 187 | `f38d7152abd65a1a4f60b714ac4a02999b37e4e2547ac13c0893f5bb36104bc4` |
| Current Play source | 170 | `38a72ecbcfff11f6c45ebe3854b0f1ab39ffe6cf6971f77a333074eacb24bb6f` |

Baseline hashes for individual upstream files are in `playstore/upstream-snapshot.json`; they are provenance, not a sync instruction. Publishing checklists distinguish automated checks from owner/device/Console work. **Nothing is described as Google-approved until it has actually been approved.**
