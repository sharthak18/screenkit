# ScreenKit (v2.2.2)

> **Two Independent Android Editions:** This root project is the full-featured **GitHub Edition**. A separate, policy-scoped **Google Play Edition** lives in [`playstore/`](playstore/README.md). See the [Edition Feature Comparison](README_EDITIONS.md) for a complete breakdown of included, excluded, and deferred capabilities, as well as selective-porting guidelines. Play Store publication is pending owner setup and real-device validation ([initial Play validation report](docs/playstore-validation.md)).

**ScreenKit** is a native, high-performance Android screen capture, creator studio, live streaming, and screen automation suite built with Modern Android Architecture (Jetpack Compose, CameraX, Foreground Services, Accessibility Gesture Engine, MediaProjection, OpenGL ES, `MediaExtractor`/`MediaMuxer`, and `MediaCodec`).

---

## Table of Contents

- [Editions & Platform Companions](#editions--platform-companions)
- [Download & Installation (Android GitHub Edition)](#download--installation-android-github-edition)
- [Tools & Features Reference (Names, Descriptions & Use Cases)](#tools--features-reference-names-descriptions--use-cases)
- [Go Live Streaming Setup](#go-live-streaming-setup)
- [Optional Network Ad Filtering (Experimental)](#optional-network-ad-filtering-experimental)
- [Release History & Key Fixes](#release-history--key-fixes)
- [Technical Architecture](#technical-architecture)
- [Building from Source](#building-from-source)
- [License](#license)

---

## Editions & Platform Companions

| Target | Location | Version | Summary |
|---|---|---|---|
| **Android — GitHub Edition** | Repository root (`app/`) | `v2.2.2` (`versionCode = 13`) | Full suite including automation, smart playback, DNS ad filtering, creator tools, and bypass browser. |
| **Android — Google Play Edition** | [`playstore/`](playstore/README.md) | `v1.0.0` (`versionCode = 1`) | Standalone Gradle project scoped for Play policies (capture, studio, Facecam, RTMPS live). |
| **iOS / iPadOS Companion** | [`ios/`](ios/README.md) | `1.0.0` (`build 1`) | Native SwiftUI app (iOS 17+) with ReplayKit Broadcast Upload extension, local studio tools, and RTMP/RTMPS live streaming. Requires Xcode and Apple signing; not an APK conversion. See the [iOS Setup Guide](ios/README.md) and [iOS Acceptance Checklist](ios/TESTING.md). |

---

## Download & Installation (Android GitHub Edition)

[**Download ScreenKit v2.2.2 APK**](https://github.com/sharthak18/ScreenKit/releases/latest/download/ScreenKit.apk)

- **Version:** `v2.2.2` (`versionCode = 13`)
- **Compatibility:** Android 7.0 (API 24) to Android 15 (API 35)
- **Device & Mixed Audio Capture:** Supported on Android 10+ (requires source apps to permit `AudioPlaybackCapture`)
- **Single-App / Full-Screen Scope Selection:** Supported on Android 14+
- **Installation:** Open the downloaded APK on your Android device and follow the system prompt. Allow **Install unknown apps** for your browser or file manager if requested.

---

## Tools & Features Reference (Names, Descriptions & Use Cases)

### 1. Screen & Camera Capture Tools

| Tool Name | Description | Primary Use Cases |
|---|---|---|
| **Full Screen Recording (`Screen`)** | Captures the entire display (or a single selected app on Android 14+) to MP4 using `MediaProjection` and `MediaCodec` H.264/AAC, with seamless **Pause & Resume** into a single continuous file. | Recording app tutorials, gameplay walkthroughs, bug reports, and multi-part demos without post-merge editing. |
| **Crop Area Recording (`Crop Rec`)** | Interactive `AreaSelectionOverlay` paired with an OpenGL ES (`CropSurfaceRenderer`) hardware shader pipeline that encodes only the selected screen rectangle. | Recording a specific video player, chat thread, or UI widget while hiding surrounding bars or sensitive areas. |
| **Full & Cropped Screenshots (`Full` / `Crop SS`)** | Auto-hides floating overlays (`View.GONE`) prior to frame capture and saves clean, full-resolution PNGs of either the entire screen or a user-drawn bounding box. | Capturing clean UI references, receipts, or cropped snippets without floating buttons appearing in the image. |
| **Scrolling Long Screenshot (`Long SS` / `⇅ Long Stitch`)** | Uses the ScreenKit Accessibility service to automatically scroll and capture up to three settled frames, stitching them into one tall PNG. *(Approximate on sticky/dynamic layouts.)* | Saving long articles, receipts, chat logs, or settings pages in a single vertical image. |
| **Camera Recording & Floating Facecam (`Camera` / `Facecam` / `Flip ↻`)** | Dedicated CameraX video capture plus a draggable `116dp × 154dp` live camera overlay with one-tap front/back `Flip` (available in the floating menu's third row). *(Flip is blocked during active camera-file recording.)* | Picture-in-picture reactions, gaming commentary, and presenter-led walkthroughs. |
| **Amplified Audio Engine (`Mute` / `Mic` / `Device` / `Mix`)** | Cycles between Silent, 4.0× (+12 dB) amplified Microphone (with soft-knee limiter, hardware AGC, and `NoiseSuppressor`), Device Audio (`AudioPlaybackCapture`), and real-time Mixed (`Mic + Device`) 48 kHz AAC (`128 kbps`). | Adding crisp voiceovers over gameplay, capturing internal app audio cleanly, or recording silent visual demos. |

### 2. Floating Controls & Creator Overlay Tools

| Tool Name | Description | Primary Use Cases |
|---|---|---|
| **Messenger-Style Floating Bubble (`FloatingOverlayService`)** | Compact `42dp` circular bubble (with a `34dp` inner icon) that expands into a scrollable 3-row quick-action menu (`Full`, `Crop SS`, `Screen`, `Crop Rec`, `Camera`, `Sound`, `AutoTap`, `Brush`, `Touch`, `Scroll`, `Bypass`, `Home`, `Long SS`, `Badge`, `Facecam`, `Flip`, `Go Live`). Drag to the bottom `✕` target to close. | One-tap access to capture, audio, live, and annotation controls from inside any app without switching back to ScreenKit. |
| **Screen Brush (`✎ Brush`)** | Interactive on-screen drawing canvas with 7 colors, eraser, undo, clear, and a **`Tap App` / `Draw`** pass-through toggle that preserves drawings while interacting with the underlying app. | Highlighting UI elements, circling bugs, or illustrating diagrams live during tutorials and presentations. |
| **Touch Feedback (`⊙ Touch`)** | Renders animated touch ripples and pointer trails across the screen via `TouchFeedbackOverlay` during recordings or automation. | Making taps, drags, and gestures clearly visible to viewers in instructional videos. |
| **Floating Teleprompter (`Script`)** | Draggable, semi-transparent auto-scrolling script overlay with adjustable scroll speed and font size (`A-` / `A+`). Automatically hides during screenshots. *(Visible in shared screen/recordings.)* | Reading prepared narration smoothly while recording product demos or educational videos. |
| **Magnifier Loupe & Color Eyedropper (`Zoom`)** | Draggable crosshair reticle (`20dp` offset target) with a `3×` live `MediaProjection` feed (scaled to `1600px` long edge, up to 5 fps) displaying `(X, Y)` coordinates, `#HEX`, and `RGB` values with 1-tap copy or Auto-Clicker color binding. *(Accessible from the main app; removed from the floating bubble in v2.1.2.)* | Inspecting fine UI details, sampling exact brand colors, and binding target colors to automated triggers. |
| **Creator Watermark Badge (`© Badge`)** | Optional draggable corner text badge (e.g., `@YourHandle` or `Recorded with ScreenKit`) rendered over the screen. | Branding clips and screen recordings with a persistent creator handle. |
| **Shake & Volume-Down Emergency Stop** | Accelerometer shake detection stops active recordings, live streams, or auto-clicking; physical **Volume Down** immediately halts running automation or live broadcasts. | Instantly aborting a recording or runaway automation loop without hunting for on-screen buttons. |

### 3. Post-Capture Media Studio (`✂ Studio`)

| Tool Name | Description | Primary Use Cases |
|---|---|---|
| **MP4 Video Trimmer** | Lossless start/end video trimming powered by Android `MediaExtractor` and `MediaMuxer` directly on saved captures in **Recent Captures**. | Cutting out dead air at the start or end of a recording without quality loss. |
| **Animated GIF Maker** | Converts selected video segments into looping `.gif` animations via an on-device GIF89a encoder. | Creating lightweight, shareable looping clips for bug trackers, docs, and social posts. |
| **PNG Frame Extractor** | Scrubs to any timestamp in a recorded MP4 and exports a full-resolution `.png` still frame. | Pulling crisp thumbnails or exact moment-in-time screenshots from video recordings. |

### 4. Screen Automation & Smart Playback Tools

| Tool Name | Description | Primary Use Cases |
|---|---|---|
| **Sequential Multi-Point Auto Clicker (`⊕ AutoTap`)** | Places up to 20 numbered draggable target pins (`1 → 2 → 3 → 4…`) with configurable inter-click delay (`100ms–5s`), hold duration (`25ms–600ms`), per-pin tap count (`1×–20×`), and repeat cycles (`1×–100×` or `Infinite ∞`). | Automating repetitive multi-step UI sequences, form testing, or idle/farming taps. |
| **Directional Auto Scroller (`⇅ Scroll`)** | Automatically swipes Up (`⬆`), Down (`⬇`), Left (`⬅`), or Right (`➡`) with configurable swipe speed (`160ms–1400ms`), custom delay (`0.2s–3600s`, decimals supported), swipe distance (`30% / 55% / 75%`), and run duration (`30s–30m` or `Infinite ∞`). | Hands-free reading of long articles, comics, or social feeds. |
| **Smart Playback (Experimental Opt-In)** | Reads visible accessibility controls in YouTube, Instagram, and Facebook/Facebook Lite while Auto Scroll runs: detects sponsored-feed labels, taps visible **Skip ad** buttons (with 2-second ad-pod confirmation), holds during unskippable ads, and advances on video end/loop. Includes **Hold/Resume** and **Next** controls. | Hands-free short-form video viewing with automatic ad-break holding and visible skip-button assistance. |
| **Touch Macro Recorder & Replay (`● Macro`)** | Records real-time finger taps and swipes (`● Rec` → `■ Done`) and replays the exact touch choreography (`1×` to `Infinite ∞`). | Replicating complex multi-gesture workflows that simple single-tap pins cannot express. |
| **Saved Auto-Clicker Profiles (Slots 1–3)** | Three quick-load preset slots storing pin positions, delays, speeds, and modes (pre-loaded with *TikTok/Reels Scroll*, *Game Farming 1→4*, and *Reader Slow Scroll*). | Switching instantly between saved automation setups for different apps. |
| **Anti-Detection Human Jitter** | Adds randomized coordinate offset (`±4px`), tap hold variation (`±12%`), and interval variation (`±15%`). | Preventing robotic, pixel-identical tap patterns during long automation runs. |
| **Smart Color / Pixel Trigger (`#HEX`)** | Delays Pin `#1` until the underlying screen pixel matches a target `#HEX` color (within RGB tolerance), bindable directly from the Magnifier Eyedropper. | Waiting for a specific button, status indicator, or UI state to appear before tapping. |

### 5. Live Streaming, Web Bypass & Utility Tools

| Tool Name | Description | Primary Use Cases |
|---|---|---|
| **Go Live Broadcaster (`● Go Live`)** | Streams screen H.264 video and AAC audio over RTMP/RTMPS using vendored RootEncoder (`2.5.3` transport subset) with platform guidance/hand-off for YouTube, Facebook, TikTok, and Custom servers. | Broadcasting mobile gameplay, app demos, or live events directly from your phone without a PC. |
| **Black-Screen Bypass & Web Capture Browser (`🌐 Bypass`)** | Hardware OpenGL ES (`GL_TEXTURE_EXTERNAL_OES`) capture pipeline paired with a built-in WebView browser (`ScreenKit Bypass Capture` in Android's Share menu) that strips `FLAG_SECURE`, blocks `visibilitychange`/`blur` blackouts, preserves WebGL buffers, and offers 1-tap `PixelCopy` **Direct Shot** screenshots. | Capturing or screenshotting web pages that render black in standard browsers. |
| **Network Ad Filtering (Experimental Opt-In)** | Local DNS-only split VPN (`AdBlockVpnService`) with a bundled starter blocklist and Cloudflare DNS over TLS (`1.1.1.1:853`) upstream. | Reducing known ad-domain lookups across apps while floating controls are active. |
| **Custom Storage Destinations** | Saves captures to MediaStore (`Pictures/ScreenCapture`, `Movies/ScreenCapture`), secondary SD card volumes, or any custom Storage Access Framework (SAF) folder. | Organizing recordings directly onto external storage or dedicated project folders. |
| **In-App Updater & Usage Analytics** | Queries GitHub Releases (`sharthak18/screenkit/releases`) for one-tap APK updates and tracks local usage counters (opens, captures, gestures) alongside release download counts. | Staying on the latest GitHub build and reviewing local capture activity. |

---

## Go Live Streaming Setup

ScreenKit streams your **screen** as H.264 video and AAC audio to a single RTMP/RTMPS server. This is a direct encoder connection—not OAuth account linking or a guarantee of platform live-streaming eligibility.

1. In **YouTube Live Control Room**, **Facebook Live Producer**, **TikTok Live**, or another compatible platform, create a live broadcast and select streaming/encoder software.
2. In ScreenKit's **Go Live** card (or via the floating menu's **Go Live** shortcut), choose a platform preset to open guidance or hand off to the platform app/browser, then paste your **Server URL** and **Stream Key** as separate fields. Prefer `rtmps://` (TLS) over unencrypted `rtmp://`.
3. Select resolution (`480p` / `720p` / `1080p`, capped at a `1920px` long edge without upscaling), frame rate (`24` / `30` / `60` fps), video bitrate (`500–12000 kbps`), and audio mode (`Off` / `Mic` / `Device` / `Mix`). A reliable starting point is **720p / 30 fps / 2500 kbps**.
4. Enable **Do Not Disturb**, tap **Go Live**, review the privacy warning, and approve Android screen sharing. Everything visible on the shared screen—including overlays, notifications, watermarks, and the teleprompter—is broadcast. Protected/DRM content cannot be streamed.
5. Wait for **LIVE · Sending to server**, then confirm your stream preview on the platform (some platforms require clicking a final **Go Live** button on their dashboard).
6. Use **Mute audio** to silence mic and device sound while keeping the AAC track alive, or stop via **End stream**, the floating red **LIVE** bubble, the capture notification, Android's stop-sharing chip, or enabled shake/volume-down shortcuts.

### Streaming Limitations & Privacy

- **Exclusive Session:** Live streaming cannot run simultaneously with local screen recording, screenshots, or camera recording, and does not write a temporary local MP4.
- **In-Memory Credentials:** Stream keys are held strictly in process memory, masked in the UI, cleared on start, and never written to preferences, saved state, backups, or logs. Re-enter keys for each new session.
- **Manual Reconnect:** A 25-second connection timeout, bounded outgoing queue, and read-side disconnect handling cleanly tear down failed sessions. Streams never auto-reconnect silently.
- **Transport:** Built on the Apache-2.0 [RootEncoder RTMP 2.5.3](https://github.com/pedroSG94/RootEncoder/tree/2.5.3/rtmp) transport subset, vendored in [`third_party/rootencoder/`](third_party/rootencoder/README.md) with TLS hostname/SAN verification, credential-safe no-op logging, and disconnect patches.

---

## Optional Network Ad Filtering (Experimental)

Available in **Network ad filtering → Set up filtering** (v2.2.0+):

- **Split-Route DNS-Only VPN:** Routes only its virtual DNS address (`192.0.2.2/32`). General IPv4/IPv6 web and video traffic stays on the underlying network with no HTTP/TLS interception, root access, or installed CA certificates.
- **Lifecycle:** Starts automatically with `FloatingOverlayService` after explicit consent and stops when the bubble closes. Using **Turn off** in the card or notification disables automatic starts.
- **Upstream & Privacy:** Uses a small bundled starter blocklist (`app/src/main/assets/ad-domains.txt`) and forwards allowed queries to **Cloudflare DNS over TLS** (port `853`). Cloudflare's [1.1.1.1 privacy policy](https://developers.cloudflare.com/1.1.1.1/privacy/public-dns-resolver/) applies; ScreenKit stores no DNS query logs.
- **Limitations & Fail-Open:** Cannot remove same-host video ads (e.g., YouTube/Facebook/Instagram), cached ads, or apps using custom DoH/Private DNS. Three consecutive upstream failures close the VPN and restore normal networking automatically.

See [DNS Filter Architecture & Device Tests](docs/android-dns-filter.md) for full technical details.

---

## Release History & Key Fixes

- **v2.2.2 — Bubble Drag/Release Crash Hotfix:** Introduced a tokenized gesture lifecycle so terminal touch events consume state once and defer view rebuilds to the next main-looper turn, preventing re-entrant `ACTION_CANCEL` mutations during `removeAllViews()`. Added strict `12dp`-tolerance close-target bounds and Robolectric API 28/34 WindowManager dispatch tests. ([Details](docs/android-2.2.2-testing.md))
- **v2.2.1 — Floating Controls & Platform Chooser:** Restored **Facecam** and **Flip** to the floating menu's third row alongside **Long SS**, **Badge**, and **Go Live**; separated the collapsed bubble anchor from the expanded menu window so rotation and state refreshes preserve edge docking; added a guided YouTube/Facebook/TikTok/Custom chooser before stream-key entry. ([Details](docs/android-2.2.1-testing.md))
- **v2.2.0 — Optional DNS Ad Filtering:** Added opt-in split-route DNS-only VPN filtering tied to the floating service lifecycle. ([Details](docs/android-dns-filter.md))
- **v2.1.2 — Smart Playback & Menu Refinement:** Added 2-second ad-pod end confirmation, package-scoped **Skip ad** button discovery, and removed **Zoom** from the floating bubble menu. ([Details](docs/android-2.1.2-testing.md))
- **v2.1.1 — Long Screenshots, Live Zoom Feed & Custom Scroll Delays:** Added 3-frame `Long SS`, live `MediaProjection` `3×` Zoom feed (`1600px` cap, 5 fps), `0.2–3600s` custom scroll delays, experimental Smart Playback, and fixed Go Live service-action dispatch. ([Details](docs/android-2.1.1-testing.md))
- **v2.1.0 — Go Live & v2.0.0 Creator Suite:** Introduced RTMP/RTMPS screen streaming, Touch Macros, Saved Profiles, Color Triggers, Human Jitter, Pause/Resume recording, Video Studio (Trim/GIF/PNG), Teleprompter, Magnifier, Watermark, Emergency Stop shortcuts, In-App Updater, and Usage Analytics.

---

## Technical Architecture

```text
                       ┌─────────────────────────────────────────┐
                       │          MainActivity (Compose)         │
                       └───────────────────┬─────────────────────┘
                                           │
        ┌──────────────────────────────────┼──────────────────────────────────┐
        ▼                                  ▼                                  ▼
┌──────────────────────────────┐  ┌──────────────────────────────┐  ┌──────────────────────────────┐
│    FloatingOverlayService    │  │  Brush, Touch & AutoOverlay  │  │      WebCaptureActivity      │
│ - 42dp Messenger-Style Bubble│  │ - Auto Clicker (1 → 2 → 3…)  │  │ - Anti-Black-Screen WebView  │
│ - Drag-to-Bottom (✕) Close   │  │ - Auto Scroller (↑ / ↓ / ←/→)│  │ - JS/EME/WebGL Bypass Hooks  │
│ - Auto-Hide on Screenshot    │  │ - Interactive Brush & Touch  │  │ - Direct PixelCopy Capture   │
└──────────────┬───────────────┘  └──────────────┬───────────────┘  └──────────────────────────────┘
               │                                 │
               ▼                                 ▼
┌──────────────────────────────┐  ┌──────────────────────────────┐  ┌──────────────────────────────┐
│    CaptureRequestActivity    │  │     ScreenKitAutoService     │  │     CameraCaptureService     │
│ - Transparent Permission Hop │  │ - Accessibility Gesture API  │  │ - CameraX Video & Preview    │
│ - AreaSelectionOverlay Crop  │  │ - Tap & Swipe Dispatcher     │  │ - Compact 116×154dp Window   │
└──────────────┬───────────────┘  └──────────────────────────────┘  └──────────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                          ScreenCaptureService                           │
│ - Resilient VirtualDisplay + BlackScreenBypass Pipeline                 │
│ - CropSurfaceRenderer (EGL14 + GLES20 OES Hardware Texture Pipeline)    │
│ - ScreenRecorderEngine (H.264 + 48kHz AAC, 4× Mic Pre-Amp + Device Mix) │
│ - Multi-Frame Anti-Black Screenshot Reader + Framebuffer Fallback       │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Building from Source

1. Clone the repository:
   ```bash
   git clone https://github.com/sharthak18/ScreenKit.git
   cd ScreenKit
   ```
2. Open in **Android Studio Ladybug (or newer)** with **JDK 17**.
3. SDK configuration: `compileSdk = 35`, `targetSdk = 34`, `minSdk = 24`.
4. Run unit tests and build the debug APK:
   ```bash
   ./gradlew :stream-common:testDebugUnitTest :stream-rtmp:testDebugUnitTest :app:testDebugUnitTest :app:assembleDebug
   ```

---

## License

This project is licensed under the **Apache License 2.0**. See the `LICENSE` file and [`third_party/rootencoder/LICENSE.txt`](third_party/rootencoder/LICENSE.txt) for details.
