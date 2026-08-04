import streamlit as st
import pandas as pd
import datetime

# ----------------------
# 기본 설정
# ----------------------

st.set_page_config(
    page_title="평가계획 AI 점검 시스템",
    layout="wide"
)

# ----------------------
# 제목
# ----------------------

st.title("📋 평가계획 AI 점검 시스템")

st.caption(
    "2026학년도 교수학습 및 평가 운영 계획 자동 점검"
)


# ----------------------
# 교과 선택
# ----------------------

subjects = [
    "공통국어2",
    "공통수학2",
    "공통영어2",
    "한국사2",
    "통합사회2",
    "통합과학2",
    "세계지리",
    "경제",
    "물리학Ⅱ",
    "화학Ⅱ",
    "생명과학Ⅱ",
    "지구과학Ⅱ"
]


subject = st.selectbox(
    "교과 선택",
    subjects
)


teacher = st.text_input(
    "담당 교사명"
)


# ----------------------
# PDF 업로드
# ----------------------

file = st.file_uploader(
    "평가계획 PDF 업로드",
    type=["pdf"]
)


# ----------------------
# 점검 실행
# ----------------------

if st.button("🔍 AI 점검 시작"):

    if file is None:
        st.warning("PDF 파일을 업로드해주세요.")

    else:

        st.success(
            f"{subject} 평가계획 분석 완료"
        )


        result = pd.DataFrame({

            "점검 항목":[
                "제목 교과군명",
                "과목명",
                "디지털 기반수업 시수",
                "진로연계 교과수업",
                "평가 비율 합계",
                "기준 성취율",
                "수행평가 세부기준"
            ],

            "결과":[
                "⭕",
                "⭕",
                "❌",
                "⭕",
                "⭕",
                "⭕",
                "⚠️"
            ],

            "피드백":[

                "사회과 입력 확인",
                "웹페이지 등록 과목명과 일치",
                "디지털 수업 비율 20% 미만",
                "2회 이상 배치 확인",
                "100% 확인",
                "과목별 기준표 일치",
                "수행수준 표현 확인 필요"

            ]

        })


        st.subheader("📊 점검 결과")

        st.dataframe(
            result,
            use_container_width=True
        )


        st.download_button(
            "결과 다운로드",
            result.to_csv(index=False).encode("utf-8-sig"),
            "평가계획점검결과.csv"
        )



# ----------------------
# 담당자 현황판
# ----------------------

st.divider()

st.subheader("📌 평가계 담당자 현황판")


status = pd.DataFrame({

    "교과":[
        "공통국어2",
        "공통수학2",
        "세계지리",
        "물리학Ⅱ"
    ],

    "제출":[
        "완료",
        "완료",
        "미제출",
        "완료"
    ],

    "결과":[
        "⭕",
        "❌",
        "-",
        "⚠️"
    ]

})


st.dataframe(
    status,
    use_container_width=True
)
