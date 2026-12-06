# Google Play submission checklist — NOT completed

## Automated preparation (run independent Play CI)
- [ ] Tests pass, including Android-framework bubble gesture regression tests.
- [ ] Optimized `bundleRelease`, debug APK and `lintRelease` succeed.
- [ ] Source capability/isolation and comparison freshness checks pass.
- [ ] Bundle native-library ELF alignment/64-bit checks pass. Test installation on a 16KB device/emulator if native code is present.
- [ ] Review the merged manifest/APK Analyzer output and every lint warning; source checks alone cannot inspect transitive SDK behavior.

## Owner identity, keys and documents
- [ ] Confirm `com.screenkit.screenrecorder.play`, title and version before first upload. This is a different product identity from the GitHub APK.
- [ ] Create/verify the appropriate Play Console developer account. Pay Google's fee through Console only.
- [ ] Set real publisher name, monitored support email and HTTPS privacy URL. Review `privacy-policy.html` and publish it under your control; placeholder text is not a valid public policy.
- [ ] Configure secure upload signing and Play App Signing; back up keys privately. No credentials in Git/chat.
- [ ] Configure a protected `google-play-release` CI environment if using the manual signing workflow.
- [ ] Build a signed testing candidate using `check_release_ready.py --signing-candidate`; install/test it through internal testing. Then complete the full readiness checklist before production.

## Real-device acceptance (record model/Android/version/result)
- [ ] Fresh install: no automatic camera/mic/overlay permission bombardment. Deny every permission without a crash.
- [ ] Bubble: immediate drag, both edges, expand/drag/cancel, X dismissal, rapid re-touch, rotation, screen lock and OEM overlays on Android 14/15/16.
- [ ] Capture: full/crop screenshots, silent/mic/device/mixed MP4, pause/resume, long session, low storage, interrupted capture and save destination.
- [ ] Protected surface stays protected. No root/secure-setting prompts or blocked-content fallback.
- [ ] Camera recording and Facecam/Flip with screen recording; camera occupied/no front camera/background transitions.
- [ ] Media tools: trim/GIF/PNG, cancellation and large-file memory use. Files can be found/deleted in the gallery or selected folder.
- [ ] Streaming: actual permitted RTMPS destination, key handling, mute/end, connection failure, privacy confirmation and consent cancellation. No false OAuth/account-connected claim.
- [ ] Android 15/16 edge-to-edge, large fonts, tablets, navigation insets, 16KB page-size devices where applicable.
- [ ] Foreground notifications have reliable stop actions; projection revocation stops sharing; closing floating controls honors the opt-out.
- [ ] No unexpected background network requests, analytics, VPN/accessibility capability or external APK updater.

## Listing and Console declarations
- [ ] Final 512x512 Play icon and 1024x500 feature graphic prepared from owned assets; verify current Console specifications.
- [ ] Actual device screenshots (not mockups claiming unimplemented behavior). At least the phone form factor you support; check Console's current asset requirements.
- [ ] Review title/short/full description under `en-US/`; support/contact/privacy links work.
- [ ] Complete Data safety using `DATA_SAFETY.md` and final artifact/SDK behavior, not assumptions.
- [ ] Complete content rating, target audience, ads declaration, app access/reviewer instructions.
- [ ] Explain mediaProjection, microphone, camera and specialUse foreground services and upload accessible demo videos showing user start/stop.
- [ ] No Accessibility/VPN declarations should be triggered by this source manifest; if Console detects them, inspect the merged artifact rather than answering inaccurately.
- [ ] Current target API and technical requirements rechecked at submission time (this candidate targets 36).
- [ ] Internal testing, applicable closed testing and production access completed. New personal accounts may need 12 continuously opted-in testers for 14 days; verify your actual Console requirements.
- [ ] Run `python3 scripts/check_release_ready.py` with all attestations truthful before submitting for production review. Approval is not guaranteed and is not performed by CI.

## After publishing
Monitor Android vitals/ANRs, user reports and policy messages. Keep GitHub and Play security patches tracked separately in PORTING.md. Increment Play versionCode for every uploaded update. Do not add excluded capabilities remotely after review.

## Official reference pages (recheck for changes)
- https://support.google.com/googleplay/android-developer/answer/11926878 (target API)
- https://support.google.com/googleplay/android-developer/answer/9859348 (release and signing)
- https://support.google.com/googleplay/android-developer/answer/14151465 (personal-account tests)
- https://support.google.com/googleplay/android-developer/answer/13392821 (foreground-service declarations)
- https://support.google.com/googleplay/android-developer/answer/10788890 (Console requirements)
- https://support.google.com/googleplay/android-developer/answer/17492799 (technical quality)
