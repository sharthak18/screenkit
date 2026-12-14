# Android v2.2.2 — Bubble Drag/Release Crash Hotfix

## Root Cause Under Investigation

In v2.2.1, the terminal touch handler invoked `rebuildOverlay()` synchronously, calling `root.removeAllViews()` while the touched child view still held a `ViewGroup` touch target. Android can synchronously dispatch `ACTION_CANCEL` during child removal, re-entering the touch listener while local dragging state is still `true` and mutating the same hierarchy inside an active rebuild. *(Without a user-device crash trace, this is a concrete re-entrant path found in source rather than proven as the sole cause of every reported crash.)*

---

## Implemented Fix

- **Tokenized Gesture Lifecycle:** Terminal touch events consume and clear gesture state once.
- **Deferred View Mutations:** `UP`/`CANCEL` view rebuilds are posted to the main looper after touch dispatch returns.
- **Stale Callback Guards:** Old `CANCEL` events, queued terminal actions, rotation updates, and service teardown are guarded against stale gesture/window tokens; snap updates cannot move a detached window or interrupt an active drag.
- **Immediate Remove-Target Cleanup:** Target ownership is cleared before window removal with no delayed dismiss/cleanup callbacks.
- **Strict Close-Target Bounds:** Dismissal requires releasing inside the visible `✕` target circle (`12dp` tolerance)—removing broad bottom-strip shortcuts, invisible-target dismissal, sticky magnetic snap, and stale hover flags.

---

## Automated Validation

- **Robolectric (Android API 28 & 34):**
  - Verifies that child removal during `UP` can synthesize `ACTION_CANCEL`.
  - Exercises real `FloatingOverlayService` touch dispatch (drag/release without synchronous child replacement), repeated expand/drag/collapse cycles, `WindowManager` attachment survival, cancelled taps, deferred state refreshes, and removal before queued release execution.
- **Pure Unit Tests:** Terminal idempotence, stale callback/cancel rejection, teardown invalidation, cancel semantics, close-target bounds, and invalid coordinates (plus all earlier `BubblePlacement` tests).

---

## Physical-Device Follow-Up (Not Run in Sandbox)

1. Install v2.2.2 over v2.2.1, enable the floating overlay, and drag immediately on the home screen and over other apps.
2. Test left/right/top/bottom edges, expand-and-drag, rapid taps during snap, and toggling recording/camera state mid-drag.
3. Drag near—but outside—the `✕` target (must stay open), then drop inside the `✕` circle (must close).
4. Test cancelled touch streams, rotation, lock/unlock, overlay permission revocation, gesture/status-bar insets, OEM battery optimizations, Accessibility, and **Show touches**.

If a crash persists, capture the device model, Android version, exact reproduction step, and a redacted stack trace (`com.screenkit.screenrecorder`), excluding any stream keys or browsing content.
