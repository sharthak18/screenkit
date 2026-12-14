# Google Play Submission Checklist

> **Current Status:** **NOT completed** — automated CI checks pass on unsigned builds, but owner identity, signing, real-device validation, and Play Console declarations remain open.

---

## 1. Automated Preparation (Independent Play CI)

- [ ] All unit tests pass, including Android-framework bubble gesture/lifecycle regression tests (`:stream-common:testDebugUnitTest`, `:stream-rtmp:testDebugUnitTest`, `:app:testDebugUnitTest`).
- [ ] Optimized `bundleRelease`, `assembleDebug`, and `lintRelease` succeed.
- [ ] Source boundary (`check_policy.py`) and edition comparison freshness (`update_comparison.py --check`) checks pass.
- [ ] Bundle native-library ELF 16KB alignment and 64-bit presence checks pass (`check_bundle.py`). Test on a 16KB page-size device/emulator if native libraries are bundled.
- [ ] Merged `AndroidManifest.xml`, APK Analyzer output, and all lint warnings reviewed manually (source checks alone cannot inspect transitive SDK manifests).

## 2. Owner Identity, Keys & Legal Documents

- [ ] Confirm package ID (`com.screenkit.screenrecorder.play`), app title, and initial version before first upload.
- [ ] Create and verify the Google Play Console developer account (pay registration fee directly in Console).
- [ ] Configure real `PLAY_PUBLISHER_NAME`, monitored `PLAY_SUPPORT_EMAIL`, and hosted `PLAY_PRIVACY_POLICY_URL` (publish `publishing/privacy-policy.html` after replacing all placeholders).
- [ ] Configure upload keystore signing and Play App Signing; back up keys offline. Never commit credentials to Git or chat.
- [ ] Configure a protected `google-play-release` CI environment if using the manual signed-bundle workflow.
- [ ] Validate signing readiness (`python3 scripts/check_release_ready.py --signing-candidate`) and test the signed candidate via Play Internal Testing before production readiness checks.

## 3. Real-Device Acceptance Testing

Record device model, Android version, and test outcome for each item:

- [ ] **Fresh Install & Permissions:** No automatic camera/mic/overlay permission prompts on launch; denying every permission never crashes.
- [ ] **Floating Bubble:** Immediate drag, left/right edge docking, expand/drag/cancel, `✕` target dismissal, rapid re-touch, rotation, screen lock, and OEM overlays on Android 14/15/16.
- [ ] **Capture & Audio:** Full/crop screenshots; silent, mic, device, and mixed MP4 recording; pause/resume; long session; low storage; interrupted capture; and custom save destinations.
- [ ] **Protected Content:** `FLAG_SECURE` surfaces remain protected with no root, secure-setting, or bypass prompts.
- [ ] **Camera & Facecam:** Camera-file recording and Facecam/Flip during screen recording; camera-busy, single-camera, and background transitions.
- [ ] **Video Studio:** MP4 trim, GIF export, PNG frame extraction, cancellation, and large-file memory stability; saved files appear and delete cleanly in gallery/folder.
- [ ] **RTMPS Live Streaming:** Permitted RTMPS test destination, in-memory key handling, mute/end, connection failure recovery, privacy confirmation, and consent cancellation. No false OAuth/account-connected claims.
- [ ] **Display & Page Size:** Android 15/16 edge-to-edge insets, large font scaling, tablets, gesture navigation, and 16KB page-size devices where applicable.
- [ ] **Service Lifecycle:** Foreground notifications reliably stop sessions; projection revocation stops sharing; closing floating controls honors opt-out.
- [ ] **Network & Boundary Audit:** No unexpected background network requests, analytics, VPN/accessibility services, or external APK updater behavior.

## 4. Store Listing & Play Console Declarations

- [ ] Prepare owned `512×512` Play icon and `1024×500` feature graphic matching current Console specifications.
- [ ] Capture real-device screenshots from the signed Play edition (no experimental-edition UI or unimplemented claims).
- [ ] Review `en-US/` title, short description, full description, and release notes; verify live support and privacy URLs.
- [ ] Complete **Data Safety** using [DATA_SAFETY.md](DATA_SAFETY.md) and verified final build/SDK behavior.
- [ ] Complete **Content Rating**, **Target Audience**, **Ads Declaration**, and **App Access** reviewer instructions.
- [ ] Submit **Foreground Service** declarations (`mediaProjection`, `microphone`, `camera`, `specialUse`) with accessible demo videos showing user-initiated start and stop.
- [ ] Confirm no Accessibility or VPN declarations are triggered by the merged manifest (inspect merged artifact if flagged).
- [ ] Verify current Play target API (`targetSdk = 36`) and technical quality requirements at submission time.
- [ ] Complete Internal Testing, required Closed Testing (e.g., 12 opted-in testers for 14 continuous days for new personal accounts, if applicable), and Production Access.
- [ ] Run `python3 scripts/check_release_ready.py` with all truthful attestations before submitting for production review.

## 5. Post-Publication Maintenance

Monitor Android Vitals/ANRs, user feedback, and Play Console policy notices. Track security patches across both editions in [PORTING.md](../PORTING.md), increment `versionCode` for every upload, and never introduce excluded capabilities remotely after review.

## Official Google Play Reference Links

- [Target API level requirements](https://support.google.com/googleplay/android-developer/answer/11926878)
- [App signing & release management](https://support.google.com/googleplay/android-developer/answer/9859348)
- [App testing requirements for new personal developer accounts](https://support.google.com/googleplay/android-developer/answer/14151465)
- [Foreground service types & declarations](https://support.google.com/googleplay/android-developer/answer/13392821)
- [Play Console policy & metadata requirements](https://support.google.com/googleplay/android-developer/answer/10788890)
- [Android technical quality guidelines](https://support.google.com/googleplay/android-developer/answer/17492799)
