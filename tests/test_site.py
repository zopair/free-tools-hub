from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class CustomerHubContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (ROOT / "index.html").read_text(encoding="utf-8")

    def test_arabic_first_and_english_toggle_exist(self):
        self.assertIn('<html lang="ar" dir="rtl">', self.html)
        self.assertIn('id="language"', self.html)
        self.assertIn('data-en=', self.html)

    def test_four_problem_led_tools_exist(self):
        for marker in ("hotel-commission-form", "profit-form", "csv-input", "resume-check-form"):
            self.assertIn(marker, self.html)

    def test_paid_product_handoffs_use_known_permalink_or_store(self):
        for slug in ("ukrnwt", "sxyoes", "hdzzf"):
            self.assertIn("https://zopair.gumroad.com/l/" + slug, self.html)
        self.assertIn("https://zopair.gumroad.com?utm_source=free-tools-hub", self.html)

    def test_no_tracking_and_local_processing_are_disclosed(self):
        self.assertIn("لا تتبع أو تحليلات", self.html)
        self.assertIn("Your file stays in your browser", self.html)

    def test_accessible_live_results_exist(self):
        self.assertGreaterEqual(self.html.count('aria-live="polite"'), 4)

if __name__ == "__main__":
    unittest.main()
