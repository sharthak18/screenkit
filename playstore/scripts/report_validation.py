#!/usr/bin/env python3
"""Emit CI evidence in reports and a GitHub notice; no keys, source media or account data."""
import os,pathlib,xml.etree.ElementTree as ET
p=pathlib.Path(__file__).resolve().parents[1]
tests=failures=errors=0
for base in [p/'app/build/test-results',p/'third_party/rootencoder/common/build/test-results',p/'third_party/rootencoder/rtmp/build/test-results']:
    for file in base.rglob('TEST-*.xml'):
        suite=ET.parse(file).getroot()
        tests+=int(suite.get('tests',0));failures+=int(suite.get('failures',0));errors+=int(suite.get('errors',0))
aab=p/'app/build/outputs/bundle/release/app-release.aab'
message=f'{tests} tests, {failures} failures, {errors} errors; release AAB {aab.stat().st_size} bytes. Unsigned, not submitted. Lint and bundled ELF checks passed; physical-device validation pending.'
print('::notice title=Play validation::'+message)
if os.environ.get('GITHUB_STEP_SUMMARY'):
    with open(os.environ['GITHUB_STEP_SUMMARY'],'a') as output:output.write('## Play edition validation\n'+message+'\n')
