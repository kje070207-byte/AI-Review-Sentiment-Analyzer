# Team Member 1 - AI Sentiment Analysis Module

## 1. 담당 기능
이 모듈은 사용자가 입력한 영어 리뷰를 사전 학습된 AI 모델로 분석하여 긍정(POSITIVE) 또는 부정(NEGATIVE)으로 분류합니다. 모델이 반환하는 점수도 함께 전달합니다.

## 2. 사용 모델
- Model: `distilbert/distilbert-base-uncased-finetuned-sst-2-english`
- Library: Hugging Face Transformers
- Task: English text sentiment classification

주의: 이 모델은 영어 감정 분석 모델입니다. 한국어 리뷰를 정확하게 분석하는 용도로 사용하면 안 됩니다. 반환되는 score는 모델의 출력 점수이며 실제 정답 확률을 보장하지 않습니다.

## 3. 파일 구성
```text
team_member1_sentiment/
├── sentiment.py
├── requirements.txt
├── README_MEMBER1.md
└── tests/
    └── test_sentiment.py
```

## 4. 설치
```bash
python -m venv .venv

# macOS / Linux
source .venv/bin/activate

# Windows
# .venv\Scripts\activate

pip install -r requirements.txt
```

최초 실제 모델 실행 시 Hugging Face에서 모델을 내려받으므로 인터넷 연결이 필요합니다.

## 5. 빠른 실행 예시
```python
from sentiment import analyze_text, analyze_reviews

one_result = analyze_text("The product is great.")
print(one_result)

many_results = analyze_reviews([
    "The product is great.",
    "The delivery was terrible.",
    ""
])
print(many_results)
```

예상 출력 형식:
```python
{'label': 'POSITIVE', 'score': 0.99}
[
    {'label': 'POSITIVE', 'score': 0.99},
    {'label': 'NEGATIVE', 'score': 0.99},
    {'label': 'SKIPPED', 'score': 0.0}
]
```
점수는 예시이며 실제 모델 출력과 다를 수 있습니다.

## 6. 다른 팀원 코드와 연결
팀원 2의 `app.py`에서 아래처럼 가져와 사용합니다.
```python
from sentiment import analyze_text, analyze_reviews
```
- `analyze_text(text)`: 리뷰 한 개 분석
- `analyze_reviews(reviews)`: 리뷰 목록 분석

팀원 3은 반환된 `label`, `score` 값을 통계 계산에 사용합니다.

## 7. 테스트
테스트는 실제 AI 모델을 다운로드하지 않도록 가짜 모델(FakePipeline)을 사용합니다.
```bash
python -m unittest discover -s tests -v
```
테스트 항목:
1. 정상 입력 시 감정 라벨과 점수가 반환되는지
2. 빈 문자열을 거부하는지
3. 문자열이 아닌 입력을 거부하는지
4. 여러 리뷰의 순서를 유지하고 빈 리뷰를 건너뛰는지

## 8. GitHub 작업 예시
```bash
git switch -c feature/sentiment-model
git status
git add sentiment.py tests/test_sentiment.py requirements.txt README_MEMBER1.md
git commit -m "Implement AI sentiment analysis module"
git push -u origin feature/sentiment-model
```
이후 GitHub에서 Pull Request를 열어 팀원이 검토할 수 있도록 합니다.

## 9. 참고 자료
- Hugging Face Transformers: https://huggingface.co/docs/transformers
- Model card: https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english
