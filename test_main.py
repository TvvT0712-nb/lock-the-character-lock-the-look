import importlib.util
import pathlib
import tempfile
import unittest

ROOT = pathlib.Path(__file__).parent


def load():
    spec = importlib.util.spec_from_file_location("entry_main", ROOT / "main.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class EntryTests(unittest.TestCase):
    def test_gate_and_determinism(self):
        module = load()
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp) / "entry.txt"
            module.write_entry(out)
            first = out.read_text(encoding="utf-8")
            module.write_entry(out)
            self.assertEqual(first, out.read_text(encoding="utf-8"))
        self.assertTrue(1 <= len(first) <= 1000)
        self.assertTrue(first.strip())

    def test_judge_criteria_coverage(self):
        text = load().ENTRY.lower()
        for needle in [
            "ref:", "front/side/back", "paste verbatim", "shot:", "neg:",
            "seed", "lora", "wardrobe/props/bg", "match-cut",
            "voice", "lip-sync", "ambience-24db", "music-18db", "sfx",
            "upscale2x", "interp", "deflicker", "h.264", "fix drift",
        ]:
            self.assertIn(needle, text)

    def test_validate_rejects_gate_violations(self):
        module = load()
        for bad in ["", "   ", "x" * 1001, None]:
            with self.assertRaises(ValueError):
                module.validate(bad)
        self.assertEqual(module.validate("x" * 1000), "x" * 1000)

    def test_no_external_or_secret_surface(self):
        src = (ROOT / "main.py").read_text(encoding="utf-8")
        for banned in ["urllib", "requests", "socket", "subprocess",
                       "eval(", "exec(", "os.environ"]:
            self.assertNotIn(banned, src)


if __name__ == "__main__":
    unittest.main()
