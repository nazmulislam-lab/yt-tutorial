import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from timing import clock, measure  # noqa: E402


def script(words, size="short", head="", tail=""):
    return (f"# T\nsize: {size}\nwpm: 150\n\n## Open\nSCREEN: x\nSAY: hi\nWAIT: 10\n"
            f"{head}\n## Body\n" + "SCREEN: y\nSAY: " + "\nSCREEN: y\nSAY: ".join(
                ["word " * 50] * (words // 50)) + f"\n{tail}\n## End\nWAIT: 12\n")


class Timing(unittest.TestCase):
    def fixes(self, text, **kw):
        return "\n".join(measure(text, **kw)["fixes"])

    def test_example_is_clean(self):
        for f in (ROOT / "examples").glob("*.md"):
            self.assertEqual(self.fixes(f.read_text()), "", f.name)

    def test_time_is_words_plus_waits(self):
        self.assertAlmostEqual(measure(script(150))["total"], 60 + 0.4 + 22)

    def test_size_ranges(self):
        self.assertEqual(self.fixes(script(500)), "")
        self.assertIn("over the short", self.fixes(script(900)))
        self.assertIn("under the medium", self.fixes(script(900, "medium")))
        self.assertEqual(self.fixes(script(1500, "medium")), "")
        self.assertEqual(self.fixes(script(3500, "large")), "")

    def test_flags(self):
        self.assertIn("blank to fill: your time", self.fixes(script(50, tail="SAY: {{your time}}")))
        self.assertIn("no CHECK", self.fixes(script(50, tail="DO: click")))
        self.assertIn("one screen", self.fixes(script(50, tail="SAY: " + "a " * 90)))
        self.assertIn("opening runs", self.fixes(script(50, head="WAIT: 9")))
        self.assertIn("before the first SCREEN", self.fixes("size: short\n## A\nSAY: hi"))

    def test_bad_input(self):
        for text in ("", "size: huge\n## A\nWAIT: 1", "size: short\n## A\nWAIT: soon",
                     "size: short\n## A\nloose text", "size: short\nwpm: 0\n## A\nWAIT: 1"):
            with self.assertRaises(ValueError):
                measure(text)

    def test_clock(self):
        self.assertEqual((clock(59.6), clock(3661)), ("1:00", "1:01:01"))


if __name__ == "__main__":
    unittest.main()
