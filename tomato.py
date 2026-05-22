import streamlit as st
import pandas as pd
import numpy as np
import joblib

# 1. 판타지 스타일 레이아웃 & 디자인
st.set_page_config(page_title="황금 토마토 예언서", page_icon="🍅")

st.markdown("""
    <style>
    .stApp { background-color: #1a0f0f; color: #e0d5b0; }
    h1 { color: #ff6347; text-align: center; text-shadow: 2px 2px 5px #000; }
    [data-testid="stSidebar"] { background-color: #2b1b1b; border-right: 2px solid #ffd700; }
    label { color: #ffd700 !important; font-weight: bold; }
    div.stButton > button {
        background: linear-gradient(135deg, #4b0082, #8b0000);
        color: white; border: 2px solid #ffd700; width: 100%; font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

# 2. 모델 로드 (try-except로 외부 라이브러리 없이 처리)
@st.cache_resource
def load_tomato_model():
    try:
        return joblib.load("tomato_model.pkl")
    except:
        return None

rf_model = load_tomato_model()

# 3. 사이드바 - 마법의 성분 입력
st.sidebar.header("🔮 마력 수치 입력")
temp = st.sidebar.number_input("내부 온도 (°C)", value=25.0)
humidity = st.sidebar.number_input("내부 습도 (%)", value=60.0)
soil_temp = st.sidebar.number_input("지온 (°C)", value=20.0)

# 4. 메인 화면 구성
st.title("🍅 황금 토마토의 신비로운 예언")
st.write("---")

if st.button("✨ 결실의 운명 확인하기 ✨"):
    if rf_model is not None:
        # 입력 데이터를 DataFrame으로 변환
        input_df = pd.DataFrame([[temp, humidity, soil_temp]], 
                                columns=['내부온도', '내부습도', '지온'])
        
        # 예측 수행
        predicted = rf_model.predict(input_df)
        result = predicted[0]
        
        # 결과 대박스 출력
        st.markdown(f"""
            <div style="background: rgba(50, 0, 0, 0.8); padding: 30px; border: 3px double #ffd700; border-radius: 20px; text-align: center;">
                <h2 style="color: #ffd700;">🔮 예언된 착과율</h2>
                <h1 style="font-size: 60px; color: #ff4500;">{result:.1f}%</h1>
                <p style="color: #f1e5ac;">"토마토 정령들이 풍요로운 결실을 준비하고 있습니다."</p>
            </div>
        """, unsafe_allow_html=True)
        
        if result >= 80:
            st.balloons()
    else:
        st.error("📜 'tomato_model.pkl' 파일을 불러올 수 없습니다. 파일이 소스코드와 같은 위치에 있는지 확인하세요.")

st.markdown("<br><br>", unsafe_allow_html=True)
st.caption("🧙‍♂️ 본 앱은 streamlit, numpy, pandas, scikit-learn, joblib만 사용하여 제작되었습니다.")