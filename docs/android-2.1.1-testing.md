# Android v2.1.1 Regression Checklist

## Automated Coverage

`:app:testDebugUnitTest` validates custom delay bounds, first-item wait timing, Hold/Resume, video end/loop detection, long-playback vs. short-timer behavior, sponsored vs. mid-roll priority, skip-button debouncing, unsupported-app fallback, and label/time parsing using synthetic observations.

---

## Physical-Device Checks (Not Run in Sandbox)

- **Long Screenshot (`Long SS`):** Test from the floating menu's third row at both screen edges and on small displays. Test permission denial, disabled/disconnected Accessibility service, static web pages/articles, end-of-page boundaries, and interrupted swipes. Confirm overlays are hidden, no premature single-frame fallback or duplicate end frames occur, test approximate stitching on sticky headers, and verify high-resolution output.
- **Live Zoom Loupe (`Zoom`):** Test on Android 7–13 and 14+. Grant and deny whole-screen sharing; drag the panel over live changing content (clock/video/text, outside ScreenKit's panel) and compare sampled swatches against known colors (allowing for scaling interpolation). Confirm **Copy** and **AutoPin** stay disabled before a live frame arrives. Verify rotation, screen lock, service stop, close button, overlay dismissal, and permission revocation release the projection and clear pixels, and confirm concurrent recording/capture is rejected.
- **Custom Scroll Delays:** Test `0.2`, `8`, `30`, `90`, `300`, and `3600` seconds in both the main app and floating overlay, plus invalid/blank/overflow inputs, profile save/load, first-item delay, and finite vs. `Infinite` run durations.
- **Auto Scroll & Smart Mode:** Test Smart mode on and off, Hold/Resume, Next during Hold, stop/restart mid-swipe, app switching, timer expiry during an ad, and accessibility revocation (no stale gesture callbacks). Confirm disabling Smart mode stops window inspection.
- **Social Apps (YouTube Shorts, Instagram, Facebook Reels):** Record exact app versions and UI languages. Test short loops, long videos, paused videos, sponsored feeds, visible **Skip ad** buttons, unskippable mid-rolls, and resumed content. Confirm the status banner reflects observable state only and falls back to timer/manual controls when progress or ad labels are hidden.
- **Core Regression:** Verify local MP4 recording (Silent/Mic/Device/Mixed), screenshots, and Go Live start/stop route properly after the service-action dispatch fix.
