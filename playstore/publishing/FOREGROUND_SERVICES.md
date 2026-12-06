# Foreground-service declaration preparation

Submit accurate descriptions and videos in your Console; this document is not a declaration submission.

- `ScreenCaptureService` — `mediaProjection`, and `microphone` when selected: user taps
  Record/Screenshot/Start screen broadcast, approves Android sharing, then a visible service
  runs until capture completes or Stop is pressed. Deferral/interruption breaks the requested
  capture/broadcast. Video: start, permission flow, notification, pause/resume where applicable,
  Stop, and projection revocation.
- `CameraCaptureService` — `camera`, and `microphone` when selected: user initiates Facecam
  or camera recording, optionally continues while the app is backgrounded. Video: camera
  consent, preview/recording, Flip where permitted, notification/Stop and closing preview.
- `FloatingOverlayService` — `specialUse`: explicitly enabled, visible, draggable controls
  for user-initiated capture; closable via bubble/notification and Settings. Explain why an
  ongoing user-visible control needs this type and show enabling/denying overlay access and
  drag-to-close. `specialUse` is subject to review, not guaranteed approval.

All types must match the actual merged manifest and actual behavior on target API 36.
No boot receiver, VPN foreground service, accessibility service, or global key interception
is included in this edition. Do not claim the app is an accessibility tool.
