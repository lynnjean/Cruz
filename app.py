import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import random

st.set_page_config(
    page_title="제주 크루즈 관광 플랫폼",
    page_icon="🛳️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 사이드바 네비게이션
st.sidebar.title("🛳️ 제주 크루즈 관광 플랫폼")
page = st.sidebar.selectbox(
    "페이지 선택",
    ["📊 KPI 대시보드", "🎯 마이크로 체험 플랫폼", "📈 데이터 분석"]
)

if page == "📊 KPI 대시보드":
    st.title("📊 제주 크루즈 관광 KPI 대시보드")
    
    # 상단 KPI 지표
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="📊 금일 입항 크루즈",
            value="3척",
            delta="전일 대비 +1척"
        )
    
    with col2:
        st.metric(
            label="👥 총 관광객 수",
            value="4,250명",
            delta="전일 대비 +15.2%"
        )
    
    with col3:
        st.metric(
            label="💰 평균 1인 소비액",
            value="$67",
            delta="전년 대비 +30%"
        )
    
    with col4:
        st.metric(
            label="⏰ 평균 체류시간",
            value="7.2시간",
            delta="전년 대비 +1.8시간"
        )
    
    st.divider()
    
    # 차트 섹션
    col_left, col_right = st.columns(2)
    
    with col_left:
        st.subheader("🎯 소비 패턴 분석")
        
        # 샘플 데이터 생성
        consumption_data = pd.DataFrame({
            '업종': ['음식점', '숙박업', '쇼핑', '체험관광', '교통', '기타'],
            '소비비중': [40.3, 17.1, 25.6, 12.8, 3.2, 1.0],
            '전년대비증감': [0.4, -0.5, -16.9, 25.6, -25.6, 2.1]
        })
        
        fig_pie = px.pie(
            consumption_data, 
            values='소비비중', 
            names='업종',
            title="업종별 소비 분포"
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col_right:
        st.subheader("📈 월별 관광객 추이")
        
        # 샘플 월별 데이터
        months = ['1월', '2월', '3월', '4월', '5월', '6월', '7월', '8월']
        visitors = [15000, 18000, 25000, 32000, 45000, 52000, 58000, 62000]
        
        fig_line = px.line(
            x=months, 
            y=visitors,
            title="2024년 월별 크루즈 관광객 수",
            labels={'x': '월', 'y': '관광객 수 (명)'}
        )
        st.plotly_chart(fig_line, use_container_width=True)
    
    # 하단 상세 데이터
    st.subheader("🗺️ 지역별 관광지 방문 현황")
    
    # 관광지 데이터
    tourist_spots = pd.DataFrame({
        '순위': range(1, 11),
        '관광지명': [
            '제주국제공항', '서귀포매일올레시장', '동문재래시장', '성산일출봉',
            '함덕해수욕장', '오설록티뮤지엄', '협재해수욕장', '섭지코지',
            '주상절리대', '용머리해안'
        ],
        '방문객수': [85000, 45000, 38000, 52000, 28000, 35000, 22000, 31000, 18000, 15000],
        '체류시간': ['30분', '90분', '75분', '120분', '180분', '45분', '150분', '60분', '40분', '35분'],
        '만족도': [4.2, 4.7, 4.5, 4.8, 4.6, 4.4, 4.5, 4.3, 4.1, 4.0]
    })
    
    st.dataframe(tourist_spots, use_container_width=True)

elif page == "🎯 마이크로 체험 플랫폼":
    st.title("🎯 6시간 마이크로 체험 플랫폼")
    
    # 사용자 정보 입력
    st.subheader("👤 맞춤형 추천을 위한 정보 입력")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        nationality = st.selectbox("국적", ["중국", "일본", "미국", "유럽", "동남아시아", "기타"])
    
    with col2:
        age_group = st.selectbox("연령대", ["20대", "30대", "40대", "50대", "60대 이상"])
    
    with col3:
        group_type = st.selectbox("동반 유형", ["가족", "친구", "연인", "개인"])
    
    interests = st.multiselect(
        "관심 분야 (복수선택)",
        ["자연관광", "문화체험", "음식", "쇼핑", "휴양", "액티비티", "사진촬영"]
    )
    
    if st.button("🎯 맞춤형 체험 코스 추천"):
        st.subheader("✨ 추천 체험 코스")
        
        # 추천 알고리즘 시뮬레이션
        if "자연관광" in interests:
            st.success("🌊 **제주 자연 만끽 코스** (6시간)")
            st.write("📍 성산일출봉 → 섭지코지 → 함덕해수욕장 → 용두암")
            st.write("💰 예상 비용: $85 | ⏰ 소요시간: 6시간 | 🚌 교통 포함")
        
        if "문화체험" in interests:
            st.success("🎭 **제주 전통문화 체험 코스** (5.5시간)")
            st.write("📍 성읍민속마을 → 해녀박물관 → 제주민속촌 → 전통차 체험")
            st.write("💰 예상 비용: $75 | ⏰ 소요시간: 5.5시간 | 🚌 교통 포함")
        
        if "음식" in interests:
            st.success("🍽️ **제주 미식 투어 코스** (4시간)")
            st.write("📍 동문재래시장 → 자매국수 → 우진해장국 → 제주 흑돼지 맛집")
            st.write("💰 예상 비용: $65 | ⏰ 소요시간: 4시간 | 🚌 교통 포함")
    
    st.divider()
    
    # 인기 체험 상품
    st.subheader("🔥 인기 체험 상품")
    
    experience_products = [
        {
            "title": "🍊 제주 감귤밭 체험",
            "duration": "2시간",
            "price": "$25",
            "rating": "⭐4.8",
            "description": "직접 감귤을 따고 시식할 수 있는 체험"
        },
        {
            "title": "🤿 해녀문화 체험",
            "duration": "3시간", 
            "price": "$45",
            "rating": "⭐4.9",
            "description": "제주 해녀와 함께하는 바다 체험"
        },
        {
            "title": "🧴 K-뷰티 체험",
            "duration": "1.5시간",
            "price": "$35",
            "rating": "⭐4.7",
            "description": "제주 자연 재료로 만드는 화장품 체험"
        },
        {
            "title": "🏛️ 제주 역사 투어",
            "duration": "2.5시간",
            "price": "$30",
            "rating": "⭐4.6",
            "description": "제주의 역사와 문화를 배우는 투어"
        }
    ]
    
    cols = st.columns(2)
    for i, product in enumerate(experience_products):
        with cols[i % 2]:
            with st.container():
                st.write(f"### {product['title']}")
                st.write(f"⏰ {product['duration']} | 💰 {product['price']} | {product['rating']}")
                st.write(product['description'])
                if st.button(f"예약하기", key=f"book_{i}"):
                    st.success("예약이 완료되었습니다! 정시 복귀를 보장합니다.")

elif page == "📈 데이터 분석":
    st.title("📈 제주 크루즈 관광 데이터 분석")
    
    # 성/연령별 방문객 분석
    st.subheader("👥 성별/연령별 방문객 분석")
    
    # 샘플 데이터 생성
    age_gender_data = pd.DataFrame({
        '연령대': ['20대', '30대', '40대', '50대', '60대+'] * 2,
        '성별': ['남성'] * 5 + ['여성'] * 5,
        '비율': [8.2, 12.5, 8.6, 10.5, 9.1, 7.8, 11.3, 9.4, 10.4, 8.2],
        '전년대비증감': [2.1, -0.5, 1.8, 0.8, 4.2, 1.2, -1.3, 0.6, 0.9, 2.8]
    })
    
    fig_bar = px.bar(
        age_gender_data,
        x='연령대',
        y='비율',
        color='성별',
        title="성별/연령별 크루즈 관광객 비율",
        barmode='group'
    )
    st.plotly_chart(fig_bar, use_container_width=True)
    
    # 국가별 방문객 분석
    st.subheader("🌏 국가별 방문객 현황")
    
    country_data = pd.DataFrame({
        '국가': ['중국', '일본', '동남아시아', '미국', '유럽', '기타'],
        '방문객수': [180000, 120000, 85000, 45000, 35000, 25000],
        '평균소비액': [45, 78, 52, 95, 120, 65]
    })
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig_pie_country = px.pie(
            country_data,
            values='방문객수',
            names='국가',
            title="국가별 방문객 비율"
        )
        st.plotly_chart(fig_pie_country, use_container_width=True)
    
    with col2:
        fig_scatter = px.scatter(
            country_data,
            x='방문객수',
            y='평균소비액',
            size='방문객수',
            hover_name='국가',
            title="방문객 수 vs 평균 소비액"
        )
        st.plotly_chart(fig_scatter, use_container_width=True)
    
    # 예측 모델
    st.subheader("🔮 향후 30일 방문객 예측")
    
    # 미래 30일 예측 데이터
    future_dates = pd.date_range(start=datetime.now(), periods=30, freq='D')
    predicted_visitors = [random.randint(3000, 8000) for _ in range(30)]
    
    prediction_df = pd.DataFrame({
        '날짜': future_dates,
        '예상방문객수': predicted_visitors
    })
    
    fig_prediction = px.line(
        prediction_df,
        x='날짜',
        y='예상방문객수',
        title="향후 30일 크루즈 관광객 예측"
    )
    
    # 피크 예상일 하이라이트
    max_day = prediction_df.loc[prediction_df['예상방문객수'].idxmax(), '날짜']
    st.info(f"📅 예상 최대 방문일: {max_day.strftime('%Y-%m-%d')} ({prediction_df['예상방문객수'].max():,}명)")
    
    st.plotly_chart(fig_prediction, use_container_width=True)

# 푸터
st.sidebar.markdown("---")
st.sidebar.markdown("💡 **2025 한국관광 데이터랩 활용 경진대회**")
st.sidebar.markdown("🏆 **크루즈 데이터 기반 KPI 대시보드 & 마이크로 체험 플랫폼**")