"""Ensure the installed and linked Capacitor 8 Haptics class is registered.

Run from the mobile project directory immediately after cap sync ios.
Do not add a class name to the manifest unless its native package is present
and included in the generated iOS dependency configuration.
"""
import json
from pathlib import Path
import re


def ensure_native_haptics(root):
    package = root / 'node_modules/@capacitor/haptics'
    metadata_path = package / 'package.json'
    if not metadata_path.is_file():
        raise RuntimeError('Haptics npm package not installed')
    metadata = json.loads(metadata_path.read_text())
    if metadata.get('version') != '8.0.2':
        raise RuntimeError(f"Incompatible Haptics version: {metadata.get('version')}; expected 8.0.2")
    ios = package / metadata['capacitor']['ios']['src']
    sources = [p.read_text() for p in ios.rglob('*.swift') if p.name == 'HapticsPlugin.swift']
    if not any('@objc(HapticsPlugin)' in s and 'CAPBridgedPlugin' in s
               and re.search(r'jsName\s*=\s*"Haptics"', s) for s in sources):
        raise RuntimeError('Installed Haptics has no native bridged HapticsPlugin class')

    app = root / 'ios/App'
    spm = app / 'CapApp-SPM/Package.swift'
    podfile = app / 'Podfile'
    if spm.is_file():
        manifest = spm.read_text()
        # Both the local dependency and its target product must be referenced.
        linked = ('node_modules/@capacitor/haptics' in manifest
                  and re.search(r'\.product\(\s*name:\s*"CapacitorHaptics"', manifest))
    elif podfile.is_file():
        linked = bool(re.search(r"pod\s+['\"]CapacitorHaptics['\"]", podfile.read_text())
                      and 'node_modules/@capacitor/haptics' in podfile.read_text())
    else:
        linked = False
    if not linked:
        raise RuntimeError('Haptics is installed but not linked in the generated iOS project')

    config = app / 'App/capacitor.config.json'
    data = json.loads(config.read_text())
    classes = data.get('packageClassList')
    if not isinstance(classes, list):
        raise RuntimeError('Capacitor did not produce a native plugin registration list')
    count = classes.count('HapticsPlugin')
    if count > 1:
        raise RuntimeError('Duplicate HapticsPlugin entries in native registration list')
    if count == 0:
        classes.append('HapticsPlugin')
        config.write_text(json.dumps(data, indent=2) + '\n')
        print('Registered linked native HapticsPlugin explicitly')
    print(f'PASS: Haptics {metadata["version"]} installed, linked and registered')
    print('Native plugin classes:', ', '.join(classes))


if __name__ == '__main__':
    try:
        ensure_native_haptics(Path.cwd())
    except (RuntimeError, OSError, ValueError, KeyError) as exc:
        raise SystemExit(f'ERROR: {exc}') from exc
