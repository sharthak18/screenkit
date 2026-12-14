# Foreground Service Declaration Preparation

> **Note:** Submit accurate explanations and accessible demo videos directly in Google Play Console. This document is a preparation reference, not a completed declaration.

---

## Declared Foreground Services (Target API 36)

| Service | `foregroundServiceType` | Trigger & User Flow | Demo Video Requirements |
|---|---|---|---|
| **`ScreenCaptureService`** | `mediaProjection` (and `microphone` when selected) | Starts after the user taps Record, Screenshot, or Start Broadcast and approves Android's `MediaProjection` consent dialog; runs visibly until capture finishes or Stop is tapped. Deferral or interruption breaks the requested session. | Show start flow, Android consent dialog, ongoing notification, pause/resume (where applicable), Stop action, and system projection revocation. |
| **`CameraCaptureService`** | `camera` (and `microphone` when selected) | Starts when the user launches floating Facecam or camera-file recording; continues visibly if the app is backgrounded. | Show camera permission grant, live preview/recording, camera Flip (where permitted), notification Stop action, and closing the preview. |
| **`FloatingOverlayService`** | `specialUse` | Opt-in, user-visible draggable floating controls for capture and live tools; closable via the bubble `✕` target, notification, or Settings. | Explain why persistent floating controls require `specialUse`, and show enabling/denying `SYSTEM_ALERT_WINDOW` and dragging to close. *(`specialUse` is subject to Play review and not guaranteed approval.)* |

---

## Manifest Boundaries

- Every declared type must match the final merged `AndroidManifest.xml` and runtime behavior on Android 16 (API 36).
- **Excluded Services:** No boot receiver, VPN foreground service, Accessibility service, or global key interception is included in the Play Edition. Never describe the app as an accessibility tool.
