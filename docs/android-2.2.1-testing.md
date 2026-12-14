# Android v2.2.1 Regression Checklist

## Automated Coverage

- **`BubblePlacement` Tests:** Left/right edge anchors, 100 repeated expand/collapse cycles, interior anchors, corner clipping, narrow screens, live-status height changes, rotation geometry, and menu-order preservation during drags.
- **`LiveDestination` Tests:** Platform choices, presets, TikTok's deliberately unset ingest URL, and credential-free HTTPS hand-off URLs.

---

## Physical-Device Checks (Not Run in Sandbox)

- **Bubble Anchoring:** Dock on left/right edges at top, middle, and bottom; expand and collapse repeatedly without mid-screen drift. Verify the anchor survives capture start/stop, sound/touch toggles, screenshot hide/restore, and live status updates while docked right.
- **Drag & Dismissal:** Drag both collapsed and expanded bubbles across the screen. Test rapid taps during edge snap, `ACTION_CANCEL`, dropping on the bottom `✕` target, and dragging away from the target without lost `UP` events.
- **Display & Insets:** Test rotation at both edges, split-screen, display/font scaling, `240dp`-wide screens, and gesture navigation/status-bar insets so all controls remain reachable.
- **Facecam & Flip:** Toggle Facecam from the bubble with camera permission granted and denied. Test **Flip** during preview and during screen recording/broadcasting. Confirm separate camera-file recording refuses Flip without altering the saved camera preference; test single-camera and camera-busy states.
- **Go Live Platform Chooser:** Launch Go Live from both the app and the bubble (cold and warm `MainActivity`). Verify the chooser opens directly (including TikTok), test opening installed platform apps or browsers, and confirm hand-off alone never shows an authenticated/connected state or starts capture.
- **Go Live Edge Cases:** Test missing platform app/browser, denied screen sharing, invalid server/key, busy capture, back/dismiss/rotation, repeated taps, and active stream teardown. Confirm stream keys never survive dismissal, platform switches, `savedInstanceState`, or logs.
- **Regression:** Verify live stream End/Mute, camera preview, and earlier DNS filtering and automation checks.

> **Important:** One-tap OAuth account linking and publishing are **not** implemented (no OAuth clients, redirects, token storage, or publishing API permissions). Broadcasting still requires manual RTMP/RTMPS credentials; never describe the platform hand-off as *"Connect account"*.
