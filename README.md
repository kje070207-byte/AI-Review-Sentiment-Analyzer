# 💬 AI Review Sentiment Analyzer

## 1. Project Overview

AI Review Sentiment Analyzer is a web application that uses a pre-trained AI model from Hugging Face to analyze the sentiment of English product reviews.

Users can enter a single review or upload a CSV file containing multiple reviews. The application classifies each review as positive or negative and displays the analysis results with confidence scores.

For multiple reviews, it also provides statistical summaries, visualizations, and an option to download the analysis results as a CSV file.

## 2. Main Features

- **Single Review Analysis**: Enter an English product review and analyze its sentiment.
- **Multiple Review Analysis**: Upload a CSV file to analyze multiple reviews at once.
- **Sentiment Classification**: Classify reviews as POSITIVE or NEGATIVE.
- **Confidence Score**: Display the model's confidence score for each prediction.
- **Statistical Analysis**: Calculate the number and percentage of positive and negative reviews.
- **Data Visualization**: Display the sentiment distribution using a pie chart.
- **CSV Download**: Download the analysis results as a CSV file.

**Note:** The current AI model is designed for English reviews. Korean reviews may not be analyzed accurately.

## 3. Demo

### Single Review Analysis

The application analyzes an English product review and displays its predicted sentiment and confidence score.

![Single Review Analysis](docs/demo.png)

### Multiple Review Analysis

Users can upload a CSV file containing a column named `review` to analyze multiple reviews. The application displays statistical summaries, a sentiment distribution chart, and detailed results.

## 4. Technologies & Dependencies

| Technology / Package | Version |
|---|---|
| Python | 3.12 |
| Transformers | >= 4.40, < 5 |
| PyTorch | >= 2.2 |
| Streamlit | requirements.txt |
| Pandas | requirements.txt |
| Matplotlib | requirements.txt |

The required packages can be installed using `requirements.txt`.

## 5. AI Model

This project uses a pre-trained DistilBERT model fine-tuned for sentiment analysis.

- **Model:** distilbert/distilbert-base-uncased-finetuned-sst-2-english
- **Platform:** Hugging Face
- **Library:** Transformers
- **Task:** Sentiment Analysis
- **Output Labels:** POSITIVE / NEGATIVE

[View the model on Hugging Face](https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english)

## 6. Installation & Usage

### 1) Clone the Repository

```bash
git clone https://github.com/kje070207-byte/AI-Review-Sentiment-Analyzer.git
cd AI-Review-Sentiment-Analyzer
```

### 2) Create a Virtual Environment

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

After running the command, open the local URL displayed in the terminal to access the application.

### 5) How to Use

**Single Review Analysis**
1. Open the "리뷰 하나 분석하기" tab.
2. Enter an English product review.
3. Click the "감정 분석" button.
4. Check the predicted sentiment and confidence score.

**Multiple Review Analysis**
1. Open the "여러 리뷰 분석하기" tab.
2. Upload a CSV file containing a column named `review`.
3. Click the "전체 리뷰 분석" button.
4. Check the analysis summary, chart, and detailed results.
5. Download the results as a CSV file if needed.

## 7. Project Structure

```text
AI-Review-Sentiment-Analyzer/
│
├── app.py
├── sentiment.py
├── analysis.py
├── visualization.py
├── requirements.txt
├── README.md
│
├── tests/
│   └── test_sentiment.py
│
└── docs/
    └── demo.png
```

## 8. Team Contributions

| Team Member | Contribution | Main File |
|---|---|---|
| Member 1 | AI sentiment analysis using Hugging Face | sentiment.py |
| Member 2 | Streamlit web application and user interface | app.py |
| Member 3 | Review statistics and data visualization | analysis.py, visualization.py |

## 9. References

- [Hugging Face Transformers Documentation](https://huggingface.co/docs/transformers/index)
- [DistilBERT SST-2 Model](https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Documentation](https://matplotlib.org/stable/)
- [PyTorch Documentation](https://pytorch.org/docs/stable/)
