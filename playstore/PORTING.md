# Selective port log and process

## Initial fork

Source: GitHub edition 2.2.2, `1f22c4f8a4ec61c73a25110e5ed8017c81fa99ca`.
Copied a source snapshot, including the bubble touch hotfix and transport security fixes. No root app source was modified. Then removed Play-excluded source modules and capabilities, introduced a separate package/build, API 36 targeting, privacy/publication configuration and independent validation. RTMP is rejected; RTMPS remains.

## Every later port must record

- Source commit and feature/fix.
- Files copied/adapted, including dependencies/resources/manifest impact.
- Permission, privacy, platform-policy and security review.
- Tests run and link to successful Play build; physical-device evidence separately.
- User-visible behavior and limitations; update `edition.json`, regenerate `README_EDITIONS.md`.
- Play version increment if being released, and changes to store declarations/listing/policy.

Do not blanket-copy `app/` over this edition. Never restore banned features via hidden toggles, downloaded modules or server switches after review. Do not assume an existing declaration covers new capabilities. Use a PR for each selective port.

Security fixes are not optional merely because snapshots are separate: assess both editions and record whether each needs the fix.
