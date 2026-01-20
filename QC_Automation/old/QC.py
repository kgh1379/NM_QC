import time
import random
import calendar
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# 웹드라이버 설정
options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# 날짜를 지정합니다.
year = 2024
month = 5

# 주말과 공휴일을 제외한 평일 리스트 생성 함수
def get_weekdays(year, month):
    cal = calendar.Calendar()
    holidays = []  # 여기에 공휴일 리스트 추가 (예: [datetime.date(2024, 6, 6)])
    weekdays = []
    
    for day in cal.itermonthdays2(year, month):
        if day[0] != 0:  # 유효한 날짜인지 확인
            date = pd.Timestamp(year, month, day[0])
            if day[1] < 5 and date not in holidays:  # 월요일~금요일 체크 및 공휴일 제외
                weekdays.append(date)
    return weekdays

weekdays = get_weekdays(year, month)

# 웹사이트에 로그인하는 함수
def login():
    driver.get('http://qc.ksnmt.or.kr/')
    WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.ID, "userid"))).send_keys("g031")
    driver.find_element(By.ID, "passwd").send_keys("qg031")
    driver.find_element(By.XPATH, '//form[@id="loginfrm"]//input[@type="submit"]').click()

# 장비를 선택하는 함수
def select_equipment():
    WebDriverWait(driver, 10).until(EC.url_contains('gamma'))
    time.sleep(2)  # 페이지가 완전히 로드될 때까지 대기
    driver.execute_script("javascript:viewContents('2015-09-30 11:08:23');")

# 새 창에서 해당 월의 1일부터 URL 열기
    first_day = weekdays[0]
    new_window = driver.window_handles[0]
    driver.execute_script(f"window.open('http://qc.ksnmt.or.kr/gamma/reg_gamma_pop.php?GAMMA_YEAR={year}&GAMMA_MONTH={month:02d}&GAMMA_DAY={first_day.day:02d}&code=2015-09-30%2011:08:23');")
    driver.switch_to.window(driver.window_handles[1])

# 웹사이트에 접근하여 데이터를 입력하고 저장하는 함수
def input_data(date):
    driver.get(f'http://qc.ksnmt.or.kr/gamma/reg_gamma_pop.php?GAMMA_YEAR={year}&GAMMA_MONTH={month:02d}&GAMMA_DAY={date.day:02d}&code=2015-09-30%2011:08:23')

    # 입력할 랜덤값 생성
    value1 = round(random.uniform(2.3, 2.8), 1)
    value2 = round(random.uniform(2.3, 2.8), 1)

    try:
    
        # 페이지가 완전히 로드될 때까지 대기
        WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.ID, "D000181")))
        
        # 입력창에 값 입력
        input1 = driver.find_element(By.ID, "D000181")
        input1.clear()
        input1.send_keys(str(value1))
        time.sleep(1)  # 입력 간격을 주어 안정성 확보

        input2 = driver.find_element(By.ID, "D000182")
        input2.clear()
        input2.send_keys(str(value2))
        time.sleep(1)  # 입력 간격을 주어 안정성 확보

        # 저장 버튼 클릭
        save_button = driver.find_element(By.XPATH, '//input[@value="저장"]')
        driver.execute_script("arguments[0].click();", save_button)
        
        # 저장 후 대기
        time.sleep(1)  # 저장이 완료될 때까지 대기

    except Exception as e:
        print(f"Error occurred for date {date.date()}: {e}")

# 메인 작업 수행
login()
select_equipment()

# 평일 날짜마다 데이터를 입력하고 저장
for date in weekdays:
    input_data(date)
    time.sleep(random.uniform(5, 10)) 
