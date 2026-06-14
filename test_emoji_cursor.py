import importlib.machinery
import importlib.util
import subprocess
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("emoji-cursor")
loader = importlib.machinery.SourceFileLoader("emoji_cursor", str(SCRIPT))
spec = importlib.util.spec_from_loader(loader.name, loader)
emoji_cursor = importlib.util.module_from_spec(spec)
loader.exec_module(emoji_cursor)


class EmojiCursorTests(unittest.TestCase):
    def test_parse_center_hotspot(self):
        self.assertEqual(emoji_cursor.parse_hotspot("center", 64), (32, 32))

    def test_parse_explicit_hotspot(self):
        self.assertEqual(emoji_cursor.parse_hotspot("4,7", 32), (4, 7))

    def test_reject_outside_hotspot(self):
        with self.assertRaises(ValueError):
            emoji_cursor.parse_hotspot("32,0", 32)

    def test_render_and_build_theme(self):
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary) / "theme"
            emoji_cursor.build_theme("🔥", 48, (24, 24), destination)
            self.assertTrue((destination / "cursors" / "emoji").is_file())
            self.assertTrue((destination / "cursors" / "left_ptr").is_symlink())
            self.assertTrue((destination / "index.theme").is_file())

    def test_empty_emoji_fails_cleanly_noninteractive(self):
        result = subprocess.run(
            [str(SCRIPT), "", "--build-only", "/tmp/emoji-cursor-empty-test"],
            stdin=subprocess.DEVNULL,
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("emoji required in noninteractive mode", result.stderr)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
