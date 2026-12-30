import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from script_helper import analyse, main


class ScriptTests(unittest.TestCase):
    def test_empty(self):
        result = analyse("   ")
        self.assertEqual(result["words"], 0)
        self.assertEqual(result["sentences"], 0)
        self.assertEqual(result["hook"], "")

    def test_hindi_punctuation(self):
        result = analyse("नमस्ते दुनिया। आज क्या होगा? चलो देखें॥")
        self.assertEqual(result["sentences"], 3)
        self.assertEqual(result["hook"], "नमस्ते दुनिया")

    def test_pace(self):
        self.assertEqual(analyse("एक दो तीन चार", 120)["estimated_seconds"], 2.0)

    def test_invalid_pace(self):
        with self.assertRaises(ValueError):
            analyse("hello", 0)

    def test_thresholds(self):
        result = analyse("word " * 23)
        self.assertTrue(result["hook_is_long"])
        self.assertEqual(len(result["long_sentences"]), 1)
        self.assertFalse(analyse("word " * 14)["hook_is_long"])

    def test_cli_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "script.txt"
            path.write_text("नमस्ते दुनिया।", encoding="utf-8-sig")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(main([str(path), "--json"]), 0)
            self.assertEqual(json.loads(out.getvalue())["words"], 2)

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as exc:
                main([str(Path(tmp) / "missing.txt")])
            self.assertEqual(exc.exception.code, 2)
