import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shared"))
import check_style as cs  # noqa: E402

BAD = "\u0634\u0643\u0631\u064b\u0627"   # fathatan before alif
GOOD = "\u0634\u0643\u0631\u0627\u064b"  # fathatan after alif


class CheckStyleTest(unittest.TestCase):
    def test_commas_are_errors(self):
        for ch in ["\u060c", ",", "\u061b", ";"]:
            self.assertTrue(cs.check(f"a{ch} b")[0], ch)

    def test_tanween_is_fixed(self):
        self.assertTrue(cs.check(BAD)[0])
        self.assertEqual(cs.fix(BAD), GOOD)
        self.assertEqual(cs.check(GOOD), ([], []))

    def test_quoted_text_is_untouched(self):
        text = f"«{BAD}\u060c نص منقول»"
        self.assertEqual(cs.fix(text), text)
        self.assertEqual(cs.check(text)[0], [])


if __name__ == "__main__":
    unittest.main()
