# ScreenKit for iPhone & iPad — `1.0.0` (Build `1`)

A native **SwiftUI** app for **iOS 17.0+** paired with a **ReplayKit Broadcast Upload** extension (`ScreenKitBroadcast`). This is an independent Apple-platform implementation, not an Android APK conversion (Android GitHub Edition is at `v2.2.2`).

---

## Tools & Implemented Capabilities

| Tool / Area | Description | Primary Use Cases |
|---|---|---|
| **In-App Recorder (`RecordingModel`)** | ReplayKit in-app recording with optional microphone capture, live timer, and local MP4 output. *(Records ScreenKit itself only, not other apps.)* | Recording in-app demos or tutorials directly inside ScreenKit. |
| **Media Library (`MediaLibrary` / `PhotoVideoPicker`)** | Imports selected movies via the system Photos picker (no full-library permission required) or Files, supports sharing and deletion, and exports back to Photos with add-only consent. | Importing Control Center screen recordings from other apps and managing saved clips. |
| **Video Studio (`StudioView` / `VideoTools`)** | On-device preview, MP4 trim & re-encode, **PNG Frame Extractor**, and **Animated GIF Maker** (up to `15s`, `10 fps`, `480px`). | Trimming Control Center recordings, grabbing still thumbnails, and exporting lightweight GIFs. |
| **Go Live Broadcaster (`LiveModel` / `SampleHandler`)** | System-wide ReplayKit screen broadcasting (including other apps) to a single RTMP/RTMPS destination via `HaishinKit` (`2.1.0`) and `Logboard` (`2.5.0`). Supports YouTube, Facebook, and Custom presets, `480p`/`720p`, `24`/`30` fps, `500–6000 kbps`, and Device/Mic/Mixed audio. | Live streaming mobile gameplay or app walkthroughs from iPhone/iPad to RTMP/RTMPS ingest servers. |

### Pipeline & Safety Safeguards

- Pre-encode rotation and scaling (`ReplayVideoScaler`), bounded sample queues, and pixel-buffer pooling.
- Sanitized error reporting, zero payload logging, timeout/disconnection cleanup, and no silent auto-reconnection.

### Scope Differences from Android

This initial iOS release does **not** claim Android parity. There is no cross-app auto-clicker/macros, floating windows over other apps, color triggers, protected-content bypass, or system-wide auto-scrolling. Simultaneous local MP4 recording while live broadcasting, pause/resume for local MP4s, and camera capture UI are not included. Use iOS Control Center screen recording to capture other apps, then import the video into ScreenKit's Library/Studio.

---

## Building on macOS

**Requirements:** Xcode **16+** (Swift 6 compiler), iOS 17+ SDK/device, and XcodeGen **2.42+**. *(App sources use Swift 5 language mode; pinned transport dependencies require Swift 6 tooling.)*

```bash
brew install xcodegen
./ios/scripts/generate.sh
open ios/ScreenKit.xcodeproj
```

- Project configuration lives in [`project.yml`](project.yml); the generated `.xcodeproj` is git-ignored—do not make `.xcodeproj`-only edits.
- Transport dependencies are pinned to `HaishinKit 2.1.0` and `Logboard 2.5.0` (BSD-3-Clause notices are bundled in `ScreenKit/ThirdPartyNotices.txt`).

### Signing & Provisioning (Required for Physical Devices)

1. Select your Apple Development Team for **both** targets (`ScreenKit` and `ScreenKitBroadcast`) in Xcode, or set `DEVELOPMENT_TEAM` in local XcodeGen settings.
2. Register unique bundle IDs with the extension nested under the app ID (e.g., `com.yourname.screenkit` and `com.yourname.screenkit.broadcast`).
3. Update `PRODUCT_BUNDLE_IDENTIFIER`, `SCREENKIT_BROADCAST_ID`, `SCREENKIT_APP_GROUP`, and `SCREENKIT_KEYCHAIN_GROUP` in [`project.yml`](project.yml).
4. Enable the **same App Group** and **Keychain Sharing access group** on both targets and provisioning profiles (keep `$(AppIdentifierPrefix)` in the Keychain group).
5. Regenerate, select a physical iPhone or iPad, and build/run. For TestFlight or App Store distribution, archive and sign with your Apple Developer account.

> **No Universal Unsigned IPA:** iOS broadcast extensions require App Groups and Keychain Sharing (typically paid Apple Developer Program membership). Free personal-team signing cannot replace full extension provisioning. Never commit signing certificates, provisioning profiles, or Apple credentials to Git.

---

## Using Go Live

1. Create a private or unlisted test broadcast on your streaming platform.
2. Paste the **Server URL** and **Stream Key** separately into ScreenKit (`rtmps://` preferred).
3. Select quality and audio mode, review the privacy warning, and tap **Prepare broadcast**.
4. Tap Apple's system broadcast picker, choose **ScreenKit Live**, toggle the microphone if needed, and tap **Start Broadcast**.
5. Confirm the stream preview on your platform dashboard (a connected encoder does not automatically make a broadcast public).
6. Stop via iOS's red recording indicator, Control Center, or ScreenKit's **End** button.

### Credential & Security Model

- Because iOS app extensions run in a separate process, the one-time stream key is passed via a shared Keychain item (`WhenUnlockedThisDeviceOnly`) and deleted immediately upon consumption or cancellation.
- Broadcast configurations expire after **5 minutes**; unused expired items are purged on the next app refresh or extension attempt.
- Shared destination/status JSON is excluded from backups and never contains the stream key.
- Uses Apple's secure networking for RTMPS (no trust-all verifier), and transport log appenders discard messages to prevent key leakage.
- Microphone access is governed by iOS; device/app audio and DRM restrictions are enforced by source apps and the OS.

---

## Validation

```bash
swift test --package-path ios/ScreenKitCore
xcodebuild -project ios/ScreenKit.xcodeproj -scheme ScreenKit \
  -destination 'generic/platform=iOS' CODE_SIGNING_ALLOWED=NO build
```

The `iOS Build` GitHub Actions workflow runs `ScreenKitCore` unit tests and builds unsigned device and simulator products. Simulator ZIPs run only on macOS Simulator; unsigned device builds are **not** installable iPhone downloads. Real-device testing is required before release (see [TESTING.md](TESTING.md)).
