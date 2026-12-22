"""Regression check for missing native Haptics registration."""
import contextlib
import io
import json
from pathlib import Path
import runpy
import tempfile
import unittest

ensure = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                            'scripts/ensure-native-haptics.py'))['ensure_native_haptics']


class NativeHapticsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.package = self.root / 'node_modules/@capacitor/haptics'
        self.source = self.package / 'ios/Sources/HapticsPlugin/HapticsPlugin.swift'
        self.source.parent.mkdir(parents=True)
        self.source.write_text('@objc(HapticsPlugin)\npublic class HapticsPlugin: CAPPlugin, CAPBridgedPlugin {\npublic let jsName = "Haptics"\n}')
        self.metadata = self.package / 'package.json'
        self.metadata.write_text(json.dumps({'version': '8.0.2', 'capacitor': {'ios': {'src': 'ios'}}}))
        self.config = self.root / 'ios/App/App/capacitor.config.json'
        self.config.parent.mkdir(parents=True)
        self.initial = {'appId': 'com.yayeverybody.scrobble', 'packageClassList': ['AppPlugin', 'SharePlugin', 'PushNotificationsPlugin']}
        self.config.write_text(json.dumps(self.initial))
        self.spm = self.root / 'ios/App/CapApp-SPM/Package.swift'
        self.spm.parent.mkdir(parents=True)
        self.spm.write_text('.package(name: "CapacitorHaptics", path: "../../../node_modules/@capacitor/haptics"),\n.product(name: "CapacitorHaptics", package: "CapacitorHaptics")')

    def repair(self):
        with contextlib.redirect_stdout(io.StringIO()):
            ensure(self.root)

    def test_repair_is_idempotent_and_preserves_other_plugins(self):
        self.repair()
        self.repair()
        expected = dict(self.initial, packageClassList=self.initial['packageClassList'] + ['HapticsPlugin'])
        self.assertEqual(json.loads(self.config.read_text()), expected)

    def test_cocoapods(self):
        self.spm.unlink()
        (self.root / 'ios/App/Podfile').write_text("pod 'CapacitorHaptics', :path => '../../node_modules/@capacitor/haptics'")
        self.repair()
        self.assertIn('HapticsPlugin', json.loads(self.config.read_text())['packageClassList'])

    def test_missing_link_does_not_fake_registration(self):
        self.spm.write_text('// Haptics is missing')
        with self.assertRaisesRegex(RuntimeError, 'not linked'):
            self.repair()
        self.assertEqual(json.loads(self.config.read_text()), self.initial)

    def test_missing_native_class(self):
        self.source.unlink()
        with self.assertRaisesRegex(RuntimeError, 'no native bridged'):
            self.repair()

    def test_missing_package(self):
        self.metadata.unlink()
        with self.assertRaisesRegex(RuntimeError, 'not installed'):
            self.repair()

    def test_wrong_major(self):
        self.metadata.write_text(json.dumps({'version': '9.0.0'}))
        with self.assertRaisesRegex(RuntimeError, 'Incompatible Haptics'):
            self.repair()


if __name__ == '__main__':
    unittest.main()
