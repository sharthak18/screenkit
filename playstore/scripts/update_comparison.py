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
text=f'''# ScreenKit editions — living comparison

**Status:** {config['status']}

## Two independent products in one repository

- **GitHub/experimental app:** root `app/`, `third_party/`, Gradle files and existing APK workflow. Left in place.
- **Google Play edition:** `playstore/` only. Open/build that folder as its own Gradle project. It does not link to the root app or root dependencies.
- Play was forked from GitHub **{config['upstream_version']}**, commit `{config['upstream_commit']}`. Play starts at **{config['play_version']} / code {config['play_version_code']}** with its own release sequence.
- A change to the GitHub app is **not** automatically a Play change. Port selected changes deliberately, review policy/privacy implications and test both editions.
- [Play build and signing guide](playstore/README.md) · [Submission checklist](playstore/publishing/RELEASE_CHECKLIST.md) · [Port log](playstore/PORTING.md)

## What is here, there, missing, and how it works

| Feature | GitHub edition | Play edition | Behavior / limitation / reason |
|---|---|---|---|
{rows}

## How to move a change to Play

1. Build/test it in the root app first. Record its source commit.
2. Decide whether it belongs in Play. Review permissions, network data, store policy and user-facing claims. Never copy restricted capabilities merely hidden from review.
3. Copy/adapt only the required files into `playstore/`; do not replace the folder with a new blanket copy of `app/`.
4. Update Play tests, version code/name when releasing, `edition.json`, publishing/privacy docs and `PORTING.md`.
5. Run `python3 playstore/scripts/check_policy.py`, then `python3 playstore/scripts/update_comparison.py`.
6. Run the independent Play CI including optimized release bundle/lint. Complete real-device checks before submission. Test root separately if it changed.

## How this README stays current

The matrix above is curated in `playstore/edition.json`; the following fingerprints are generated. CI rejects a stale generated comparison after source changes. A fingerprint is not semantic feature detection: the developer must still update the matrix truthfully. Run the generator after editing either edition, and commit both the inventory and README.

| Inventory | Source files | SHA-256 tree fingerprint |
|---|---:|---|
| Current GitHub source | {gn} | `{gh}` |
| Current Play source | {pn} | `{ph}` |

Baseline hashes for individual upstream files are in `playstore/upstream-snapshot.json`; they are provenance, not a sync instruction. Publishing checklists distinguish automated checks from owner/device/Console work. **Nothing is described as Google-approved until it has actually been approved.**
'''
target=root/'README_EDITIONS.md'
if '--check' in sys.argv:
    if not target.exists() or target.read_text()!=text:
        sys.exit('Comparison is stale. Review playstore/edition.json, run python3 playstore/scripts/update_comparison.py, and commit README_EDITIONS.md.')
    print('PASS: comparison inventory matches current source trees')
else:
    target.write_text(text);print(target)
