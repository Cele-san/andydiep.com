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

    def test_has_the_five_approved_questions(self):
        for q in ("Which one do I need?", "What does it cost?", "How long does it take?",
                  "What goes wrong?", "How do I tell a good one from a bad one?"):
            self.assertIn(f'"{q}"', self.html)
        self.assertNotIn("ten questions", self.html.lower())

    def test_copy_and_print_say_when_they_are_blocked(self):
        self.assertIn("navigator.clipboard.writeText", self.html)
        self.assertIn('execCommand("copy")', self.html)
        self.assertIn("Couldn't copy.", self.html)
        self.assertIn("window.print()", self.html)
        self.assertIn("Printing is blocked in this app.", self.html)

    def test_print_uses_plain_text_copies_of_the_boxes(self):
        # Text boxes cut long notes off on paper, and Safari prints about 7% larger than Chrome.
        self.assertIn("textarea.has{display:none}", self.html)
        self.assertIn("@supports (font:-apple-system-body){.wrap{zoom:.9375}}", self.html)

    def test_notes_stay_in_the_browser(self):
        self.assertIn("Your notes stay in this browser.", self.html)
        self.assertIn("localStorage", self.html)
        for sender in ("fetch(", "XMLHttpRequest", "sendBeacon", "<form"):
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
