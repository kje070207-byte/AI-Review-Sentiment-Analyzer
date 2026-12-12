import unittest
from unittest.mock import patch

import sentiment


class FakePipeline:
    def __call__(self, text):
        return [{"label": "POSITIVE", "score": 0.98}]


class SentimentTests(unittest.TestCase):
    def setUp(self):
        sentiment.load_model.cache_clear()

    def tearDown(self):
        sentiment.load_model.cache_clear()

    @patch("sentiment.load_model", return_value=FakePipeline())
    def test_analyze_text_returns_label_and_score(self, mocked_model):
        result = sentiment.analyze_text("This product is excellent.")

        self.assertEqual(result["label"], "POSITIVE")
        self.assertAlmostEqual(result["score"], 0.98)
        mocked_model.assert_called_once()

    def test_empty_text_raises_value_error(self):
        with self.assertRaises(ValueError):
            sentiment.analyze_text("   ")

    def test_non_string_raises_type_error(self):
        with self.assertRaises(TypeError):
            sentiment.analyze_text(123)

    @patch("sentiment.load_model", return_value=FakePipeline())
    def test_analyze_reviews_keeps_order_and_skips_empty(self, mocked_model):
        results = sentiment.analyze_reviews([
            "Great item!",
            "   ",
            "Works well."
        ])

        self.assertEqual(len(results), 3)
        self.assertEqual(results[0]["label"], "POSITIVE")
        self.assertEqual(results[1]["label"], "SKIPPED")
        self.assertEqual(results[2]["label"], "POSITIVE")
        self.assertEqual(mocked_model.call_count, 2)


if __name__ == "__main__":
    unittest.main()
