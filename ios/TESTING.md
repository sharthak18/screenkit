# iOS Physical-Device Acceptance Checklist

> **Note:** CI compilation does not verify a signed ReplayKit broadcast. Validate every item below on a physical iPhone and iPad running **iOS 17+** using a private test destination. Never commit real stream keys.

---

## 1. Signed Build & Privacy

- [ ] Both `ScreenKit` and `ScreenKitBroadcast` install cleanly, and **ScreenKit Live** appears in Apple's system broadcast picker.
- [ ] Missing or mismatched App Group / Keychain Sharing entitlements surface a clear setup error.
- [ ] Temporary Keychain stream key is deleted on consumption, cancellation, expiration (5-minute window), and app relaunch; no key appears in shared JSON, logs, backups, or analytics.
- [ ] Declining Microphone or Photos permissions leaves all other app tools usable; verify screen-sharing privacy labels, Focus mode, and DRM-protected screens.

## 2. Local Recording & Video Studio

- [ ] Start/stop in-app recording with microphone off and on; verify saved MP4 playback and A/V sync.
- [ ] App interruption, cancellation, screen lock, and low-storage conditions report accurate status.
- [ ] Import movies from Photos (including iCloud-backed assets) and Files (security-scoped URLs).
- [ ] Trim portrait, rotated, and landscape videos; verify output orientation and audio. Verify PNG frame timestamp accuracy and GIF looping (`15s` / `480px` limits). Test cancellation, editor dismissal, Save to Photos, Share to Files, deletion, and library persistence across relaunch.
- [ ] Unsupported, corrupt, or `>1 GB` files and invalid/NaN/reversed trim ranges fail safely.

## 3. ReplayKit Live Broadcast

- [ ] Test RTMPS to a private YouTube/Facebook broadcast and RTMP to a private compatible receiver.
- [ ] Verify Device, Mic, Mixed, and Silent audio; mic disabled in Apple's picker; silent source app; muted device; and apps disallowing playback capture. Check A/V sync at startup and after 10 minutes, plus mute/unmute drain behavior.
- [ ] Test portrait/landscape rotation, `480p`/`720p`, `24`/`30 fps`, and low/high bitrates. Verify actual receiver output (including SPS changes), not just ScreenKit's connected state.
- [ ] Monitor extension memory on high-resolution iPhones/iPads over a 30-minute stream to confirm bounded queues stay within iOS's extension memory budget.
- [ ] Stop via app, red system indicator, and Control Center during both connecting and live states. Test consent cancellation, screen lock, host app background/termination, and pause/resume sharing.
- [ ] Verify clean teardown without silent auto-reconnect on invalid keys, unreachable servers, invalid TLS certificates/hostnames, network switches/drops, slow uplinks, and server disconnects.
- [ ] Confirm host status relies on heartbeat freshness, clears when the extension terminates, never fabricates viewer counts or public-live status, and allows a fresh setup after failure.

## 4. Pre-Distribution Gates

- [ ] Developer-owned signing IDs, App Groups, privacy/support URLs, App Store privacy nutrition labels, screenshots, age rating, export compliance, and third-party dependency review completed.
- [ ] Verify compliance with current App Store Review Guidelines (no accessibility or protected-capture bypass claims).
- [ ] Record physical-device test results before marking platform compatibility as verified.
