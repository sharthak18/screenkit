# ScreenKit v2.2.0 — Experimental DNS Ad Filtering

## Consent & Lifecycle

- **Opt-In Only:** An explicit in-app disclosure precedes `VpnService.prepare`. Filtering defaults to **off**.
- **Bubble-Bound Execution:** Once enabled, filtering starts alongside `FloatingOverlayService` (never on device boot or as a hidden background task) and stops when the floating bubble closes.
- **User Override:** Tapping **Turn off** in the card or notification disables future automatic starts. Existing third-party VPNs or strict Android Private DNS are never silently replaced, and revoking VPN permission resets the opt-in preference.
- **No Always-On / Lockdown:** `SUPPORTS_ALWAYS_ON` is `false` in the manifest. This is a split-route DNS tool, not a privacy VPN; do not enable Android VPN lockdown, as it conflicts with bypass traffic and fail-open recovery. It does not hide your IP/location or encrypt general app traffic.

---

## Network & Data Path

- **TUN Configuration:** Local address `192.0.2.1/32`, DNS `192.0.2.2/32`, routing **only** `192.0.2.2/32`. IPv6 traffic is explicitly allowed outside the tunnel; no default IPv4/IPv6 route is installed.
- **DNS Parser Limits:** Supports UDP DNS plus a bounded TCP DNS endpoint for truncated (`TC`) or large replies. Validates IPv4 headers and UDP/TCP checksums; drops IP fragments. EDNS replies are capped at `1232` bytes (`512` without EDNS). Accepts single-question uncompressed stub queries up to `4096` bytes.
- **TCP Endpoint Limits:** Up to `32` connections, `8` pending queries/connection, `8 KiB` inbound window, `96 KiB` output queue limit, `1200`-byte segments, flow control, bounded retransmission, `FIN`/`RST`, and `30s` idle eviction. Rejects port `853` probes (never terminates app TLS).
- **Starter Blocklist:** Uses bundled `app/src/main/assets/ad-domains.txt` with case-insensitive exact domain/suffix matching (not substring matching). Blocked queries return `NXDOMAIN` (no fake DNSSEC `AD` flag). Does not inspect CNAME targets in allowed replies.
- **Upstream Transport:** Allowed queries use protected sockets to Cloudflare `1.1.1.1` (or `2606:4700:4700::1111` on IPv6-only networks) over TCP port `853` with TLS SNI/hostname `cloudflare-dns.com` and system certificate validation. No cleartext fallback or trust-all verifier.
- **Privacy & Concurrency:** Cloudflare receives unblocked query names and the device's public IP; ScreenKit stores no query history. Uses 4 resolver workers, a 32-task queue, per-socket timeouts, and an `8s` lookup deadline without an app-level DNS cache.
- **Fail-Open Behavior:** Queue saturation returns `SERVFAIL`; three consecutive transport or invalid-reply failures tear down the VPN and restore normal networking automatically (no restart loop). Closing releases the TUN descriptor, sockets, and queued tasks cleanly.

---

## Automated Coverage

Pure-Kotlin unit tests cover: domain suffix/case/trailing-dot matching, malformed list/question rejection, `A`/`AAAA`/`HTTPS` queries, `NXDOMAIN` flags, EDNS bounds, IPv4/UDP/TCP checksums and fragment rejection, UDP-to-TCP fallback, queue saturation, TCP segmentation/duplication/retransmission/`FIN`/`RST`, port `853` isolation, `64 KiB` zero-window/reopen pacing, and shutdown cleanup.

*These unit tests do not exercise Android VPN routing, platform TLS, OEM lifecycles, or live social apps.*

---

## Required Physical-Device Test Matrix

Test across Android 7, 10, 13, 14, and 15 on Wi-Fi and mobile data (dual-stack and IPv6-only/NAT64):

1. **Consent & Rotation:** Enable, deny, and cancel VPN/notification consent; rotate during disclosure and OS dialogs (no route before consent, no blank dialog).
2. **Lifecycle & Teardown:** Open bubble, background app, verify notification, close bubble, reopen, **Turn off**, force-stop, revoke VPN, and restart process. Confirm clean socket/TUN teardown and no disabled auto-restart.
3. **VPN & Private DNS Conflicts:** Verify no silent replacement when another VPN is active; test strict Private DNS enabled/toggled mid-session (must stop cleanly with a clear message).
4. **Resolution & Fallback:** Verify blocked hosts/subdomains return `NXDOMAIN`, lookalikes and normal hosts resolve (`A`, `AAAA`, `HTTPS`), and large replies fall back to TCP without breaking live streaming.
5. **Traffic Audit:** Capture underlying traffic to confirm only DNS routes locally, upstream queries use encrypted port `853`, and invalid/expired/mismatched TLS certificates fail closed without plaintext fallback.
6. **Network Transitions & Fail-Open:** Test Wi-Fi/mobile handoff, captive portals, airplane mode, blocked port `853`, resolver outages, and query bursts. Confirm fail-open tunnel removal, visible off status, and latency/battery/memory impact.
7. **Expected Bypasses:** Confirm app DoH/custom resolvers, cached ads, same-host video ads, and CNAME-only aliases behave as documented, and UI never claims all ads are removed.
8. **False Positives & Zero Logs:** Confirm **Turn off** restores normal DNS and zero domain-bearing logs or diagnostics persist after a session.

Do not represent this feature as production-verified before completing this matrix.
