import streamlit as st
import pandas as pd
import os
from datetime import datetime

# 파일 저장 경로
FILE_NAME = 'exercise_data.csv'

# 데이터 불러오기 함수
def load_data():
    if os.path.exists(FILE_NAME):
        return pd.read_csv(FILE_NAME)
    return pd.DataFrame(columns=['날짜', '운동종류', '시간', '체중'])

st.set_page_config(page_title="오운완 추적기", layout="centered")

st.title("🏋️ 나의 운동 관리 앱")

# --- 입력 섹션 ---
with st.expander("오늘의 운동 기록하기", expanded=True):
    date = st.date_input("날짜", datetime.now())
    ex_type = st.selectbox("운동 종류", ["걷기", "러닝", "사이클", "웨이트", "기타"])
    duration = st.number_input("운동 시간 (분)", min_value=0, step=5)
    weight = st.number_input("현재 체중 (kg)", min_value=0.0, step=0.1, format="%.1f")

    if st.button("기록 저장하기"):
        new_data = pd.DataFrame([[date, ex_type, duration, weight]], 
                                columns=['날짜', '운동종류', '시간', '체중'])
        df = load_data()
        df = pd.concat([df, new_data], ignore_index=True)
        df.to_csv(FILE_NAME, index=False)
        st.success("기록이 완료되었습니다! 💪")

# --- 조회 섹션 ---
df = load_data()

if not df.empty:
    st.subheader("📈 체중 변화 그래프")
    # 날짜별 체중 그래프 (Streamlit 내장 차트 사용)
    df['날짜'] = pd.to_datetime(df['날짜'])
    st.line_chart(df.set_index('날짜')['체중'])

    st.subheader("📝 최근 기록")
    st.dataframe(df.tail(5), use_container_width=True)
else:
    st.info("아직 기록이 없습니다. 첫 운동을 기록해 보세요!")