from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "calculator" / "video" / "index.html"


class VideoCalculatorPageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = PAGE.read_text(encoding="utf-8")

    def test_is_a_full_document(self):
        self.assertTrue(self.html.startswith("<!doctype html>"))
        self.assertIn('<meta name="viewport"', self.html)
        self.assertIn('href="https://andydiep.com/calculator/video/"', self.html)

    def test_defaults_match_the_jan_4_video(self):
        self.assertIn('id="fee" min="25" max="600" step="1" value="117"', self.html)
        self.assertIn('id="days" min="1" max="14" step="0.1" value="4.7"', self.html)
        self.assertIn('id="rounds" min="0" max="6" step="1" value="2"', self.html)
        self.assertIn('id="rd" min="0.5" max="5" step="0.5" value="1.5"', self.html)
        self.assertIn('id="inc" min="1000" max="50000" step="500" value="10000"', self.html)
        self.assertIn('id="hpw" min="10" max="80" step="1" value="40"', self.html)
        self.assertIn('id="rh" min="0.5" max="6" step="0.5" value="1"', self.html)

    def test_names_sticker_price_and_true_cost(self):
        self.assertIn("Sticker price", self.html)
        self.assertIn("True cost", self.html)
        self.assertNotIn("upfront cost", self.html.lower())

    def test_numbers_can_be_typed(self):
        for i in ("fee", "days", "rounds", "rh", "rd", "inc", "hpw", "vids", "plan"):
            self.assertIn(f'id="{i}-o" type="text" inputmode="decimal"', self.html)

    def test_typed_numbers_are_used_as_typed(self):
        # The maths reads val, not the slider, which snaps to its step and clamps to its range.
        self.assertIn("const v = Object.assign({}, val);", self.html)
        self.assertNotIn("el.max = n", self.html)
        self.assertNotIn("replace(/[^0-9.]/g", self.html)  # turned -117 into 117

    def test_breakdown_uses_the_page_tie_and_never_shows_minus_zero(self):
        self.assertIn("vc_difference: tri(tie ? 0 : perVideo)", self.html)
        self.assertIn("n < 0 && /[1-9]/.test(t)", self.html)

    def test_spaces_inside_a_number_are_not_removed(self):
        self.assertIn(".exec(text.trim()", self.html)
        self.assertNotIn(r"text.replace(/\s/g", self.html)  # turned "117 25" into 11,725

    def test_every_typed_number_has_a_limit(self):
        for i in ("fee", "days", "rounds", "rh", "rd", "inc", "hpw", "vids", "plan"):
            self.assertRegex(self.html, rf"\b{i}: \[[\d.]+, \d+\]")
        self.assertIn("Still using ", self.html)

    def test_a_tie_has_its_own_sentence(self):
        # Judged on the month, so 49 cents on 40 videos ($20 a month) is not called a tie.
        self.assertIn("const tie = Math.abs(saved) < 0.5", self.html)
        self.assertIn("both cost about the same", self.html)

    def test_time_labels_say_what_each_number_is(self):
        self.assertIn("Editor: wait until it's done", self.html)
        self.assertIn("With Claude: your time on notes", self.html)
        self.assertIn("Claude's editing time isn't counted.", self.html)

    def test_breakdown_is_emailed_through_kit(self):
        self.assertIn('id="gate-form"', self.html)
        self.assertIn('id="gate-done" hidden', self.html)
        self.assertIn('https://app.kit.com/forms/', self.html)
        for f in ('vc_inputs', 'vc_sticker', 'vc_notes', 'vc_true_cost', 'vc_plan',
                  'vc_claude_cost', 'vc_difference', 'vc_wait'):
            self.assertIn(f, self.html)
        self.assertNotIn('id="bd"', self.html)

    def test_kit_security_check_is_handled(self):
        # Kit answers "quarantined" when it wants a security check. A no-cors post hides that
        # and the visitor sees "Check your inbox" with no signup, so the page must read the reply.
        self.assertNotIn("no-cors", self.html)
        self.assertIn("Accept: 'application/json'", self.html)
        self.assertIn("'quarantined'", self.html)
        self.assertIn("ckjs:guard:confirmed", self.html)
        self.assertIn("https://app.kit.com", self.html)

    def test_tracked_like_the_rest_of_the_site(self):
        self.assertIn("https://deppandy.goatcounter.com/count", self.html)
        self.assertIn("calculator-video-book-click", self.html)
        self.assertIn("utm_", self.html)

    def test_no_em_dashes_in_copy(self):
        self.assertNotIn("\u2014", self.html)

    def test_ready_to_go_live_kit_form_is_set(self):
        """Fails on purpose until the Kit form ID is in. Must pass before merge (merge = live)."""
        self.assertFalse("const KIT_FORM_ID = '';" in self.html, "Kit form ID not set: the email box would not collect emails")

    def test_no_claude_artifact_leftovers(self):
        for leftover in ("claude?.hot", "claude:search"):
            self.assertNotIn(leftover, self.html)


if __name__ == "__main__":
    unittest.main()
