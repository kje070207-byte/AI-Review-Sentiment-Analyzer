"""팀원 2 담당: Streamlit 사용자 화면 및 기능 통합."""
import io
import pandas as pd
import streamlit as st

from sentiment import analyze_text, analyze_reviews
from analysis import build_result_dataframe, summarize_results
from visualization import create_sentiment_chart

st.set_page_config(page_title="Review Sentiment Analyzer", page_icon="💬", layout="wide")
st.title("💬 AI Review Sentiment Analyzer")
st.write("영어 리뷰를 입력하거나 CSV 파일을 업로드하면 AI가 긍정·부정 감정을 분석합니다.")
st.info("현재 기본 모델은 영어 리뷰 분석용입니다. 한국어 리뷰는 정확하게 분석되지 않을 수 있습니다.")

tab_single, tab_many = st.tabs(["리뷰 하나 분석하기", "여러 리뷰 분석하기"])

with tab_single:
    review = st.text_area("영어 리뷰를 입력하세요", placeholder="The product is great and delivery was fast.")
    if st.button("감정 분석", key="single"):
        if not review.strip():
            st.warning("리뷰를 먼저 입력해 주세요.")
        else:
            with st.spinner("AI가 리뷰를 분석하고 있습니다..."):
                try:
                    result = analyze_text(review)
                    if result["label"] == "POSITIVE":
                        st.success(f"긍정 리뷰 · 신뢰도 {result['score'] * 100:.1f}%")
                    else:
                        st.error(f"부정 리뷰 · 신뢰도 {result['score'] * 100:.1f}%")
                except Exception as error:
                    st.error(f"분석 중 오류가 발생했습니다: {error}")

with tab_many:
    st.write("CSV 파일에는 리뷰 내용이 들어 있는 `review` 열이 있어야 합니다.")
    uploaded_file = st.file_uploader("CSV 파일 업로드", type=["csv"])
    if uploaded_file is not None:
        try:
            input_df = pd.read_csv(uploaded_file)
            if "review" not in input_df.columns:
                st.error("CSV 파일에 'review' 열이 없습니다.")
            else:
                reviews = input_df["review"].fillna("").astype(str).tolist()
                if st.button("전체 리뷰 분석", key="batch"):
                    with st.spinner("리뷰를 분석하고 있습니다..."):
                        predictions = analyze_reviews(reviews)
                        results = build_result_dataframe(reviews, predictions)
                        summary = summarize_results(results)

                    if summary["total"] == 0:
                        st.warning("분석할 수 있는 리뷰가 없습니다.")
                    else:
                        c1, c2, c3 = st.columns(3)
                        c1.metric("분석한 리뷰", summary["total"])
                        c2.metric("긍정 비율", f"{summary['positive_rate']}%")
                        c3.metric("부정 비율", f"{summary['negative_rate']}%")
                        st.subheader("감정 분석 결과")
                        st.dataframe(results, use_container_width=True)
                        chart = create_sentiment_chart(results)
                        if chart is not None:
                            st.pyplot(chart)
                        csv_bytes = results.to_csv(index=False).encode("utf-8-sig")
                        st.download_button(
                            "분석 결과 CSV 다운로드",
                            data=csv_bytes,
                            file_name="sentiment_results.csv",
                            mime="text/csv",
                        )
        except Exception as error:
            st.error(f"파일을 읽는 중 오류가 발생했습니다: {error}")

st.caption("Model: distilbert/distilbert-base-uncased-finetuned-sst-2-english · Built with Transformers")
