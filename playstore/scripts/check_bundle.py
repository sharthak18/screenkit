#!/usr/bin/env python3
"""Verify bundled ELF LOAD alignment for 16KB pages; no claim of runtime device validation."""
import sys, zipfile, struct
path=sys.argv[1]; errors=[]; count=0; abis=set()
with zipfile.ZipFile(path) as archive:
    if not any(n.endswith('manifest/AndroidManifest.xml') for n in archive.namelist()): errors.append('Not an Android App Bundle')
    for name in archive.namelist():
        if not name.endswith('.so'):continue
        count+=1;data=archive.read(name);abis.add(name.split('/')[-2])
        if data[:4]!=b'\x7fELF':errors.append(name+': not ELF');continue
        endian='<' if data[5]==1 else '>'
        if data[4]==2:
            off=struct.unpack_from(endian+'Q',data,32)[0];size,num=struct.unpack_from(endian+'HH',data,54)
            for i in range(num):
                typ,flags,offset,virtual,physical,filesz,memsz,align=struct.unpack_from(endian+'IIQQQQQQ',data,off+i*size)
                if typ==1 and (align<16384 or offset%16384!=virtual%16384):errors.append(name+': LOAD segment is not 16KB compatible')
        elif data[4]==1:
            # 16KB Android devices use 64-bit ABIs; still require a corresponding 64-bit variant below.
            pass
        else: errors.append(name+': unknown ELF class')
for arch,required in [('armeabi-v7a','arm64-v8a'),('x86','x86_64')]:
    if arch in abis and required not in abis:errors.append('Missing 64-bit ABI '+required)
if errors: print('\n'.join(errors));sys.exit(1)
print(f'PASS: inspected {count} native libraries in {path}; install/runtime testing still required.')
