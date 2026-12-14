# Data Safety Worksheet (Google Play Console)

> **Important:** This document is a technical data-flow inventory—**not pre-approved Console answers**. Apply Google Play's current Data Safety definitions and user-initiated transfer exceptions to the final signed build. Never blanket-select *"No data collected"* simply because capture and editing run on-device.

---

## Data Flow Inventory

| Feature Flow | Data Handled | Destination & Retention | Console Review Action |
|---|---|---|---|
| **Local Capture & Studio Editing** | Screen pixels, screenshots/MP4s, selected mic or device audio | Saved to user's MediaStore gallery or chosen SAF folder; zero developer upload | Document local storage, permissions, and user deletion; verify local-only classification rules. |
| **RTMPS Live Broadcasting** | Shared screen/app video, selected audio, stream key, connection IP | Sent to user-entered RTMPS server; provider controls retention | Review collection/sharing definitions and user-initiated transfer rules. Never claim third-party platforms store nothing. |
| **Platform Hand-Off Links** | Opens a fixed public HTTPS URL | External browser or platform app manages login, cookies, and metadata | ScreenKit has no OAuth or account linking; do not claim ScreenKit handles platform identity data. |
| **App Preferences** | Audio, camera, storage, and overlay settings | Private on-device `SharedPreferences`; Android backup disabled (`allowBackup = false`) | No developer-hosted settings or user accounts. |
| **Privacy & Support Links** | User opens publisher URL or email composer | Publisher's website or email provider | Ensure hosted website logging/analytics match the published privacy policy. |
| **Bundled Libraries** | CameraX, Compose/AndroidX, Kotlin Coroutines, Ktor, vendored RootEncoder | Runtime dependencies; no advertising or analytics SDKs integrated | Audit transitive dependency network behavior in the final merged artifact. |

---

## Removed Flows & Account Deletion

- **Excluded from Play Edition:** DNS/VPN query handling, Accessibility window inspection/gestures, GitHub release API checks, download counters, embedded bypass WebView, and root/secure-setting capture attempts.
- **No App Accounts:** ScreenKit does not create or store user accounts, so no in-app account-deletion backend is required. Broadcasts hosted on external platforms (YouTube, Facebook, TikTok, etc.) must be managed or deleted on those platforms.

## Security & Audience Notes

- **Transport & Credential Hygiene:** Configuration validation enforces `rtmps://`, cleartext traffic is disabled (`usesCleartextTraffic = false`), and stream keys remain in memory only (excluded from `savedInstanceState` and logs). Verify clipboard, keyboard, and TLS certificate behavior on the final signed candidate.
- **User Consent:** Screen sharing warnings and Android's `MediaProjection` consent dialog remain mandatory before every capture or broadcast.
- **Ads & Audience:** No advertising SDK is integrated, and the app is not designed for children. Complete the Console Content Rating and Target Audience questionnaires accurately for the final release.
