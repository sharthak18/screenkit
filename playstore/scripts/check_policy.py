#!/usr/bin/env python3
"""Source regression guard, NOT Google approval or a substitute for artifact/device review."""
import pathlib, re, sys, xml.etree.ElementTree as ET
root = pathlib.Path(__file__).resolve().parents[1]
ns = '{http://schemas.android.com/apk/res/android}'
manifest = ET.parse(root/'app/src/main/AndroidManifest.xml').getroot()
forbidden_permissions = {'android.permission.BIND_ACCESSIBILITY_SERVICE','android.permission.BIND_VPN_SERVICE',
    'android.permission.REQUEST_INSTALL_PACKAGES','android.permission.QUERY_ALL_PACKAGES',
    'android.permission.WRITE_SECURE_SETTINGS','android.permission.MANAGE_EXTERNAL_STORAGE'}
errors=[]
for node in manifest.iter():
    for key in ('name','permission'):
        if node.get(ns+key) in forbidden_permissions: errors.append('Forbidden manifest capability: '+node.get(ns+key))
app=manifest.find('application')
if app.get(ns+'usesCleartextTraffic') != 'false': errors.append('Cleartext traffic must be disabled')
patterns=[r'\bVpnService\b',r'\bAccessibilityService\b',r'\bAdBlockVpnService\b',r'\bBlackScreenBypass\b',
          r'\bWebCaptureActivity\b',r'\bScreenKitAutoService\b',r'\bAutoClickScrollOverlay\b',
          r'\bUpdateAndStatsManager\b',r'\btrySystemSecureBypass\b',r'\btryHardwareScreencapFallback\b',
          r'FLAG_WATCH_OUTSIDE_TOUCH',r'Runtime\.getRuntime\(\)\.exec',r'ProcessBuilder\(',r'clearFlags\([^)]*FLAG_SECURE',
          r'github\.com/[^\s"]*/releases/latest/download',r'disable_secure_windows',r'WEB_BYPASS_INJECTION_JS']
for file in (root/'app/src/main').rglob('*'):
    if file.suffix not in ('.kt','.java','.xml'):continue
    text=file.read_text()
    for pattern in patterns:
        if re.search(pattern,text):errors.append(f'{file.relative_to(root)}: forbidden source pattern {pattern}')
settings=(root/'settings.gradle.kts').read_text()
if '../' in settings or 'includeBuild' in settings: errors.append('Play builds must not import the experimental root project')
config=(root/'app/build.gradle.kts').read_text()
for expected in ['targetSdk = 36','compileSdk = 36','applicationId = "com.screenkit.screenrecorder.play"','isDebuggable = false','isMinifyEnabled = true']:
    if expected not in config:errors.append('Missing release setting: '+expected)
if errors:
    print('\n'.join(errors));sys.exit(1)
print('PASS: Play source/manifest boundaries and independent build roots. Store approval/device testing remain manual.')
