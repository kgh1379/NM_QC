목표: 사용자가 년도와 월을 선택하면 그 월의 평일(공휴일,주말 제외)에 해당하는 날짜에 다음의 PET_QC 데이터를 자동으로 입력하는 매크로 파이썬 작성

[1]. Layout
     사용자 입력: 년도, 월, 모델 선택
        1-1. 년도 선택: 사용자가 선택한 년도
        1-2. 월 선택: 사용자가 선택한 월
        1-3. 모델 선택:
             model_choices = {
            "CRC-25 PET (270216)": "107",
            "CRC-25 R (250862)": "99",
            "CRC-55t (531371H)": "105",
            "CRC-Ultra (410053)": "106",
        }
[2]. 실제 매크로 기능
    1. 홈페이지 로그인 with ID & Passward
        driver.get('http://dose.ksnmt.or.kr/index.php')
            WebDriverWait(driver, 1).until(EC.presence_of_element_located((By.ID, "userid"))).send_keys("d031_adm")
            driver.find_element(By.ID, "passwd").send_keys("dq031")

    2. Dose calibrator Info
        2-1. 원래는 로그인에 성공하면 http://dose.ksnmt.or.kr/regist/postform.php 페이지로 이동한다.
        2-2. 하지만, 매크로를 통해서 사용자가 입력한 년, 월과 선택 모델의 페이지로 바로 이동하게 만들어야 한다.
             예를 들어, 2025년, 2월, CRC-25 PET(270216) 모델을 선택하면 
             http://dose.ksnmt.or.kr/regist/postform.php?page=&cat=1&sel_model=107&yearv=2025&monthv=02
             페이지로 이동해서 다음 작업을 진행하면 된다.
             참고: http://dose.ksnmt.or.kr/regist/postform.php?page=&cat=1&sel_model={model }&yearv={year}&monthv={month}
                
    3. Reference source info
        3-1. http://dose.ksnmt.or.kr/regist/postform.php?page=&cat=1&sel_model=107&yearv=2025&monthv=02 페이지에서 다음 작업을 계속 이어 나간다
        3-2. 핵종 선택: Cs-137 (2009-07-01)
        # Cs-137 반감기 및 참조 날짜 설정

    4. Result Data 입력
        4-1. 측정일자: 사용자가 선택한 일자
        사용자가 선택한 년도와 월의 근무일(공휴일, 주말 제외)에 해당하는 날짜 모두 시행되어야 한다.
        따라서, 매크로가 공휴일과 주말을 제외한 근무일에 해당하는 데이터들을 기록하고 저장하고 날짜를 바꿔서 해당 월이 끝날때까지 매크로가 계속되야 한다.
            # 휴일 데이터
                HOLIDAY_DATA = {
                    "2025": [
                        {"date": "01-01", "name": "신정"},
                        {"date": "01-28", "name": "설날 연휴"},
                        {"date": "01-29", "name": "설날 연휴"},
                        {"date": "01-30", "name": "설날 연휴"},
                        {"date": "03-01", "name": "삼일절"},
                        {"date": "03-01", "name": "삼일절 대체공휴일"},
                        {"date": "04-09", "name": "국회의원 선거일"},
                        {"date": "05-01", "name": "노동절"},
                        {"date": "05-05", "name": "어린이날"},
                        {"date": "05-06", "name": "어린이날 대체공휴일"},
                        {"date": "06-06", "name": "현충일"},
                        {"date": "08-15", "name": "광복절"},
                        {"date": "07-17", "name": "제헌절"},
                        {"date": "10-01", "name": "국군의날"},
                        {"date": "10-03", "name": "개천절"},
                        {"date": "10-06", "name": "추석 연휴"},
                        {"date": "10-07", "name": "추석"},
                        {"date": "10-08", "name": "추석 연휴"},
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
                        {"date": "05-01", "name": "노동절"},
                        {"date": "05-24", "name": "부처님오신날"},
                        {"date": "06-06", "name": "현충일"},
                        {"date": "08-15", "name": "광복절"},
                        {"date": "09-24", "name": "추석 연휴"},
                        {"date": "09-25", "name": "추석"},
                        {"date": "09-26", "name": "추석 연휴"},
                        {"date": "09-28", "name": "추석 대체공휴일"},
                        {"date": "10-01", "name": "국군의날"},
                        {"date": "10-03", "name": "개천절"},
                        {"date": "10-09", "name": "한글날"},
                        {"date": "12-25", "name": "성탄절"}
                    ]
                }
        4-2. 측정시간: 09:00 기본값 설정해줘
        4-3. 배후 방사능(BKG): 1.78에서 2.89 사이의 값이 랜덤으로 입력
        4-4. 핵종 선택: Cs-137
        4-5. Measured Act: 다음 정보를 바탕으로 "측정 일자"를 계산식에 넣어서 계산된 값 입력되야 한다.
            CS137_HALF_LIFE_DAYS = 30.17 * 365.25  # 반감기 (약 30.17년)
            CS137_REFERENCE_DATE = datetime(2009, 7, 1)  # 참조 날짜 (2009-07-01)
        4-6. % off: 핵종 1 선택

    5. 저장
    6. 사용자가 선택한 년도와 월의 근무일(공휴일, 주말 제외)에 해당하는 날짜 모두 시행되어야 한다.
        따라서, 매크로가 공휴일과 주말을 제외한 근무일에 해당하는 데이터들을 기록하고 저장하고 날짜를 바꿔서 해당 월이 끝날때까지 매크로가 계속되야 한다.