import requests
import pandas as pd
import json
from datetime import datetime, timedelta
import streamlit as st

class JejuTourismDataLoader:
    def __init__(self):
        # 공공데이터포털 API 키 (사용자가 설정)
        self.api_key = st.secrets.get("API_KEY", "your_api_key_here")
        self.base_url = "http://api.visitkorea.or.kr"
        
    def get_jeju_tourist_spots(self):
        """제주도 관광지 정보 조회"""
        try:
            # TourAPI 4.0을 활용한 제주도 관광지 조회
            url = f"{self.base_url}/openapi/service/rest/KorService/areaBasedList"
            params = {
                'serviceKey': self.api_key,
                'pageNo': 1,
                'numOfRows': 50,
                'MobileApp': 'JejuCruise',
                'MobileOS': 'ETC',
                'arrange': 'A',
                'contentTypeId': 12,  # 관광지
                'areaCode': 39,  # 제주도
                '_type': 'json'
            }
            
            response = requests.get(url, params=params, timeout=10)
            if response.status_code == 200:
                data = response.json()
                return self.parse_tourist_spots(data)
            else:
                return self.get_sample_tourist_spots()
                
        except Exception as e:
            st.warning(f"실제 API 연결 실패, 샘플 데이터 사용: {e}")
            return self.get_sample_tourist_spots()
    
    def get_jeju_restaurants(self):
        """제주도 음식점 정보 조회"""
        try:
            url = f"{self.base_url}/openapi/service/rest/KorService/areaBasedList"
            params = {
                'serviceKey': self.api_key,
                'pageNo': 1,
                'numOfRows': 30,
                'MobileApp': 'JejuCruise',
                'MobileOS': 'ETC',
                'arrange': 'A',
                'contentTypeId': 39,  # 음식점
                'areaCode': 39,  # 제주도
                '_type': 'json'
            }
            
            response = requests.get(url, params=params, timeout=10)
            if response.status_code == 200:
                data = response.json()
                return self.parse_restaurants(data)
            else:
                return self.get_sample_restaurants()
                
        except Exception as e:
            st.warning(f"실제 API 연결 실패, 샘플 데이터 사용: {e}")
            return self.get_sample_restaurants()
    
    def parse_tourist_spots(self, api_data):
        """API 응답 데이터를 파싱"""
        try:
            items = api_data['response']['body']['items']['item']
            spots = []
            for item in items:
                spot = {
                    'name': item.get('title', ''),
                    'address': item.get('addr1', ''),
                    'phone': item.get('tel', ''),
                    'image': item.get('firstimage', ''),
                    'overview': item.get('overview', ''),
                    'mapx': float(item.get('mapx', 0)),
                    'mapy': float(item.get('mapy', 0))
                }
                spots.append(spot)
            return pd.DataFrame(spots)
        except Exception as e:
            return self.get_sample_tourist_spots()
    
    def parse_restaurants(self, api_data):
        """음식점 API 응답 데이터를 파싱"""
        try:
            items = api_data['response']['body']['items']['item']
            restaurants = []
            for item in items:
                restaurant = {
                    'name': item.get('title', ''),
                    'address': item.get('addr1', ''),
                    'phone': item.get('tel', ''),
                    'image': item.get('firstimage', ''),
                    'category': self.categorize_restaurant(item.get('title', '')),
                    'mapx': float(item.get('mapx', 0)),
                    'mapy': float(item.get('mapy', 0))
                }
                restaurants.append(restaurant)
            return pd.DataFrame(restaurants)
        except Exception as e:
            return self.get_sample_restaurants()
    
    def categorize_restaurant(self, name):
        """음식점 이름으로 카테고리 분류"""
        korean_keywords = ['국수', '해장국', '흑돼지', '갈치', '전복', '회']
        cafe_keywords = ['스타벅스', '카페', '베이커리', '커피']
        
        for keyword in korean_keywords:
            if keyword in name:
                return '한식'
        for keyword in cafe_keywords:
            if keyword in name:
                return '카페/찻집'
        return '기타'
    
    def get_cruise_statistics(self):
        """크루즈 관광객 통계 (샘플 데이터 기반)"""
        # 실제로는 제주관광공사나 항만공사 데이터를 활용
        return {
            'total_arrivals': 485000,
            'avg_stay_hours': 7.2,
            'avg_spending': 67,
            'monthly_trend': [15000, 18000, 25000, 32000, 45000, 52000, 58000, 62000]
        }
    
    def get_sample_tourist_spots(self):
        """샘플 관광지 데이터"""
        spots_data = [
            {'name': '성산일출봉', 'address': '제주시 성산읍', 'category': '자연관광', 'visitors': 52000, 'rating': 4.8},
            {'name': '함덕해수욕장', 'address': '제주시 조천읍', 'category': '자연관광', 'visitors': 28000, 'rating': 4.6},
            {'name': '오설록티뮤지엄', 'address': '서귀포시 안덕면', 'category': '문화관광', 'visitors': 35000, 'rating': 4.4},
            {'name': '협재해수욕장', 'address': '제주시 한림읍', 'category': '자연관광', 'visitors': 22000, 'rating': 4.5},
            {'name': '섭지코지', 'address': '제주시 성산읍', 'category': '자연관광', 'visitors': 31000, 'rating': 4.3},
            {'name': '주상절리대', 'address': '서귀포시 중문동', 'category': '자연관광', 'visitors': 18000, 'rating': 4.1},
            {'name': '용머리해안', 'address': '서귀포시 안덕면', 'category': '자연관광', 'visitors': 15000, 'rating': 4.0},
            {'name': '동문재래시장', 'address': '제주시 이도1동', 'category': '쇼핑', 'visitors': 38000, 'rating': 4.5},
            {'name': '서귀포매일올레시장', 'address': '서귀포시 중앙로', 'category': '쇼핑', 'visitors': 45000, 'rating': 4.7},
            {'name': '제주국제공항', 'address': '제주시 용담동', 'category': '교통', 'visitors': 85000, 'rating': 4.2}
        ]
        return pd.DataFrame(spots_data)
    
    def get_sample_restaurants(self):
        """샘플 음식점 데이터"""
        restaurants_data = [
            {'name': '우진해장국본관', 'category': '한식', 'rating': 4.6, 'price_range': '5000-8000'},
            {'name': '연돈', 'category': '전문음식', 'rating': 4.8, 'price_range': '15000-25000'},
            {'name': '런던베이글뮤지엄제주점', 'category': '간이음식', 'rating': 4.4, 'price_range': '3000-8000'},
            {'name': '스타벅스더제주송당파크R점', 'category': '카페/찻집', 'rating': 4.3, 'price_range': '3000-6000'},
            {'name': '오는정김밥', 'category': '간이음식', 'rating': 4.5, 'price_range': '2000-5000'},
            {'name': '자매국수본점', 'category': '한식', 'rating': 4.7, 'price_range': '4000-7000'},
            {'name': '제주당베이커리카페', 'category': '카페/찻집', 'rating': 4.2, 'price_range': '3000-10000'},
            {'name': '원앤온리', 'category': '카페/찻집', 'rating': 4.6, 'price_range': '5000-12000'},
            {'name': '숙성도중문점', 'category': '한식', 'rating': 4.8, 'price_range': '20000-35000'},
            {'name': '스타벅스제주서해안로DT점', 'category': '카페/찻집', 'rating': 4.1, 'price_range': '3000-6000'}
        ]
        return pd.DataFrame(restaurants_data)
    
    def get_visitor_demographics(self):
        """방문객 인구통계 데이터"""
        return {
            'age_gender': {
                '20대 남성': 8.2, '30대 남성': 12.5, '40대 남성': 8.6, 
                '50대 남성': 10.5, '60대+ 남성': 9.1,
                '20대 여성': 7.8, '30대 여성': 11.3, '40대 여성': 9.4, 
                '50대 여성': 10.4, '60대+ 여성': 8.2
            },
            'nationality': {
                '중국': 180000, '일본': 120000, '동남아시아': 85000, 
                '미국': 45000, '유럽': 35000, '기타': 25000
            },
            'spending_by_nationality': {
                '중국': 45, '일본': 78, '동남아시아': 52, 
                '미국': 95, '유럽': 120, '기타': 65
            }
        }
    
    def get_consumption_pattern(self):
        """소비 패턴 데이터"""
        return {
            'by_category': {
                '음식점': 40.3, '쇼핑': 25.6, '숙박업': 17.1, 
                '체험관광': 12.8, '교통': 3.2, '기타': 1.0
            },
            'yoy_change': {
                '음식점': 0.4, '쇼핑': -16.9, '숙박업': -18.3, 
                '체험관광': 25.6, '교통': -25.6, '기타': 2.1
            }
        }

# 데이터 로더 인스턴스 생성
@st.cache_data
def load_jeju_data():
    """캐시된 데이터 로딩"""
    loader = JejuTourismDataLoader()
    return {
        'tourist_spots': loader.get_jeju_tourist_spots(),
        'restaurants': loader.get_jeju_restaurants(),
        'cruise_stats': loader.get_cruise_statistics(),
        'demographics': loader.get_visitor_demographics(),
        'consumption': loader.get_consumption_pattern()
    }