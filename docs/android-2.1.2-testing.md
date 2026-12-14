# Android v2.1.2 Regression Checklist

## Automated Coverage

Automated policy tests cover ad-label flicker between consecutive ads with a `0.2s` timer, full viewing delay after the 2-second ad-end confirmation, Hold and unsupported-window interruptions, and visible **Skip ad** cooldowns alongside existing parser and streaming suites.

---

## Physical-Device Checks (Not Run in Sandbox)

- **Floating Menu Layout:** Confirm **Zoom** is removed from the floating bubble menu while **Long SS**, **Script**, **Badge**, scrolling, and recording remain functional.
- **Smart Playback Inspection:** Verify Smart off performs zero player inspection. With Smart on, verify visible **Skip ad** detection works on the button itself or within up to two small, non-scrollable parent containers—and never clicks hidden, disabled, cross-package, broad, or scrollable containers.
- **Ad-Pod Stability:** Test YouTube and Facebook ad pods to confirm flickering ad labels do not trigger **Next**, and that normal content receives a fresh viewing timer after a stable 2-second ad disappearance. Test long mid-roll ads and resumption.
- **Controls & Interruptions:** Test skip cooldowns, Hold/Resume, manual Next, app switching, and Accessibility service revocation.
- **Scope:** Confirm no root access, network filtering, or new permissions were added, and that unskippable ads remain unskippable. *(Heuristics cannot cover every app version or locale; hidden controls fall back to timed mode or manual Hold/Next.)*
