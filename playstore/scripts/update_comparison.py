#!/usr/bin/env python3
"""Regenerate the comparison inventory. Review edition.json semantics whenever porting a feature."""
import hashlib,json,pathlib,sys
play=pathlib.Path(__file__).resolve().parents[1];root=play.parent
config=json.loads((play/'edition.json').read_text())
def digest(base):
    h=hashlib.sha256();count=0
    for top in ['app','third_party','settings.gradle.kts','build.gradle.kts','gradle.properties']:
        p=base/top
        files=sorted(p.rglob('*')) if p.is_dir() else [p]
        for f in files:
            if not f.is_file() or any(v in f.relative_to(base).parts for v in ['build','.gradle']):continue
            count+=1;h.update(str(f.relative_to(base)).encode());h.update(f.read_bytes())
    return count,h.hexdigest()
gn,gh=digest(root);pn,ph=digest(play)
rows='\n'.join('| '+' | '.join(row)+' |' for row in config['features'])
text=f'''# ScreenKit Editions — Feature & Architecture Comparison

> **Release Status:** {config['status']}

## Two Independent Products in One Repository

- **GitHub / Experimental Edition:** Root `app/`, `third_party/`, Gradle configuration, and existing APK release workflow.
- **Google Play Edition:** Self-contained inside `playstore/`. Open and build `playstore/` as its own Gradle project; it does not link to root `app/` or root dependencies.
- **Fork Baseline:** Branched from GitHub Edition **{config['upstream_version']}** (commit `{config['upstream_commit']}`). The Play Edition starts at **{config['play_version']} (versionCode {config['play_version_code']})** with an independent release sequence.
- **Selective Porting:** Changes in the GitHub Edition do **not** flow automatically to Play. Port selected changes deliberately after reviewing Play policy, permissions, and privacy disclosures, and validate both editions independently.

**Related Play Documentation:** [Play Build & Signing Guide](playstore/README.md) · [Submission Checklist](playstore/publishing/RELEASE_CHECKLIST.md) · [Selective Port Log](playstore/PORTING.md)

## Feature & Capability Matrix

| Feature / Tool | GitHub Edition | Play Edition | Behavior, Limitations & Rationale |
|---|---|---|---|
{rows}

## Selective Porting Workflow

1. Implement and test the change in the root GitHub Edition first, and record the source commit hash.
2. Evaluate Play suitability: review required permissions, network data handling, Play policy compliance, and user-facing claims. Never port restricted capabilities behind hidden toggles.
3. Copy or adapt only the required files into `playstore/`; never overwrite `playstore/` with a blanket copy of `app/`.
4. Update Play unit tests, `versionCode`/`versionName` (when releasing), `playstore/edition.json`, publishing/privacy docs, and `playstore/PORTING.md`.
5. Run `python3 playstore/scripts/check_policy.py` followed by `python3 playstore/scripts/update_comparison.py`.
6. Run the independent Play CI suite (unit tests, `bundleRelease`, `lintRelease`), complete physical-device verification, and test the root edition separately if modified.

## Keeping This Document Current

The feature matrix above is curated in `playstore/edition.json`, while the source tree fingerprints below are generated automatically. CI fails if this comparison becomes stale after source changes. Because a SHA-256 fingerprint does not verify semantic feature descriptions, maintainers must keep `playstore/edition.json` accurate and commit both files together.

| Source Tree | Tracked Files | SHA-256 Fingerprint |
|---|---:|---|
| GitHub Edition (`app/`, `third_party/`, root Gradle) | {gn} | `{gh}` |
| Play Edition (`playstore/app/`, `playstore/third_party/`, Play Gradle) | {pn} | `{ph}` |

Per-file baseline hashes in `playstore/upstream-snapshot.json` record provenance only and are not a sync instruction. Publishing checklists separate automated checks from owner, device, and Play Console tasks. **No capability or build is described as Google-approved until actual Play Console approval is granted.**
'''
target=root/'README_EDITIONS.md'
if '--check' in sys.argv:
    if not target.exists() or target.read_text()!=text:
        sys.exit('Comparison is stale. Review playstore/edition.json, run python3 playstore/scripts/update_comparison.py, and commit README_EDITIONS.md.')
    print('PASS: comparison inventory matches current source trees')
else:
    target.write_text(text);print(target)
