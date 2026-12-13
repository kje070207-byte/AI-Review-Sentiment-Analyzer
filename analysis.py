"""Team member 3: calculate review statistics."""
import pandas as pd

def build_result_dataframe(reviews: list[str], predictions: list[dict]) -> pd.DataFrame:
    if len(reviews) != len(predictions):
        raise ValueError("Review count and prediction count do not match.")
    return pd.DataFrame([
        {
            "review": str(review),
            "sentiment": prediction["label"],
            "confidence": round(float(prediction["score"]) * 100, 2),
        }
        for review, prediction in zip(reviews, predictions)
    ])

def summarize_results(results: pd.DataFrame) -> dict:
    if results.empty:
        return {"total": 0, "positive": 0, "negative": 0,
                "positive_rate": 0.0, "negative_rate": 0.0}
    counts = results["sentiment"].value_counts()
    positive = int(counts.get("POSITIVE", 0))
    negative = int(counts.get("NEGATIVE", 0))
    total = positive + negative
    return {
        "total": total,
        "positive": positive,
        "negative": negative,
        "positive_rate": round(positive / total * 100, 1) if total else 0.0,
        "negative_rate": round(negative / total * 100, 1) if total else 0.0,
    }
