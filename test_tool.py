import unittest
from pathlib import Path


class TestDiffChecker(unittest.TestCase):
    def test_zero_deps_and_features(self):
        html = (Path(__file__).resolve().parent / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("<script src=", html.lower())
        for tok in ("lcsDiff", "runDiff", "d-add", "d-del", "https://ko-fi.com/creekyank"):
            self.assertIn(tok, html)


if __name__ == "__main__":
    unittest.main()
