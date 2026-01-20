import json
import os
import requests
import xml.etree.ElementTree as ET
from datetime import datetime
import calendar

class HolidayWeekendManager:
    def __init__(self, json_file='holidays_weekends.json'):
        self.json_file = json_file
        self.service_key = 'rdRLE%2FHyy67UTtFIWVweDWoayloqCbA5a%2FFrXMSKhdFefs%2FSkgl8VbtJMQsnzZhjkFWBEN6K4f%2FqqStu6Rhhig%3D%3D'
        self.base_url = 'http://apis.data.go.kr/B090041/openapi/service/SpcdeInfoService'
        self.initialize_json()
        
        # 고정 공휴일 (MM-DD 형식)
        self.fixed_holidays = {
            '01-01': '신정',
            '03-01': '삼일절',
            '05-05': '어린이날',
            '06-06': '현충일',
            '08-15': '광복절',
            '10-03': '개천절',
            '10-09': '한글날',
            '12-25': '성탄절'
        }
        
        # 음력 공휴일 (이름으로 매칭)
        self.lunar_holidays = [
            '설날',  # 음력 1월 1일
            '부처님오신날',  # 음력 4월 8일
            '추석'  # 음력 8월 15일
        ]

    def initialize_json(self):
        """기본 데이터로 JSON 파일 초기화"""
        if not os.path.exists(self.json_file):
            empty_data = {}
            self.save_to_json(empty_data)

    def save_to_json(self, data):
        """데이터를 JSON 파일로 저장"""
        with open(self.json_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load_from_json(self):
        """JSON 파일에서 데이터 로드"""
        try:
            with open(self.json_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return {}

    def get_weekends(self, year, month):
        """해당 월의 주말 날짜 리스트 반환"""
        weekends = []
        cal = calendar.monthcalendar(year, month)
        for week in cal:
            for i, day in enumerate(week):
                if day != 0 and i >= 5:  # 토요일(5)과 일요일(6)
                    date_str = f"{year}{str(month).zfill(2)}{str(day).zfill(2)}"
                    weekends.append({
                        "date": date_str,
                        "type": "토요일" if i == 5 else "일요일"
                    })
        return weekends

    def _fetch_data_from_api(self, service_name, year, month):
        """API에서 데이터 조회 및 공휴일 분류"""
        url = f"{self.base_url}/{service_name}"
        params = {
            'serviceKey': self.service_key,
            'pageNo': '1',
            'numOfRows': '100',
            'solYear': str(year),
            'solMonth': str(month).zfill(2)
        }

        try:
            print(f"\nRequesting {service_name} for {year}/{month}")
            response = requests.get(url, params=params)
            print(f"Response status: {response.status_code}")
            print(f"Response content preview: {response.text[:200]}...")
            
            response.raise_for_status()
            root = ET.fromstring(response.content)
            
            items = []
            for item in root.findall('.//item'):
                try:
                    date = item.find('locdate').text
                    name = item.find('dateName').text
                    
                    # MM-DD 형식으로 변환
                    mm_dd = f"{date[4:6]}-{date[6:8]}"
                    
                    # 공휴일 유형 결정
                    holiday_type = '기념일'  # 기본값
                    
                    # 1. 고정 공휴일 체크
                    if mm_dd in self.fixed_holidays:
                        if mm_dd in ['03-01', '08-15', '10-03', '10-09']:
                            holiday_type = '국경일'
                        else:
                            holiday_type = '공휴일'
                    
                    # 2. 음력 공휴일 체크
                    elif any(lunar_holiday in name for lunar_holiday in self.lunar_holidays):
                        if '설날' in name or '추석' in name:
                            holiday_type = '명절'
                        else:
                            holiday_type = '공휴일'
                    
                    # 3. API response의 isHoliday 필드 체크
                    is_holiday = item.find('isHoliday')
                    if is_holiday is not None and is_holiday.text == 'Y':
                        if holiday_type == '기념일':
                            holiday_type = '공휴일'
                    
                    items.append({
                        "date": date,
                        "name": name,
                        "type": holiday_type
                    })
                    print(f"Added holiday: {date} - {name} ({holiday_type})")
                    
                except Exception as e:
                    print(f"Error processing holiday item: {e}")
                    continue
                    
            return items
            
        except Exception as e:
            print(f"API 호출 오류 ({service_name}): {str(e)}")
            return []

    def fetch_all_holidays(self, year, month):
        """모든 종류의 공휴일 정보 조회"""
        holidays = []
        
        # 1. API로부터 공휴일 정보 조회
        holidays.extend(self._fetch_data_from_api('getHoliDeInfo', year, month))
        
        # 2. API로부터 국경일 정보 조회
        holidays.extend(self._fetch_data_from_api('getAnniversaryInfo', year, month))
        
        # 3. 고정 공휴일 추가 (API에서 누락된 경우)
        month_str = str(month).zfill(2)
        for mm_dd, name in self.fixed_holidays.items():
            if mm_dd.startswith(month_str):
                date = f"{year}{mm_dd.replace('-', '')}"
                holiday_type = '국경일' if mm_dd in ['03-01', '08-15', '10-03', '10-09'] else '공휴일'
                
                # 중복 체크
                if not any(h['date'] == date for h in holidays):
                    holidays.append({
                        "date": date,
                        "name": name,
                        "type": holiday_type
                    })
                    print(f"Added fixed holiday: {date} - {name} ({holiday_type})")
        
        # 중복 제거 및 정렬
        unique_holidays = []
        seen_dates = set()
        for holiday in holidays:
            if holiday['date'] not in seen_dates:
                seen_dates.add(holiday['date'])
                unique_holidays.append(holiday)

        return sorted(unique_holidays, key=lambda x: x['date'])

    def update_holiday_data(self, year, month):
        """공휴일 데이터 업데이트 및 저장"""
        print(f"\nUpdating holiday data for {year}/{month}")
        
        data = self.load_from_json()
        year_str = str(year)
        month_str = str(month)

        if year_str not in data:
            data[year_str] = {}
        if month_str not in data[year_str]:
            data[year_str][month_str] = {}

        # API에서 공휴일 정보 가져오기
        holidays = self.fetch_all_holidays(year, month)
        
        # 주말 정보 가져오기
        weekends = self.get_weekends(year, month)

        # 데이터 업데이트
        data[year_str][month_str] = {
            "holidays": holidays,
            "weekends": weekends
        }

        # JSON 파일 저장
        self.save_to_json(data)
        
        print("\n최종 결과:")
        print(f"공휴일 수: {len(holidays)}")
        print(f"주말 수: {len(weekends)}")
        
        return data[year_str][month_str]

# 테스트 코드
if __name__ == "__main__":
    manager = HolidayWeekendManager()
    # 2024년 3월 테스트 (삼일절 포함)
    result = manager.update_holiday_data(2025, 1)

    print("\n상세 정보:")
    print(json.dumps(result, ensure_ascii=False, indent=2))