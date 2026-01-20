import json

def save_holidays(year):
    holidays = {
        "2024": [
            {"date": "01-01", "name": "신정"},
            {"date": "02-09", "name": "설날 연휴"},
            {"date": "02-10", "name": "설날"},
            {"date": "02-11", "name": "설날 연휴"},
            {"date": "02-12", "name": "설날 대체공휴일"},
            {"date": "03-01", "name": "삼일절"},
            {"date": "05-05", "name": "어린이날"},
            {"date": "05-06", "name": "어린이날 대체공휴일"},
            {"date": "05-15", "name": "부처님오신날"},
            {"date": "06-06", "name": "현충일"},
            {"date": "08-15", "name": "광복절"},
            {"date": "09-16", "name": "추석 연휴"},
            {"date": "09-17", "name": "추석"},
            {"date": "09-18", "name": "추석 연휴"},
            {"date": "10-03", "name": "개천절"},
            {"date": "10-09", "name": "한글날"},
            {"date": "12-25", "name": "성탄절"}
        ],
        "2025": [
            {"date": "01-01", "name": "신정"},
            {"date": "02-28", "name": "설날 연휴"},
            {"date": "03-01", "name": "삼일절"},
            {"date": "04-09", "name": "국회의원 선거일"},
            {"date": "05-05", "name": "어린이날"},
            {"date": "05-06", "name": "어린이날 대체공휴일"},
            {"date": "05-10", "name": "부처님오신날"},
            {"date": "06-06", "name": "현충일"},
            {"date": "08-15", "name": "광복절"},
            {"date": "09-06", "name": "추석 연휴"},
            {"date": "09-07", "name": "추석"},
            {"date": "09-08", "name": "추석 연휴"},
            {"date": "09-09", "name": "추석 대체공휴일"},
            {"date": "10-03", "name": "개천절"},
            {"date": "10-09", "name": "한글날"},
            {"date": "12-25", "name": "성탄절"}
        ],
  "2026": [
    {"date": "01-01", "name": "신정"},
    {"date": "02-16", "name": "설날 연휴"},
    {"date": "02-17", "name": "설날"},
    {"date": "02-18", "name": "설날 연휴"},
    {"date": "02-19", "name": "설날 대체공휴일"},
    {"date": "03-01", "name": "삼일절"},
    {"date": "05-05", "name": "어린이날"},
    {"date": "05-24", "name": "부처님오신날"},
    {"date": "06-06", "name": "현충일"},
    {"date": "08-15", "name": "광복절"},
    {"date": "09-24", "name": "추석 연휴"},
    {"date": "09-25", "name": "추석"},
    {"date": "09-26", "name": "추석 연휴"},
    {"date": "09-28", "name": "추석 대체공휴일"},
    {"date": "10-03", "name": "개천절"},
    {"date": "10-09", "name": "한글날"},
    {"date": "12-25", "name": "성탄절"}
  ]
    }
    
    if str(year) in holidays:
        with open("HolidayKr.json", "w", encoding="utf-8") as f:
            json.dump({year: holidays[str(year)]}, f, ensure_ascii=False, indent=4)
        print(f"{year}년 공휴일이 HolidayKr.json에 저장되었습니다.")
    else:
        print("해당 연도의 데이터가 없습니다.")

# 사용자 입력 받기
year = input("저장할 연도를 입력하세요: ")
save_holidays(year)
