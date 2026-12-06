#!/usr/bin/env python3
"""Explicit human gates; these attestations are not a claim of Google approval."""
import json,pathlib,sys
root=pathlib.Path(__file__).resolve().parents[1]
gates=json.loads((root/'publishing/readiness.json').read_text())
required = {'package_identity_confirmed', 'publisher_and_support_verified', 'privacy_policy_hosted_and_reviewed'} if '--signing-candidate' in sys.argv else set(gates)
missing=[key for key in sorted(required) if gates.get(key) is not True]
if not required: sys.exit('Readiness manifest is empty; review the publishing checklist.')
if missing: sys.exit('Submission gates still incomplete:\n- '+'\n- '.join(missing))
print('Owner attestations complete. Signing configuration, artifact validation and Play review are still enforced separately.')
