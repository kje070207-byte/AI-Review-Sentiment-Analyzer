# AI-Review-Sentiment-Analyzer
AI-based review sentiment analysis open source project
# AI Review Sentiment Analyzer

## 1. Project Overview

AI Review Sentiment Analyzer is a project that uses artificial intelligence to analyze customer reviews and classify their sentiment as positive or negative.

The project aims to help users understand customer feedback more efficiently through automated sentiment analysis and data visualization.

### Main Features
- Sentiment analysis of individual reviews
- Batch sentiment analysis using CSV files
- Positive and negative sentiment classification
- Sentiment score display
- Statistical analysis and data visualization

**Note:** The current pretrained model is designed for English reviews. Korean review analysis may not be accurate.

## 2. Demo

### Application Interface
![Application Screenshot](docs/demo.png)

### Example
- Input: "The product is great and delivery was fast."
- Expected sentiment: POSITIVE

- Input: "The product was terrible and the quality was poor."
- Expected sentiment: NEGATIVE

*Replace the screenshot path with an actual application screenshot.*

## 3. Packages and Requirements

| Package | Version / Requirement | Purpose |
|---|---|---|
| Python | Check installed version | Programming language |
| Transformers | >=4.40, <5 | AI sentiment analysis |
| PyTorch | >=2.2 | Deep learning framework |
| Streamlit | Check installed version | Web application |
| Pandas | Check installed version | Data processing |
| Matplotlib | Check installed version | Data visualization |

Install the required packages:

```bash
pip install -r requirements.txt
```

## 4. How to Run

### Step 1. Clone the repository

```bash
git clone https://github.com/kje070207-byte/AI-Review-Sentiment-Analyzer.git
cd AI-Review-Sentiment-Analyzer
```

### Step 2. Install dependencies

```bash
pip install -r requirements.txt
```

### Step 3. Run the application

```bash
streamlit run app.py
```

The application will open in your web browser.

Note: All Python modules imported by app.py must be present in the repository. An internet connection is required for the initial download of the pretrained model.

## 5. AI Model

- Model: distilbert/distilbert-base-uncased-finetuned-sst-2-english
- Provider: Hugging Face
- Task: English sentiment classification
- Output: POSITIVE or NEGATIVE

## 6. References

- Hugging Face Transformers Documentation: https://huggingface.co/docs/transformers
- Pretrained Model: https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english
- Streamlit Documentation: https://docs.streamlit.io/
- Pandas Documentation: https://pandas.pydata.org/docs/
- Matplotlib Documentation: https://matplotlib.org/stable/

## 7. Team Contributions

- Member 1: AI Sentiment Analysis Module
- Member 2: Streamlit Application Interface (app.py)
- Member 3: Review Statistics and Data Visualization (analysis.py, visualization.py)
- 
<img width="1536" height="1024" alt="image" src="https://github.com/user-attachments/assets/4b13b367-f3ba-44a6-a709-2399d162321c" />

