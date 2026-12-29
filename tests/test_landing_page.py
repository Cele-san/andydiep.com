from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
CALENDLY_URL = "https://calendly.com/diepdigitalmedia-4upt/45-min-ai-editing-chat"


class LandingPageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = INDEX.read_text(encoding="utf-8")

    def test_is_a_full_document(self):
        self.assertTrue(self.html.startswith("<!doctype html>"))
        self.assertIn('<meta name="viewport"', self.html)

    def test_has_the_offer_and_booking(self):
        self.assertIn("10x your content without hiring another editor.", self.html)
        self.assertIn("The 10x Content System", self.html)
        self.assertIn(CALENDLY_URL, self.html)
        self.assertIn("calendly-inline-widget", self.html)

    def test_no_review_leftovers(self):
        for leftover in ("REVIEW DRAFT", "review draft", "PLACEHOLDER", "noindex", "Leave a note"):
            self.assertNotIn(leftover, self.html)

    def test_carles_last_initial_only(self):
        self.assertIn("Carles A.", self.html)

    # ---- the two ways from here to the calculator, and the way back ----
    def test_results_section_links_to_the_calculator(self):
        quote = self.html.index("agency owner and coaching client</cite></blockquote>")
        section = self.html[quote:self.html.index("</section>", quote)]
        links = re.findall(r'<a [^>]*href="/calculator/"[^>]*>', section)
        self.assertEqual(len(links), 1)
        self.assertIn('data-goatcounter-click="calculator-link-results"', links[0])

    def test_footer_links_to_the_calculator(self):
        footer = self.html[self.html.index("<footer"):self.html.index("</footer>")]
        self.assertEqual(footer.count('href="/calculator/"'), 1)

    def test_calculator_comes_back_to_one_booking_step(self):
        self.assertTrue((ROOT / "calculator" / "index.html").is_file())
        self.assertEqual(len(re.findall(r'\bid="step-2"', self.html)), 1)

    def test_results_link_can_wrap_on_a_narrow_phone(self):
        rule = re.search(r"\.calc-link a\{([^}]*)\}", self.html).group(1)
        self.assertNotIn("nowrap", rule)
        for wanted in ("white-space:normal", "min-width:0", "overflow-wrap:anywhere"):
            self.assertIn(wanted, rule)


if __name__ == "__main__":
    unittest.main()
