import tkinter as tk
from tkinter import ttk
import time
import random
import calendar
import pandas as pd
import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def get_current_year_and_month():
    today = datetime.date.today()
    return today.year, today.month

# 글로벌 변수 설정
selected_year, selected_month = get_current_year_and_month()
selected_equipment = None

# 웹드라이버 설정
options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

def get_weekdays(year, month):
    cal = calendar.Calendar()
    holidays = [
        pd.Timestamp(2024, 1, 1),  # 신정
        pd.Timestamp(2024, 2, 9),  # 설날
        pd.Timestamp(2024, 2, 10),  # 설날
        pd.Timestamp(2024, 3, 1),  # 삼일절
        pd.Timestamp(2024, 5, 5),  # 어린이날
        pd.Timestamp(2024, 6, 6),  # 현충일
        pd.Timestamp(2024, 8, 15),  # 광복절
        pd.Timestamp(2024, 10, 3),  # 개천절
        pd.Timestamp(2024, 12, 25),  # 성탄절
    ]
    weekdays = []
    for day in cal.itermonthdays2(year, month):
        if day[0] != 0:  # 유효한 날짜인지 확인
            date = pd.Timestamp(year, month, day[0])
            if day[1] < 5 and date not in holidays:  # 월요일~금요일 체크 및 공휴일 제외
                weekdays.append(date)
    return weekdays

def login():
    driver.get('http://qc.ksnmt.or.kr/')
    WebDriverWait(driver, 1).until(EC.presence_of_element_located((By.ID, "userid"))).send_keys("g031")
    driver.find_element(By.ID, "passwd").send_keys("qg031")
    driver.find_element(By.XPATH, '//form[@id="loginfrm"]//input[@type="submit"]').click()

def select_equipment(equipment_code):
    WebDriverWait(driver, 3).until(EC.url_contains('gamma'))
    time.sleep(2)  # 페이지가 완전히 로드될 때까지 대기
    driver.execute_script(f"javascript:viewContents('{equipment_code}');")

def input_data(date):
    # 해당 날짜의 페이지 열기
    # driver.get(f'http://qc.ksnmt.or.kr/gamma/reg_gamma_pop.php?GAMMA_YEAR={selected_year}&GAMMA_MONTH={selected_month:02d}&GAMMA_DAY={date.day:02d}&code={selected_equipment_code}')

    # selected_equipment_code를 분리하여 코드와 시간 정보 추출
    code, time_info = selected_equipment_code.split()

    # URL 생성
    url = f'http://qc.ksnmt.or.kr/gamma/reg_gamma_pop.php?GAMMA_YEAR={selected_year}&GAMMA_MONTH={selected_month:02d}&GAMMA_DAY={date.day:02d}&code={code}%20{time_info}'

    # 나머지 코드는 동일
    driver.get(url)

    # 입력할 랜덤값 생성
    value1 = round(random.uniform(2.3, 2.8), 1)
    value2 = round(random.uniform(2.3, 2.8), 1)

    try:
        # 페이지가 완전히 로드될 때까지 대기
        WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.NAME, "DETECTOR_SELECT")))

        # "UFOV (95%), 적분균일도 (IU)" 텍스트를 포함하는 tr 요소 찾기
        rows = driver.find_elements(By.XPATH, '//tr[th[contains(text(), "UFOV (95%), 적분균일도 (IU)")]]')

        for row in rows:
            # 각 DETECTOR_SELECT 값에 맞는 입력 필드 찾기 및 값 입력
            detector_select_elements = row.find_elements(By.NAME, "DETECTOR_SELECT")
            
            for element in detector_select_elements:
                detector_value = element.get_attribute('value')
                input_id = element.find_element(By.XPATH, "../following-sibling::td/input").get_attribute('id')
                input_field = driver.find_element(By.ID, input_id)

                if detector_value == "1":
                    input_field.clear()
                    input_field.send_keys(str(value1))
                elif detector_value == "2":
                    input_field.clear()
                    input_field.send_keys(str(value2))
                    
                time.sleep(1)  # 입력 간격을 주어 안정성 확보

        # 저장 버튼 클릭
        save_button = driver.find_element(By.XPATH, '//input[@value="저장"]')
        driver.execute_script("arguments[0].click();", save_button)
        
        # 저장 후 대기
        time.sleep(1)  # 저장이 완료될 때까지 대기

    except Exception as e:
        print(f"Error occurred for date {date.date()}: {e}")

def main_task():
    global selected_year, selected_month, selected_equipment
    weekdays = get_weekdays(selected_year, selected_month)
    login()
    select_equipment(selected_equipment)
    for date in weekdays:
        input_data(date)
        time.sleep(random.uniform(1, 3))  # 다음 날짜로 이동하기 전에 대기
    driver.quit()

def on_submit():
    global selected_year, selected_month, selected_equipment_code
    selected_year = int(year_combobox.get())
    selected_month = int(month_combobox.get())
    selected_equipment_code = equipment_choices[equipment_var.get()]
    main_task()

# Tkinter 설정
root = tk.Tk()
root.title("데이터 입력 자동화")

# 년도 선택
tk.Label(root, text="년도").grid(row=0, column=0)
year_combobox = ttk.Combobox(root, values=list(range(2024, 2031)))
year_combobox.grid(row=0, column=1)
year_combobox.set(selected_year)

# 월 선택
tk.Label(root, text="월").grid(row=1, column=0)
month_combobox = ttk.Combobox(root, values=list(range(1, 13)))
month_combobox.grid(row=1, column=1)
month_combobox.set(selected_month)

# 장비 선택
tk.Label(root, text="장비 선택").grid(row=2, column=0)
equipment_var = tk.StringVar()
equipment_var.set("장비를 선택해주세요")  # 초기값 설정
equipment_choices = {
    "1번방 / 17683": "2015-09-14 16:36:22",
    "2번방 / 17675": "2015-09-30 11:08:23",
    "3번방 / 17689": "2015-09-30 11:07:35",
    "4번방 / 100363": "2024-07-11 10:29:04"
}
equipment_menu = ttk.Combobox(root, textvariable=equipment_var, values=list(equipment_choices.keys()))
equipment_menu.grid(row=2, column=1)

# 제출 버튼
submit_button = tk.Button(root, text="시작", command=on_submit)
submit_button.grid(row=3, columnspan=2)

root.mainloop()
