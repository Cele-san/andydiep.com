from pathlib import Path
import unittest

PAGE = Path(__file__).resolve().parents[1] / "strategy-call" / "index.html"


class StrategyCallRedirectTests(unittest.TestCase):
    """The old page sends people to the home page and keeps the link's tracking tags."""

    def test_redirects_home(self):
        html = PAGE.read_text(encoding="utf-8")
        self.assertIn("location.replace('/'+location.search+location.hash)", html)
        self.assertIn('http-equiv="refresh"', html)
        self.assertIn('<a href="/">', html)
        self.assertNotIn("program to sell", html)


if __name__ == "__main__":
    unittest.main()
