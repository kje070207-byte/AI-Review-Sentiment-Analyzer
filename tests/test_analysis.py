import unittest
import pandas as pd
from analysis import build_result_dataframe, summarize_results

class AnalysisTests(unittest.TestCase):
    def test_summary(self):
        reviews = ["Great!", "Bad."]
        predictions = [
            {"label": "POSITIVE", "score": 0.99},
            {"label": "NEGATIVE", "score": 0.95},
        ]
        result = summarize_results(build_result_dataframe(reviews, predictions))
        self.assertEqual(result["total"], 2)
        self.assertEqual(result["positive_rate"], 50.0)
        self.assertEqual(result["negative_rate"], 50.0)

    def test_empty_summary(self):
        empty = pd.DataFrame(columns=["review", "sentiment", "confidence"])
        self.assertEqual(summarize_results(empty)["total"], 0)

if __name__ == "__main__":
    unittest.main()
