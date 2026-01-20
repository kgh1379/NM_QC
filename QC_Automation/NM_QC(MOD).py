import flet as ft
import time
import random
import calendar
import pandas as pd
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import threading
from datetime import datetime, date

# 글로벌 변수 설정
selected_year = 2025
selected_month = 1
selected_equipment_code = None

# 장비 선택 옵션
equipment_choices = {
    "1번방 / 17683": "2015-09-14 16:36:22",
    "2번방 / 17675": "2015-09-30 11:08:23",
    "3번방 / 17689": "2015-09-30 11:07:35",
    "4번방 / 100363": "2024-07-11 10:29:04"
}

# 휴일 데이터를 코드에 직접 포함 (수정된 2025년 데이터)
HOLIDAY_DATA = {
    "2025": [
      {"date": "01-01", "name": "신정"},
      {"date": "01-28", "name": "설날 연휴"},
      {"date": "01-29", "name": "설날 연휴"},
      {"date": "01-30", "name": "설날 연휴"},
      {"date": "03-01", "name": "삼일절"},
      {"date": "03-03", "name": "삼일절 대체공휴일"},
      {"date": "04-09", "name": "국회의원 선거일"},
      {"date": "05-01", "name": "노동절"},
      {"date": "05-05", "name": "어린이날"},
      {"date": "05-06", "name": "어린이날 대체공휴일"},
      {"date": "06-06", "name": "현충일"},
      {"date": "07-17", "name": "제헌절"},
      {"date": "08-15", "name": "광복절"},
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

def load_holidays(year, month=None):
    """
    지정된 연도와 월에 해당하는 휴일 목록을 반환합니다.
    month가 지정되면 해당 월의 휴일만 반환합니다.
    """
    try:
        # 해당 연도의 휴일 목록
        year_holidays = HOLIDAY_DATA.get(str(year), [])
        
        # Timestamp 객체로 변환
        holidays = []
        for holiday in year_holidays:
            date_parts = holiday['date'].split('-')
            holiday_month, holiday_day = int(date_parts[0]), int(date_parts[1])
            
            # 월이 지정되었으면 해당 월의 휴일만 필터링
            if month is None or holiday_month == month:
                try:
                    # 유효한 날짜인지 확인 (예: 2월 30일 같은 날짜는 건너뜀)
                    holiday_date = date(year, holiday_month, holiday_day)
                    holidays.append(pd.Timestamp(holiday_date))
                except ValueError as e:
                    print(f"무시된 잘못된 휴일 날짜: {year}-{holiday_month}-{holiday_day}, 오류: {e}")
            
        return holidays
    except Exception as e:
        print(f"휴일 데이터 로드 중 오류 발생: {e}")
        return []

def get_month_dates(year, month):
    """
    지정된 연도와 월의 모든 날짜 목록을 반환합니다.
    주말과 공휴일 여부도 함께 반환됩니다.
    """
    # 해당 월의 휴일 목록 로드
    holidays = load_holidays(year, month)
    
    # 해당 월의 모든 날짜 생성
    cal = calendar.monthcalendar(year, month)
    
    dates = []
    for week in cal:
        for day_idx, day in enumerate(week):
            if day == 0:  # 해당 월에 속하지 않는 날
                continue
                
            current_date = pd.Timestamp(year, month, day)
            
            # 주말 여부 확인 (5: 토요일, 6: 일요일)
            is_weekend = day_idx >= 5
            
            # 공휴일 여부 확인
            is_holiday = current_date in holidays
            
            dates.append({
                "date": current_date,
                "is_weekend": is_weekend,
                "is_holiday": is_holiday,
                "weekday": current_date.strftime("%a")  # 요일 (Mon, Tue, ...)
            })
            
    return dates

def get_weekdays(year, month):
    """
    지정된 연도와 월의 평일 목록을 반환합니다.
    주말과 공휴일은 제외됩니다.
    """
    dates = get_month_dates(year, month)
    weekdays = [item["date"] for item in dates if not item["is_weekend"] and not item["is_holiday"]]
    return weekdays

def format_holiday_info(holidays):
    """휴일 목록을 문자열로 포맷팅"""
    if not holidays:
        return "없음"
    return ", ".join([h.strftime('%Y-%m-%d') for h in holidays])

def setup_driver():
    # 웹드라이버 설정 최적화
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')  # 헤드리스 모드 (UI 없이 실행)
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-extensions')
    options.add_argument('--disable-logging')
    options.add_argument('--log-level=3')
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    
    # webdriver 초기화
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.set_page_load_timeout(10)
    return driver

def login(driver):
    driver.get('http://qc.ksnmt.or.kr/')
    WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.ID, "userid"))).send_keys("g031")
    driver.find_element(By.ID, "passwd").send_keys("qg031")
    driver.find_element(By.XPATH, '//form[@id="loginfrm"]//input[@type="submit"]').click()

def select_equipment(driver, equipment_code):
    WebDriverWait(driver, 5).until(EC.url_contains('gamma'))
    # 대기 시간 최소화
    time.sleep(1)
    driver.execute_script(f"javascript:viewContents('{equipment_code}');")

def input_data(driver, date, selected_year, selected_month, selected_equipment_code):
    # URL 생성
    url = f'http://qc.ksnmt.or.kr/gamma/reg_gamma_pop.php?GAMMA_YEAR={selected_year}&GAMMA_MONTH={selected_month:02d}&GAMMA_DAY={date.day:02d}&code={selected_equipment_code}'

    # 페이지 열기
    driver.get(url)

    # 입력할 랜덤값 생성
    value1 = round(random.uniform(2.3, 2.8), 1)
    value2 = round(random.uniform(2.3, 2.8), 1)

    try:
        # 페이지가 완전히 로드될 때까지 대기 (시간 단축)
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.NAME, "DETECTOR_SELECT")))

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
                    
                # 대기 시간 단축
                time.sleep(0.5)

        # 저장 버튼 클릭
        save_button = driver.find_element(By.XPATH, '//input[@value="저장"]')
        driver.execute_script("arguments[0].click();", save_button)
        
        # 저장 후 대기 (시간 단축)
        time.sleep(0.5)

    except Exception as e:
        print(f"Error occurred for date {date.date()}: {e}")

def clear_data(driver, date, selected_year, selected_month, selected_equipment_code):
    """
    해당 날짜의 데이터를 지우는 함수
    """
    # URL 생성
    url = f'http://qc.ksnmt.or.kr/gamma/reg_gamma_pop.php?GAMMA_YEAR={selected_year}&GAMMA_MONTH={selected_month:02d}&GAMMA_DAY={date.day:02d}&code={selected_equipment_code}'

    # 페이지 열기
    driver.get(url)

    try:
        # 페이지가 완전히 로드될 때까지 대기
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.NAME, "DETECTOR_SELECT")))

        # "UFOV (95%), 적분균일도 (IU)" 텍스트를 포함하는 tr 요소 찾기
        rows = driver.find_elements(By.XPATH, '//tr[th[contains(text(), "UFOV (95%), 적분균일도 (IU)")]]')

        for row in rows:
            # 각 DETECTOR_SELECT 값에 맞는 입력 필드 찾기 및 값 입력
            detector_select_elements = row.find_elements(By.NAME, "DETECTOR_SELECT")
            
            for element in detector_select_elements:
                detector_value = element.get_attribute('value')
                input_id = element.find_element(By.XPATH, "../following-sibling::td/input").get_attribute('id')
                input_field = driver.find_element(By.ID, input_id)

                # 값 지우기
                input_field.clear()
                    
                # 대기 시간 단축
                time.sleep(0.5)

        # 저장 버튼 클릭
        save_button = driver.find_element(By.XPATH, '//input[@value="저장"]')
        driver.execute_script("arguments[0].click();", save_button)
        
        # 저장 후 대기 (시간 단축)
        time.sleep(0.5)

    except Exception as e:
        print(f"Error clearing data for date {date.date()}: {e}")


def main(page: ft.Page):
    page.title = "데이터 관리 자동화"
    page.window_width = 650
    page.window_height = 800
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20
    
    # 데이터 입력 탭 콘텐츠
    def build_input_tab():
        # 상태 표시용 컨트롤
        status_text = ft.Text("준비됨", size=14, color=ft.colors.GREY_700)
        progress = ft.ProgressBar(width=400, value=0)
        progress_text = ft.Text("", size=14, color=ft.colors.BLUE_700)
        
        # 작업 일정 정보 표시
        holiday_info = ft.Text("", size=14, color=ft.colors.BLUE_700)
        working_days_info = ft.Text("", size=14, color=ft.colors.BLUE_700)
        
        # 년도 드롭다운
        year_dropdown = ft.Dropdown(
            label="년도",
            width=400,
            options=[ft.dropdown.Option(str(year)) for year in range(2024, 2031)],
            value=str(selected_year),
        )
        
        # 월 드롭다운
        month_dropdown = ft.Dropdown(
            label="월",
            width=400,
            options=[ft.dropdown.Option(str(month)) for month in range(1, 13)],
            value=str(selected_month),
        )
        
        # 장비 드롭다운
        equipment_dropdown = ft.Dropdown(
            label="장비 선택",
            width=400,
            options=[ft.dropdown.Option(key) for key in equipment_choices.keys()],
        )
        
        # 날짜 정보 업데이트 함수
        def update_date_info(e=None):
            try:
                year = int(year_dropdown.value)
                month = int(month_dropdown.value)
                
                # 휴일 정보 가져오기
                holidays = load_holidays(year, month)
                
                # 선택한 월의 평일 목록
                weekdays = get_weekdays(year, month)
                
                # 휴일 정보 표시
                holidays_str = format_holiday_info(holidays)
                holiday_info.value = f"공휴일: {holidays_str}"
                
                # 작업 일정 정보 표시
                working_days_info.value = f"작업할 평일: {len(weekdays)}일"
                
                page.update()
            except Exception as e:
                holiday_info.value = f"날짜 정보 업데이트 중 오류: {e}"
                page.update()
        
        # 드롭다운 변경 이벤트 연결
        year_dropdown.on_change = update_date_info
        month_dropdown.on_change = update_date_info
        
        # 시작 버튼
        start_button = ft.ElevatedButton(
            "시작하기", 
            width=400, 
            bgcolor=ft.colors.BLUE_700,
            color=ft.colors.WHITE
        )
        
        # 자동화 작업 실행 함수
        def run_automation():
            global selected_year, selected_month, selected_equipment_code
            
            # 작업 상태 업데이트 함수
            def update_status(msg, value=0):
                # UI 업데이트는 page.update() 내에서 수행
                progress_text.value = msg
                progress.value = value / 100
                page.update()
            
            try:
                update_status("작업을 시작합니다...", 0)
                
                try:
                    # 웹드라이버 설정
                    driver = setup_driver()
                    update_status("웹드라이버 초기화 완료", 5)
                except Exception as e:
                    update_status(f"웹드라이버 초기화 오류: {e}", 0)
                    start_button.disabled = False
                    page.update()
                    return
                    
                weekdays = get_weekdays(selected_year, selected_month)
                total_days = len(weekdays)
                
                if total_days == 0:
                    update_status("작업할 평일이 없습니다.", 100)
                    start_button.disabled = False
                    page.update()
                    return
                
                # 휴일 정보 디버깅
                print(f"선택한 연도: {selected_year}, 월: {selected_month}")
                print(f"휴일 목록: {[holiday.strftime('%Y-%m-%d') for holiday in load_holidays(selected_year, selected_month)]}")
                print(f"평일 목록: {[day.strftime('%Y-%m-%d') for day in weekdays]}")
                
                update_status(f"로그인 중...", 10)
                login(driver)
                
                update_status(f"장비 선택 중...", 15)
                select_equipment(driver, selected_equipment_code)
                
                for i, date in enumerate(weekdays):
                    completion_percentage = 20 + int(80 * (i / total_days))
                    update_status(f"{date.strftime('%Y-%m-%d')} 데이터 입력 중... ({i+1}/{total_days})", completion_percentage)
                    input_data(driver, date, selected_year, selected_month, selected_equipment_code)
                    # 대기 시간 최적화
                    time.sleep(random.uniform(0.5, 1))
                
                update_status("작업이 완료되었습니다!", 100)
                
            except Exception as e:
                update_status(f"오류 발생: {e}", 100)
                
            finally:
                if 'driver' in locals():
                    driver.quit()
                
                # 작업 완료 후 버튼 활성화
                start_button.disabled = False
                page.update()
        
        # 시작 버튼 클릭 이벤트 처리
        def on_start_click(e):
            global selected_year, selected_month, selected_equipment_code
            
            # 입력값 유효성 검사
            if not equipment_dropdown.value:
                status_text.value = "장비를 선택해주세요!"
                status_text.color = ft.colors.RED_600
                page.update()
                return
            
            # 글로벌 변수 업데이트
            selected_year = int(year_dropdown.value)
            selected_month = int(month_dropdown.value)
            # equipment_choices에서 선택된 장비의 코드 가져오기
            selected_equipment_code = equipment_choices[equipment_dropdown.value]
            
            # UI 상태 업데이트
            status_text.value = "작업 중..."
            status_text.color = ft.colors.BLUE_600
            start_button.disabled = True
            page.update()
            
            # 별도 스레드에서 자동화 실행
            threading.Thread(target=run_automation, daemon=True).start()
        
        # 버튼 이벤트 연결
        start_button.on_click = on_start_click
        
        # 페이지 초기화 완료 후 날짜 정보 표시
        def tab_loaded():
            update_date_info()
        
        # 컨트롤들을 담을 컨테이너 생성
        container = ft.Container(
            content=ft.Column([
                ft.Text("데이터 입력 자동화", size=24, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                year_dropdown,
                ft.Container(height=10),
                month_dropdown,
                ft.Container(height=10),
                equipment_dropdown,
                ft.Container(height=10),
                holiday_info,
                working_days_info,
                ft.Container(height=20),
                start_button,
                ft.Container(height=10),
                status_text,
                progress,
                progress_text,
            ], spacing=10),
            padding=20,
            border_radius=10,
            bgcolor=ft.colors.WHITE,
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=15,
                color=ft.colors.BLACK12,
                offset=ft.Offset(0, 5),
            )
        )
        
        return container, tab_loaded
    
    # 데이터 수정 탭 콘텐츠
    def build_clear_tab():
        # 상태 표시용 컨트롤
        status_text = ft.Text("준비됨", size=14, color=ft.colors.GREY_700)
        progress = ft.ProgressBar(width=400, value=0)
        progress_text = ft.Text("", size=14, color=ft.colors.BLUE_700)
        
        # 작업 일정 정보 표시
        holiday_info = ft.Text("", size=14, color=ft.colors.BLUE_700)
        working_days_info = ft.Text("", size=14, color=ft.colors.BLUE_700)
        
        # 년도 드롭다운
        year_dropdown = ft.Dropdown(
            label="년도",
            width=400,
            options=[ft.dropdown.Option(str(year)) for year in range(2024, 2031)],
            value=str(selected_year),
        )
        
        # 월 드롭다운
        month_dropdown = ft.Dropdown(
            label="월",
            width=400,
            options=[ft.dropdown.Option(str(month)) for month in range(1, 13)],
            value=str(selected_month),
        )
        
        # 장비 드롭다운
        equipment_dropdown = ft.Dropdown(
            label="장비 선택",
            width=400,
            options=[ft.dropdown.Option(key) for key in equipment_choices.keys()],
        )
        
        # 날짜 선택 달력 - 현재 월의 날짜를 그리드 형태로 표시
        calendar_grid = ft.GridView(
            runs_count=7,
            max_extent=60,
            spacing=2,
            run_spacing=2,
            padding=10,
            child_aspect_ratio=1.0,
            expand=False,
        )
        
        # 날짜 정보 업데이트 함수
        def update_calendar_grid(e=None):
            try:
                if not year_dropdown.value or not month_dropdown.value:
                    return
                    
                year = int(year_dropdown.value)
                month = int(month_dropdown.value)
                
                # 휴일 정보 가져오기
                holidays = load_holidays(year, month)
                
                # 선택한 월의 평일 목록
                weekdays = get_weekdays(year, month)
                
                # 휴일 정보 표시
                holidays_str = format_holiday_info(holidays)
                holiday_info.value = f"공휴일: {holidays_str}"
                
                # 작업 일정 정보 표시
                working_days_info.value = f"작업할 평일: {len(weekdays)}일"
                
                # 해당 월의 모든 날짜 정보 가져오기
                dates = get_month_dates(year, month)
                
                # 달력 헤더 (요일 이름)
                calendar_grid.controls.clear()
                day_headers = ["일", "월", "화", "수", "목", "금", "토"]
                for day_name in day_headers:
                    calendar_grid.controls.append(
                        ft.Container(
                            content=ft.Text(day_name, size=14, text_align=ft.TextAlign.CENTER),
                            bgcolor=ft.colors.BLUE_100,
                            border_radius=5,
                            alignment=ft.alignment.center,
                        )
                    )
                
                # 달력의 첫 날 시작 위치 조정
                first_day_of_month = date(year, month, 1).weekday()  # 0=월요일, 6=일요일
                # 월요일 기준을 일요일 기준으로 변경 (일=0, 월=1, ..., 토=6)
                first_day_of_month = (first_day_of_month + 1) % 7
                
                # 빈 칸 채우기
                for _ in range(first_day_of_month):
                    calendar_grid.controls.append(ft.Container())
                
                # 날짜 버튼 추가
                for date_info in dates:
                    current_date = date_info["date"]
                    day = current_date.day
                    
                    # 주말 또는 공휴일인 경우 색상 변경
                    bg_color = ft.colors.WHITE
                    text_color = ft.colors.BLACK
                    selected_bg_color = ft.colors.BLUE_200
                    
                    if date_info["is_weekend"]:
                        bg_color = ft.colors.RED_50
                        text_color = ft.colors.RED
                        selected_bg_color = ft.colors.RED_200
                    elif date_info["is_holiday"]:
                        bg_color = ft.colors.RED_50
                        text_color = ft.colors.RED
                        selected_bg_color = ft.colors.RED_200
                    
                    # 날짜 체크박스 생성
                    date_checkbox = ft.Checkbox(value=False)
                    
                    # 날짜 컨테이너 생성
                    date_container = ft.Container(
                        content=ft.Column([
                            ft.Text(str(day), color=text_color, text_align=ft.TextAlign.CENTER),
                            date_checkbox
                        ], alignment=ft.MainAxisAlignment.CENTER, spacing=0),
                        bgcolor=bg_color,
                        border_radius=5,
                        alignment=ft.alignment.center,
                        data={
                            "date": current_date,
                            "checkbox": date_checkbox,
                            "bg_color": bg_color,
                            "selected_bg_color": selected_bg_color,
                        }
                    )
                    
                    calendar_grid.controls.append(date_container)
                
                page.update()
            except Exception as e:
                holiday_info.value = f"날짜 정보 업데이트 중 오류: {e}"
                page.update()
        
        # 전체 선택/해제 버튼
        def select_all_dates(e):
            for control in calendar_grid.controls[7:]:  # 헤더 이후부터
                if hasattr(control, 'data') and 'checkbox' in control.data:
                    control.data["checkbox"].value = True
            page.update()
            
        def deselect_all_dates(e):
            for control in calendar_grid.controls[7:]:  # 헤더 이후부터
                if hasattr(control, 'data') and 'checkbox' in control.data:
                    control.data["checkbox"].value = False
            page.update()
            
        # 평일만 선택 버튼
        def select_weekdays_only(e):
            year = int(year_dropdown.value)
            month = int(month_dropdown.value)
            weekdays = get_weekdays(year, month)
            
            for control in calendar_grid.controls[7:]:  # 헤더 이후부터
                if hasattr(control, 'data') and 'checkbox' in control.data and 'date' in control.data:
                    # 평일이면 체크
                    control.data["checkbox"].value = control.data["date"] in weekdays
            page.update()
        
        # 드롭다운 변경 이벤트 연결
        year_dropdown.on_change = update_calendar_grid
        month_dropdown.on_change = update_calendar_grid
        
        # 선택 버튼들
        select_buttons = ft.Row([
            ft.ElevatedButton("전체 선택", on_click=select_all_dates),
            ft.ElevatedButton("전체 해제", on_click=deselect_all_dates),
            ft.ElevatedButton("평일만 선택", on_click=select_weekdays_only),
        ], spacing=10)
        
        # 시작 버튼
        clear_button = ft.ElevatedButton(
            "선택 날짜 데이터 지우기", 
            width=400, 
            bgcolor=ft.colors.RED_700,
            color=ft.colors.WHITE
        )
        
        # 데이터 지우기 작업 실행 함수
        def run_clear_operation():
            global selected_year, selected_month, selected_equipment_code
            
            # 작업 상태 업데이트 함수
            def update_status(msg, value=0):
                # UI 업데이트는 page.update() 내에서 수행
                progress_text.value = msg
                progress.value = value / 100
                page.update()
            
            try:
                update_status("작업을 시작합니다...", 0)
                
                try:
                    # 웹드라이버 설정
                    driver = setup_driver()
                    update_status("웹드라이버 초기화 완료", 5)
                except Exception as e:
                    update_status(f"웹드라이버 초기화 오류: {e}", 0)
                    clear_button.disabled = False
                    page.update()
                    return
                
                # 선택된 날짜 수집
                selected_dates = []
                for control in calendar_grid.controls[7:]:  # 헤더 이후부터
                    if hasattr(control, 'data') and 'checkbox' in control.data and control.data["checkbox"].value:
                        selected_dates.append(control.data["date"])
                
                total_dates = len(selected_dates)
                if total_dates == 0:
                    update_status("선택된 날짜가 없습니다.", 100)
                    clear_button.disabled = False
                    page.update()
                    return
                
                # 로그인 및 장비 선택
                update_status(f"로그인 중...", 10)
                login(driver)
                
                update_status(f"장비 선택 중...", 15)
                select_equipment(driver, selected_equipment_code)
                
                # 선택된 날짜 데이터 지우기
                for i, date in enumerate(selected_dates):
                    completion_percentage = 20 + int(80 * (i / total_dates))
                    update_status(f"{date.strftime('%Y-%m-%d')} 데이터 지우는 중... ({i+1}/{total_dates})", completion_percentage)
                    clear_data(driver, date, selected_year, selected_month, selected_equipment_code)
                    # 대기 시간 최적화
                    time.sleep(random.uniform(0.5, 1))
                
                update_status("데이터 지우기가 완료되었습니다!", 100)
                
            except Exception as e:
                update_status(f"오류 발생: {e}", 100)
                
            finally:
                if 'driver' in locals():
                    driver.quit()
                
                # 작업 완료 후 버튼 활성화
                clear_button.disabled = False
                page.update()
        
        # 시작 버튼 클릭 이벤트 처리
        def on_clear_click(e):
            global selected_year, selected_month, selected_equipment_code
            
            # 입력값 유효성 검사
            if not equipment_dropdown.value:
                status_text.value = "장비를 선택해주세요!"
                status_text.color = ft.colors.RED_600
                page.update()
                return
            
            # 글로벌 변수 업데이트
            selected_year = int(year_dropdown.value)
            selected_month = int(month_dropdown.value)
            # equipment_choices에서 선택된 장비의 코드 가져오기
            selected_equipment_code = equipment_choices[equipment_dropdown.value]
            
            # UI 상태 업데이트
            status_text.value = "작업 중..."
            status_text.color = ft.colors.RED_600
            clear_button.disabled = True
            page.update()
            
            # 별도 스레드에서 자동화 실행
            threading.Thread(target=run_clear_operation, daemon=True).start()
        
        # 버튼 이벤트 연결
        clear_button.on_click = on_clear_click
        
        # 페이지 초기화 완료 후 날짜 정보 표시
        def tab_loaded():
            update_calendar_grid()
        
        # 컨트롤들을 담을 컨테이너 생성
        container = ft.Container(
            content=ft.Column([
                ft.Text("데이터 지우기", size=24, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                year_dropdown,
                ft.Container(height=10),
                month_dropdown,
                ft.Container(height=10),
                equipment_dropdown,
                ft.Container(height=10),
                holiday_info,
                working_days_info,
                ft.Container(height=10),
                ft.Text("삭제할 날짜 선택:", size=16),
                select_buttons,
                calendar_grid,
                ft.Container(height=20),
                clear_button,
                ft.Container(height=10),
                status_text,
                progress,
                progress_text,
            ], spacing=10),
            padding=20,
            border_radius=10,
            bgcolor=ft.colors.WHITE,
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=15,
                color=ft.colors.BLACK12,
                offset=ft.Offset(0, 5),
            )
        )
        
        return container, tab_loaded
    
    # 탭 생성
    input_tab_content, input_tab_loaded = build_input_tab()
    clear_tab_content, clear_tab_loaded = build_clear_tab()
    
    # 탭 컨트롤 생성
    tabs = ft.Tabs(
        selected_index=0,
        animation_duration=300,
        tabs=[
            ft.Tab(
                text="데이터 입력",
                content=input_tab_content,
            ),
            ft.Tab(
                text="데이터 지우기",
                content=clear_tab_content,
            ),
        ],
        expand=1,
    )
    
    # 탭 변경 이벤트 처리
    def on_tabs_change(e):
        if e.control.selected_index == 0:
            input_tab_loaded()
        else:
            clear_tab_loaded()
    
    tabs.on_change = on_tabs_change
    
    # 페이지에 탭 컨트롤 추가
    page.add(tabs)
    
    # 페이지 로드 완료 시 초기 탭 데이터 로드
    def page_loaded(e):
        input_tab_loaded()
    
    page.on_load = page_loaded

# 앱 실행
ft.app(target=main)