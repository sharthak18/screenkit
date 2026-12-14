# RootEncoder Transport Subset

- **Upstream Repository:** [pedroSG94/RootEncoder](https://github.com/pedroSG94/RootEncoder)
- **Tag / Commit:** `2.5.3` (`d0257886099c4e8165e5d10252d4d2760f92e6dd`)
- **License:** Apache License 2.0 (see `LICENSE.txt` and individual source headers)

Only `common/src/main` and `rtmp/src/main` are vendored here (excluding encoders, camera, RTSP, SRT, UDP, UI, and sample apps). Vendoring source avoids runtime JitPack dependencies and allows security patches to be audited and built reproducibly. Gradle scripts and manifests are adapted to ScreenKit's toolchain and `minSdk = 24`.

---

## ScreenKit Security & Reliability Patches

- **Credential-Safe Logging:** All upstream Android `Log` calls route to a no-op `StreamLog` because `setLogs(false)` alone only suppresses packet logs while command logs still expose stream names/keys.
- **Strict TLS Hostname & SAN Verification:** `TcpStreamSocketImp` sets TLS `serverName` for Ktor 3.0.0 SNI and certificate hostname verification, backed by a strict SAN trust wrapper that rejects missing-name or IP SANs while preserving platform/system trust (no trust-all verifier; wildcards match one leftmost label).
- **Socket Ownership & Cleanup:** Owns the raw TCP socket before TLS handshake so failed or cancelled handshakes close cleanly; a null socket is never reported as connected.
- **Startup Race & Disconnect Handling:** `RtmpClient` starts its send queue before invoking the success callback so initial keyframes are not dropped, and propagates read-side server failures to the connection callback so capture services shut down cleanly instead of showing a stale LIVE state.
- **Escaped URL Preservation:** `UrlParser` preserves raw path/query encoding so percent-escaped stream tokens are not decoded or duplicated. Transport supports a single app/stream endpoint.
- **H.264 AVCC Packetization:** Splits multi-NAL access units into individual AVCC length-prefixed NALs, handling SEI, multiple slices, repeated parameter sets, and 3- or 4-byte start codes. Pure-JVM unit tests verify packet structure and escaped URL tokens.

---

## Upgrade & Test Notes

- Preserve all patches above when upgrading RootEncoder, and verify changes against both a private RTMP receiver and RTMPS platform endpoints.
- `common/src/test/resources/localhost-test-only.p12` contains a synthetic self-signed `localhost` certificate and test-only key (password `test-only`) used exclusively by JVM TLS tests (`trusted/matching`, `trusted/wrong-host`, `untrusted-server`). It is never packaged in the app or installed in any production trust store.
