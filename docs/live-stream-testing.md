# Go Live Streaming Validation Checklist

## Automated Validation

```bash
./gradlew :stream-common:testDebugUnitTest :stream-rtmp:testDebugUnitTest :app:testDebugUnitTest :app:assembleDebug
```

Covers endpoint, quality, and dimension validation; local TLS handshakes; percent-escaped stream tokens; and H.264 AVC packetization—and compiles the debug APK. All tests must pass before CI publishes an APK.

---

## Physical-Device & Private-Server Checks

> **Security:** Never place real stream keys in logs or test fixtures. Use a local RTMP test receiver or a private/unlisted platform broadcast, and verify output at the **receiver**, not only in ScreenKit's UI.

- **Audio Modes:** Verify Silent and Microphone on Android 7–9; verify Device Audio and Mixed (`Mic + Device`) on Android 10+.
- **Consent & Scope (Android 14/15):** Verify fresh `MediaProjection` consent per session, whole-screen vs. single-app sharing, refused consent, denied microphone/notifications, and screen rotation while consent is visible.
- **Video & A/V Sync:** Test both an RTMP test receiver and an RTMPS platform receiver across `480p`/`720p`/`1080p` and `24`/`30`/`60 fps` (where supported). Verify picture, audible audio, and A/V sync at startup and after 10 minutes.
- **Mute & Silent Track:** Confirm Sound Off still emits a silent AAC track. Toggle Mute/Unmute while live, inspect receiver latency, and verify no fresh audio arrives once queued buffers drain.
- **Error & Network Recovery:** Test invalid stream keys, unreachable hosts, TLS certificate failures, connection timeouts, network drops, slow uplinks, and server disconnects. Confirm sanitized errors, no phantom MP4s, no lingering projection/mic indicators or orphan notifications, and clean recovery on a new stream.
- **Stop Controls:** Stop both while connecting and while live via the app, floating controls, notification, Android's sharing chip, shake, and volume-down. Confirm full resource release and no auto-reconnect.
- **Lifecycle & Exclusivity:** Background/reopen the app, dismiss the bubble, lock/unlock, rotate, and kill the process (must not auto-restart). Verify screenshots, screen recording, and camera recording are blocked during an active stream.
- **Regression & Credential Hygiene:** Verify standard MP4 recording (with/without sound, pause/resume), screenshots, and camera recording still work. Confirm the privacy notice, masked key field, zero key persistence in preferences/saved state/UI errors, and inspect `logcat` for third-party transport leakage.
- **Platform Preview:** Check the platform dashboard preview and public Go Live confirmation separately—encoder connection success does not mean the broadcast is public.

*Automated tests do not substitute for these Android, network, and platform checks.*
