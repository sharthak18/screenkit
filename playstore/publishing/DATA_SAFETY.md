# Data safety worksheet — owner must review in Console

This is an inventory, **not pre-approved form answers**. Google definitions and exceptions
(including user-initiated transfers) must be applied to the final build. Do not blanket-select
“No data collected” just because most functions are on-device.

| Flow | Data | Destination / retention | Review action |
|---|---|---|---|
| Normal capture/editing | Screen pixels, images/video, selected microphone/device audio | User's gallery or chosen folder; no developer upload | Explain device storage, permissions and deletion; confirm classification for local-only processing |
| Live broadcasting | Chosen screen/app and audio; stream key; connection IP | User-entered RTMPS provider; provider controls broadcast storage | Review collection/sharing classifications and user-initiated transfer exceptions. Never claim the provider stores nothing |
| Platform hand-off | Opens a fixed public HTTPS URL | External browser/platform manages login, cookies, network metadata | No ScreenKit OAuth/account linking. Review linked provider behavior; don't claim identity data is handled by ScreenKit |
| App preferences | Audio/camera/storage/overlay choices | Private on-device preferences; Android backup disabled | No developer-hosted settings or accounts |
| Privacy/support links | User opens publisher URL or email composer | Publisher's website/email provider | Final host logging/analytics/privacy behavior must match the policy. Do not add website tracking without review |
| Dependencies | CameraX, Compose/AndroidX, Kotlin/coroutines/Ktor and vendored RootEncoder | Runtime libraries; no intentionally integrated ads/analytics SDK | Inspect transitive dependencies and final network behavior; don't infer third-party behavior solely from this list |

Removed: DNS/VPN query flow, accessibility window inspection/gestures, GitHub release
API requests, counters/updater, embedded web browser, root/secure-setting capture attempts.
No app account creation exists, so no ScreenKit account-deletion backend is implemented.
Deleting a broadcast hosted by another platform must be done with that provider.

Security: RTMPS required by configuration validation; ordinary cleartext networking disabled
in manifest. Stream keys are memory-only and not in saved-instance-state. Validate logging,
clipboard/keyboard behavior and transport certificates in the signed candidate. Users must
not broadcast confidential screen content inadvertently; screen sharing warning and Android
consent are retained.

Choose audience/ads answers based on the actual release: no advertising SDK is integrated
now, and the app is not designed as a child-targeted product. Do not arbitrarily select a
child audience or a content rating without completing the Console questionnaire.
