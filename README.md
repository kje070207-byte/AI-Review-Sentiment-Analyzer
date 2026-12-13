# 💬 AI Review Sentiment Analyzer

## 1. Project Overview

AI Review Sentiment Analyzer is a web application that uses a pre-trained AI model from Hugging Face to analyze the sentiment of English product reviews.

Users can enter a single review or upload a CSV file containing multiple reviews. The application classifies each review as positive or negative and displays the prediction score. For multiple reviews, it also provides a statistical summary, a sentiment distribution chart, and an option to download the results as a CSV file.

## 2. Main Features

- **Single Review Analysis:** Enter an English product review and analyze its sentiment.
- **CSV Review Analysis:** Upload a CSV file to analyze multiple reviews at once.
- **Sentiment Classification:** Classify reviews as `POSITIVE` or `NEGATIVE`.
- **Prediction Score:** Display the model's score for each prediction.
- **Statistical Summary:** Show the number and percentage of positive and negative reviews.
- **Data Visualization:** Display the sentiment distribution in a pie chart.
- **CSV Download:** Download the analysis results as a CSV file.

> **Note:** The model is designed for English reviews. Korean reviews may not be analyzed accurately. The prediction score is a model score, not a guarantee that the prediction is correct.

## 3. Demo

### Single Review Analysis

The screenshot below shows the application analyzing an English product review and displaying its predicted sentiment and score.

![Single Review Analysis](docs/demo.png)

### Multiple Review Analysis

Upload a CSV file containing a column named `review` to analyze multiple reviews. The application displays a statistical summary, a sentiment distribution chart, detailed results, and a CSV download option.

## 4. Technologies & Dependencies

| Technology / Package | Version |
|---|---|
| Python | 3.12 (tested locally) |
| Transformers | `>=4.40,<5` |
| PyTorch | `>=2.2` |
| Streamlit | Installed via `requirements.txt` |
| Pandas | Installed via `requirements.txt` |
| Matplotlib | Installed via `requirements.txt` |

Install all required packages with `pip install -r requirements.txt`.

## 5. AI Model

- **Model:** [DistilBERT fine-tuned on SST-2](https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english)
- **Platform:** Hugging Face
- **Library:** Transformers
- **Task:** English sentiment analysis
- **Output labels:** `POSITIVE` / `NEGATIVE`

## 6. Installation & Usage

### 1) Clone the Repository

```bash
git clone https://github.com/kje070207-byte/AI-Review-Sentiment-Analyzer.git
cd AI-Review-Sentiment-Analyzer
```

### 2) Create and Activate a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3) Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4) Run the Application

```bash
streamlit run app.py
```

Open the local URL shown in the terminal in your web browser.

### 5) Analyze Reviews

**Single review**
1. Open the **리뷰 하나 분석하기** tab.
2. Enter an English product review.
3. Click **감정 분석**.
4. Check the predicted sentiment and score.

**Multiple reviews**
1. Open the **여러 리뷰 분석하기** tab.
2. Upload a CSV file containing a column named `review` (one review per row).
3. Click **전체 리뷰 분석**.
4. Check the summary, chart, and detailed results.
5. Download the results as a CSV file if needed.

## 7. Project Structure

```text
AI-Review-Sentiment-Analyzer/
├── app.py
├── sentiment.py
├── analysis.py
├── visualization.py
├── requirements.txt
├── README.md
├── tests/
│   └── test_sentiment.py
└── docs/
    └── demo.png
```

## 8. Team Contributions

| Team Member | Contribution | Main File |
|---|---|---|
| Member 1 | AI sentiment analysis using Hugging Face | `sentiment.py` |
| Member 2 | Streamlit web application and user interface | `app.py` |
| Member 3 | Review statistics and data visualization | `analysis.py`, `visualization.py` |

## 9. References

- [Hugging Face Transformers Documentation](https://huggingface.co/docs/transformers/index)
- [DistilBERT SST-2 Model](https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Documentation](https://matplotlib.org/stable/)
- [PyTorch Documentation](https://pytorch.org/docs/stable/)

- ## demo images

- <img width="2046" height="1328" alt="image" src="https://github.com/user-attachments/assets/03403288-71c2-4f4a-a394-16499f3e0cf1" />
<img width="2082" height="1180" alt="image" src="https://github.com/user-attachments/assets/75164cb2-7e40-40c9-9dad-b57ebd3b510e" />
<img width="2054" height="1296" alt="image" src="https://github.com/user-attachments/assets/21fad6ac-1c4c-40eb-aae6-2ba7144f9eb9" />

