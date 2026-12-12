"""
Team Member 1: AI Sentiment Analysis Module
Project: AI Review Sentiment Analyzer

Uses a pretrained Hugging Face text-classification model.
Default model is English-only; do not interpret Korean reviews with this model.
"""
from functools import lru_cache
from typing import Any

from transformers import pipeline

MODEL_NAME = "distilbert/distilbert-base-uncased-finetuned-sst-2-english"
MAX_INPUT_LENGTH = 512


@lru_cache(maxsize=1)
def load_model():
    """
    Load the pretrained sentiment-analysis pipeline once and reuse it.

    The first call may download model files from Hugging Face,
    so an internet connection is required on first use.
    """
    return pipeline(
        task="sentiment-analysis",
        model=MODEL_NAME,
    )


def analyze_text(text: str) -> dict[str, Any]:
    """
    Analyze one English review.

    Args:
        text: Review text entered by the user.

    Returns:
        A dictionary with:
        - label: 'POSITIVE' or 'NEGATIVE'
        - score: model confidence-like score between 0 and 1

    Raises:
        TypeError: if text is not a string.
        ValueError: if text is empty after trimming.
    """
    if not isinstance(text, str):
        raise TypeError("Review must be a string.")

    cleaned_text = text.strip()
    if not cleaned_text:
        raise ValueError("Review text cannot be empty.")

    # The model has a finite input length. Keep the beginning of the review.
    model_input = cleaned_text[:MAX_INPUT_LENGTH]
    prediction = load_model()(model_input)[0]

    label = str(prediction["label"]).upper()
    if label not in {"POSITIVE", "NEGATIVE"}:
        raise ValueError(f"Unexpected model label: {label}")

    score = float(prediction["score"])
    if not 0.0 <= score <= 1.0:
        raise ValueError(f"Unexpected model score: {score}")

    return {
        "label": label,
        "score": score,
    }


def analyze_reviews(reviews: list[str]) -> list[dict[str, Any]]:
    """
    Analyze multiple reviews in their original order.

    Empty strings are marked as SKIPPED instead of being sent to the model.
    """
    results = []

    for review in reviews:
        if not isinstance(review, str):
            raise TypeError("Every review must be a string.")

        if not review.strip():
            results.append({
                "label": "SKIPPED",
                "score": 0.0,
            })
        else:
            results.append(analyze_text(review))

    return results
