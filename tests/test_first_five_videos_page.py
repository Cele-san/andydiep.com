from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "first-five-videos" / "index.html"


class FirstFiveVideosPageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = PAGE.read_text(encoding="utf-8")

    def test_is_a_full_document(self):
        self.assertTrue(self.html.startswith("<!doctype html>"))
        self.assertIn('<meta name="viewport"', self.html)
        self.assertIn('href="https://andydiep.com/first-five-videos/"', self.html)
        self.assertIn('content="noindex"', self.html)

    def test_has_the_prompt_with_the_five_approved_questions(self):
        prompt = self.html.split('<pre id="prompt">')[1].split("</pre>")[0]
        for q in ("Which one do I need?", "What does it cost?", "How long does it take?",
                  "What goes wrong?", "How do I tell a good one from a bad one?"):
            self.assertIn(q, prompt)
        self.assertTrue(prompt.startswith("Help me plan the first five YouTube videos for my business."))
        self.assertNotIn("planner", self.html.lower())

    def test_copy_says_when_it_is_blocked(self):
        self.assertIn("navigator.clipboard.writeText", self.html)
        self.assertIn('execCommand("copy")', self.html)
        self.assertIn("Couldn't copy.", self.html)

    def test_page_sends_nothing(self):
        for sender in ("fetch(", "XMLHttpRequest", "sendBeacon", "<form", "localStorage"):
            self.assertNotIn(sender, self.html)

    def test_tracked_like_the_rest_of_the_site(self):
        self.assertIn("https://deppandy.goatcounter.com/count", self.html)
        self.assertIn('location.hostname==="andydiep.com"', self.html)

    def test_no_dashes_in_copy(self):
        self.assertNotIn("\u2014", self.html)
        self.assertNotIn("\u2013", self.html)

    def test_no_claude_artifact_leftovers(self):
        for leftover in ("claude?.hot", "claude:search", "Test copy"):
            self.assertNotIn(leftover, self.html)


if __name__ == "__main__":
    unittest.main()
