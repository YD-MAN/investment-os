import streamlit as st

st.set_page_config(page_title="My Investment OS")

st.title("📊 나의 투자 예측 시스템")

st.subheader("현재 상태")
st.write("경제 국면: 안정")
st.write("추천 행동: 분할 매수")

st.subheader("투자 성향")
st.progress(75)

st.subheader("추천 비중")
st.write("- 주식: 65%")
st.write("- 현금: 20%")
st.write("- 대체자산: 15%")
