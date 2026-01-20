import flet as ft
import time
import random
import calendar
import pandas as pd
import json
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import threading
from datetime import datetime, date

# 글로벌 변수 설정 (기본값)
selected_year = 2025
selected_month = 1
selected_equipment_code = None
excluded_dates = []  # 제외할 날짜 목록

# 기본 설정 정보
default_settings = {
    "username": "g031", 
    "password": "qg031",
    "equipment_list": {
        "1번방 / 17683": "2015-09-14 16:36:22",
        "2번방 / 17675": "2015-09-30 11:08:23",
        "3번방 / 17689": "2015-09-30 11:07:35",
        "4번방 / 100363": "2024-07-11 10:29:04"
    }
}

# 설정 파일 경로
SETTINGS_FILE = "qc_settings.json"

# 휴일 데이터
HOLIDAY_DATA = {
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

# 설정 파일 로드 함수
def load_settings():
    if os.path.exists(SETTINGS_FILE):
        try:
            with open(SETTINGS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"설정 로드 중 오류: {e}")
    return default_settings

# 설정 저장 함수
def save_settings(settings):
    try:
        with open(SETTINGS_FILE, 'w', encoding='utf-8') as f:
            json.dump(settings, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"설정 저장 중 오류: {e}")
        return False

# 휴일 데이터 로드 함수
def load_holidays(year):
    try:
        # 해당 연도의 휴일 목록
        year_holidays = HOLIDAY_DATA.get(str(year), [])
        
        # Timestamp 객체로 변환
        holidays = []
        for holiday in year_holidays:
            date_parts = holiday['date'].split('-')
            month, day = int(date_parts[0]), int(date_parts[1])
            holidays.append(pd.Timestamp(year, month, day))
            
        return holidays
    except Exception as e:
        print(f"휴일 데이터 로드 중 오류 발생: {e}")
        return []

# 평일 목록 가져오기 (휴일, 주말, 제외일 제외)
def get_weekdays(year, month, excluded=None):
    if excluded is None:
        excluded = []
    
    cal = calendar.Calendar()
    holidays = load_holidays(year)
    
    weekdays = []
    for day in cal.itermonthdays2(year, month):
        if day[0] != 0:  # 유효한 날짜인지 확인
            date = pd.Timestamp(year, month, day[0])
            # 월요일~금요일 체크 및 공휴일, 제외일 제외
            exclude_date_str = f"{year}-{month:02d}-{day[0]:02d}"
            if day[1] < 5 and date not in holidays and exclude_date_str not in excluded:
                weekdays.append(date)
    return weekdays

# 웹드라이버 설정
def setup_driver():
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-extensions')
    options.add_argument('--disable-logging')
    options.add_argument('--log-level=3')
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.set_page_load_timeout(10)
    return driver

# 로그인 함수
def login(driver, username, password):
    driver.get('http://qc.ksnmt.or.kr/')
    WebDriverWait(driver, 1).until(EC.presence_of_element_located((By.ID, "userid"))).send_keys(username)
    driver.find_element(By.ID, "passwd").send_keys(password)
    driver.find_element(By.XPATH, '//form[@id="loginfrm"]//input[@type="submit"]').click()

# 장비 선택 함수
def select_equipment(driver, equipment_code):
    WebDriverWait(driver, 3).until(EC.url_contains('gamma'))
    time.sleep(1)
    driver.execute_script(f"javascript:viewContents('{equipment_code}');")

# 데이터 입력 함수
def input_data(driver, date, selected_year, selected_month, selected_equipment_code):
    code, time_info = selected_equipment_code.split()
    url = f'http://qc.ksnmt.or.kr/gamma/reg_gamma_pop.php?GAMMA_YEAR={selected_year}&GAMMA_MONTH={selected_month:02d}&GAMMA_DAY={date.day:02d}&code={code}%20{time_info}'
    driver.get(url)

    value1 = round(random.uniform(2.3, 2.8), 1)
    value2 = round(random.uniform(2.3, 2.8), 1)

    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.NAME, "DETECTOR_SELECT")))
        rows = driver.find_elements(By.XPATH, '//tr[th[contains(text(), "UFOV (95%), 적분균일도 (IU)")]]')

        for row in rows:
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
                    
                time.sleep(0.5)

        save_button = driver.find_element(By.XPATH, '//input[@value="저장"]')
        driver.execute_script("arguments[0].click();", save_button)
        time.sleep(0.5)

    except Exception as e:
        print(f"Error occurred for date {date.date()}: {e}")

# 메인 앱
def main(page: ft.Page):
    global selected_year, selected_month, excluded_dates
    
    # 설정 로드
    settings = load_settings()
    username = settings.get("username", "g031")
    password = settings.get("password", "qg031")
    equipment_choices = settings.get("equipment_list", default_settings["equipment_list"])
    
    # 페이지 설정
    page.title = "KSNMT QC 자동화"
    page.window_width = 350  # 너비 50% 축소
    page.window_height = 600
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 10
    
    # 탭 컨트롤
    tabs = ft.Tabs(
        selected_index=0,
        animation_duration=300,
        tabs=[
            ft.Tab(
                text="자동화",
                icon=ft.icons.PLAY_ARROW,
            ),
            ft.Tab(
                text="환경 설정",
                icon=ft.icons.SETTINGS,
            ),
        ],
        expand=1,
    )
    
    # === 자동화 탭 컨트롤 ===
    # 상태 표시 컨트롤
    status_text = ft.Text("준비됨", size=14, color=ft.colors.GREY_700)
    progress = ft.ProgressBar(width=300, value=0)
    progress_text = ft.Text("", size=14, color=ft.colors.BLUE_700)
    
    # 년도 드롭다운
    year_dropdown = ft.Dropdown(
        label="년도",
        width=300,
        options=[ft.dropdown.Option(str(year)) for year in range(2024, 2031)],
        value=str(selected_year),
    )
    
    # 월 드롭다운
    month_dropdown = ft.Dropdown(
        label="월",
        width=300,
        options=[ft.dropdown.Option(str(month)) for month in range(1, 13)],
        value=str(selected_month),
    )
    
    # 장비 드롭다운
    equipment_dropdown = ft.Dropdown(
        label="장비 선택",
        width=300,
        options=[ft.dropdown.Option(key) for key in equipment_choices.keys()],
    )
    
    # 날짜 제외 영역
    excluded_dates_chips = ft.Row(wrap=True, scroll="auto", height=60)
    
    # 현재 선택된 년/월의 평일 날짜 체크박스들을 담을 컨테이너
    weekday_checkboxes = ft.Column(
        spacing=2,
        scroll="auto",
        height=150,
    )
    
    # 년도/월 변경 시 평일 체크박스 업데이트 함수
    def update_weekday_checkboxes():
        weekday_checkboxes.controls.clear()
        
        year = int(year_dropdown.value)
        month = int(month_dropdown.value)
        
        # 월의 모든 날짜 가져오기
        cal = calendar.Calendar()
        all_days = [day for day in cal.itermonthdays2(year, month) if day[0] != 0]
        
        # 휴일 목록
        holidays = load_holidays(year)
        
        # 체크박스 행을 담을 리스트
        checkbox_rows = []
        current_row = ft.Row(spacing=2)
        days_in_row = 0
        
        for day, weekday in all_days:
            # 주말이거나 휴일인 경우 스킵
            date_obj = pd.Timestamp(year, month, day)
            is_holiday = date_obj in holidays
            is_weekend = weekday >= 5
            
            if is_weekend or is_holiday:
                continue
                
            # 날짜를 문자열로 변환
            date_str = f"{year}-{month:02d}-{day:02d}"
            
            # 이미 제외된 날짜인지 확인
            is_excluded = date_str in excluded_dates
            
            # 체크박스 생성
            checkbox = ft.Checkbox(
                label=f"{day}일",
                value=is_excluded,
                on_change=lambda e, d=date_str: toggle_excluded_date(e, d)
            )
            
            # 현재 행에 추가
            current_row.controls.append(checkbox)
            days_in_row += 1
            
            # 행에 5개가 채워지면 새 행으로
            if days_in_row >= 5:
                checkbox_rows.append(current_row)
                current_row = ft.Row(spacing=2)
                days_in_row = 0
        
        # 마지막 행이 비어있지 않으면 추가
        if current_row.controls:
            checkbox_rows.append(current_row)
        
        # 모든 행을 컬럼에 추가
        for row in checkbox_rows:
            weekday_checkboxes.controls.append(row)
            
        page.update()
    
    # 제외 날짜 토글 함수
    def toggle_excluded_date(e, date_str):
        if e.control.value:  # 체크됨 -> 제외 목록에 추가
            if date_str not in excluded_dates:
                excluded_dates.append(date_str)
        else:  # 체크 해제됨 -> 제외 목록에서 제거
            if date_str in excluded_dates:
                excluded_dates.remove(date_str)
                
        # 제외 날짜 칩 업데이트
        update_excluded_dates_view()
    
    # 제외 날짜 칩 업데이트 함수
    def update_excluded_dates_view():
        excluded_dates_chips.controls.clear()
        
        year = int(year_dropdown.value)
        month = int(month_dropdown.value)
        
        for date_str in excluded_dates:
            try:
                date_obj = datetime.strptime(date_str, "%Y-%m-%d")
                # 현재 선택된 년/월에 해당하는 날짜만 표시
                if date_obj.year == year and date_obj.month == month:
                    excluded_dates_chips.controls.append(
                        ft.Chip(
                            label=ft.Text(f"{date_obj.day}일"),
                            delete_icon=ft.icons.CLOSE,
                            on_delete=lambda e, d=date_str: remove_date(e, d)
                        )
                    )
            except ValueError:
                # 날짜 형식이 잘못된 경우 무시
                pass
                
        page.update()
    
    # 제외 날짜 제거 함수
    def remove_date(e, date_str):
        if date_str in excluded_dates:
            excluded_dates.remove(date_str)
            
            # 체크박스 상태도 업데이트
            for row in weekday_checkboxes.controls:
                for checkbox in row.controls:
                    day = int(checkbox.label.split('일')[0])
                    year = int(year_dropdown.value)
                    month = int(month_dropdown.value)
                    cb_date_str = f"{year}-{month:02d}-{day:02d}"
                    
                    if cb_date_str == date_str:
                        checkbox.value = False
            
            update_excluded_dates_view()
    
    # 모든 날짜 선택/해제 버튼
    def select_all_dates(e):
        year = int(year_dropdown.value)
        month = int(month_dropdown.value)
        
        # 해당 월의 모든 평일 가져오기
        cal = calendar.Calendar()
        holidays = load_holidays(year)
        
        all_weekdays = []
        for day, weekday in cal.itermonthdays2(year, month):
            if day != 0 and weekday < 5:  # 평일만
                date_obj = pd.Timestamp(year, month, day)
                if date_obj not in holidays:  # 휴일 제외
                    date_str = f"{year}-{month:02d}-{day:02d}"
                    all_weekdays.append(date_str)
        
        # 모든 체크박스 선택
        for row in weekday_checkboxes.controls:
            for checkbox in row.controls:
                checkbox.value = True
        
        # 제외 날짜 목록 업데이트
        for date_str in all_weekdays:
            if date_str not in excluded_dates:
                excluded_dates.append(date_str)
                
        update_excluded_dates_view()
        page.update()
    
    def deselect_all_dates(e):
        year = int(year_dropdown.value)
        month = int(month_dropdown.value)
        
        # 현재 월의 제외 날짜 찾기
        current_month_dates = []
        for date_str in excluded_dates:
            try:
                date_obj = datetime.strptime(date_str, "%Y-%m-%d")
                if date_obj.year == year and date_obj.month == month:
                    current_month_dates.append(date_str)
            except ValueError:
                pass
        
        # 제외 목록에서 제거
        for date_str in current_month_dates:
            excluded_dates.remove(date_str)
        
        # 모든 체크박스 해제
        for row in weekday_checkboxes.controls:
            for checkbox in row.controls:
                checkbox.value = False
        
        update_excluded_dates_view()
        page.update()
    
    # 선택 버튼들
    select_all_button = ft.ElevatedButton(
        "모두 선택",
        on_click=select_all_dates,
        style=ft.ButtonStyle(
            color=ft.colors.WHITE,
            bgcolor=ft.colors.BLUE,
        ),
        width=145,
    )
    
    deselect_all_button = ft.ElevatedButton(
        "모두 해제",
        on_click=deselect_all_dates,
        style=ft.ButtonStyle(
            color=ft.colors.WHITE,
            bgcolor=ft.colors.RED,
        ),
        width=145,
    )
    
    selection_buttons = ft.Row([
        select_all_button,
        deselect_all_button,
    ], spacing=10)
    
    # 시작 버튼
    start_button = ft.ElevatedButton(
        "시작하기", 
        width=300, 
        bgcolor=ft.colors.BLUE_700,
        color=ft.colors.WHITE
    )
    
    # 자동화 실행 함수
    def run_automation():
        global selected_year, selected_month, excluded_dates
        settings = load_settings()  # 최신 설정 로드
        
        def update_status(msg, value=0):
            progress_text.value = msg
            progress.value = value / 100
            page.update()
        
        try:
            update_status("작업을 시작합니다...", 0)
            
            try:
                driver = setup_driver()
                update_status("웹드라이버 초기화 완료", 5)
            except Exception as e:
                update_status(f"웹드라이버 초기화 오류: {e}", 0)
                start_button.disabled = False
                page.update()
                return
                
            # 제외 날짜가 적용된 평일 목록 가져오기
            weekdays = get_weekdays(selected_year, selected_month, excluded_dates)
            total_days = len(weekdays)
            
            if total_days == 0:
                update_status("작업할 날짜가 없습니다. 다른 월을 선택하거나 제외된 날짜를 확인하세요.", 0)
                start_button.disabled = False
                page.update()
                return
            
            # 로그인 시 저장된 계정 정보 사용
            update_status(f"로그인 중... (계정: {settings['username']})", 10)
            login(driver, settings['username'], settings['password'])
            
            selected_equipment_code = equipment_choices[equipment_dropdown.value]
            update_status(f"장비 선택 중... ({equipment_dropdown.value})", 15)
            select_equipment(driver, selected_equipment_code)
            
            for i, date in enumerate(weekdays):
                completion_percentage = 20 + int(80 * (i / total_days))
                update_status(f"{date.strftime('%Y-%m-%d')} 데이터 입력 중... ({i+1}/{total_days})", completion_percentage)
                input_data(driver, date, selected_year, selected_month, selected_equipment_code)
                time.sleep(random.uniform(0.5, 1))
            
            update_status("작업이 완료되었습니다!", 100)
            
        except Exception as e:
            update_status(f"오류 발생: {e}", 100)
            
        finally:
            if 'driver' in locals():
                driver.quit()
            
            start_button.disabled = False
            page.update()
    
    # 시작 버튼 클릭 이벤트
    def on_start_click(e):
        global selected_year, selected_month
        
        if not equipment_dropdown.value:
            status_text.value = "장비를 선택해주세요!"
            status_text.color = ft.colors.RED_600
            page.update()
            return
        
        selected_year = int(year_dropdown.value)
        selected_month = int(month_dropdown.value)
        
        status_text.value = "작업 중..."
        status_text.color = ft.colors.BLUE_600
        start_button.disabled = True
        page.update()
        
        threading.Thread(target=run_automation, daemon=True).start()
    
    # 년도/월 변경 이벤트 - 제외 날짜 리스트 업데이트
    def on_period_change(_):
        update_weekday_checkboxes()
        update_excluded_dates_view()
        
    year_dropdown.on_change = on_period_change
    month_dropdown.on_change = on_period_change
    
    # 버튼 이벤트 연결
    start_button.on_click = on_start_click
    
    # 날짜 선택 섹션 헤더
    excluded_dates_header = ft.Text("날짜 선택", size=16, weight=ft.FontWeight.BOLD)
    excluded_dates_help = ft.Text("체크된 날짜는 작업에서 제외됩니다.", size=12, italic=True)
    
    # 자동화 탭 컨테이너
    automation_tab = ft.Container(
        content=ft.Column([
            ft.Text("QC 데이터 입력", size=18, weight=ft.FontWeight.BOLD),
            ft.Divider(),
            year_dropdown,
            ft.Container(height=5),
            month_dropdown,
            ft.Container(height=5),
            equipment_dropdown,
            ft.Container(height=10),
            excluded_dates_header,
            excluded_dates_help,
            selection_buttons,
            weekday_checkboxes,
            excluded_dates_chips,
            ft.Container(height=10),
            start_button,
            ft.Container(height=10),
            status_text,
            progress,
            progress_text,
        ], spacing=5),
        padding=10,
    )
    
    # === 환경 설정 탭 컨트롤 ===
    settings_username = ft.TextField(
        label="사용자 ID",
        value=username,
        width=300,
    )
    
    settings_password = ft.TextField(
        label="비밀번호",
        value=password,
        password=True,
        can_reveal_password=True,
        width=300,
    )
    
    # 장비 목록
    equipment_list = ft.ListView(
        spacing=10,
        padding=10,
        height=200,
    )
    
    # 장비 리스트 새로고침
    def refresh_equipment_list():
        equipment_list.controls.clear()
        
        for name, code in equipment_choices.items():
            equipment_list.controls.append(
                ft.Card(
                    content=ft.Container(
                        content=ft.Column([
                            ft.Row([
                                ft.Text(name, weight=ft.FontWeight.BOLD),
                                ft.IconButton(
                                    icon=ft.icons.DELETE,
                                    on_click=lambda e, n=name: delete_equipment(n)
                                )
                            ]),
                            ft.Text(f"코드: {code}", size=12),
                        ]),
                        padding=10,
                    )
                )
            )
        page.update()
    
    # 장비 삭제
    def delete_equipment(name):
        if name in equipment_choices:
            del equipment_choices[name]
            refresh_equipment_list()
            
            # 드롭다운 업데이트
            equipment_dropdown.options = [ft.dropdown.Option(key) for key in equipment_choices.keys()]
            if equipment_dropdown.value not in equipment_choices:
                equipment_dropdown.value = None
            page.update()
    
    # 장비 추가 컨트롤
    equipment_name = ft.TextField(
        label="장비명",
        width=300,
    )
    
    equipment_code = ft.TextField(
        label="장비코드",
        width=300,
    )
    
    # 장비 추가 버튼
    def add_equipment(e):
        name = equipment_name.value.strip()
        code = equipment_code.value.strip()
        
        if not name or not code:
            page.snack_bar = ft.SnackBar(content=ft.Text("장비명과 코드를 모두 입력하세요."))
            page.snack_bar.open = True
            page.update()
            return
            
        equipment_choices[name] = code
        refresh_equipment_list()
        
        
        # 드롭다운 업데이트
        equipment_dropdown.options = [ft.dropdown.Option(key) for key in equipment_choices.keys()]
        page.update()
        
        # 입력 필드 초기화
        equipment_name.value = ""
        equipment_code.value = ""
        page.update()
    
    add_equipment_button = ft.ElevatedButton(
        "장비 추가",
        on_click=add_equipment,
        width=300,
    )
    
    # 설정 저장 버튼
    def save_settings_action(e):
        new_settings = {
            "username": settings_username.value,
            "password": settings_password.value,
            "equipment_list": equipment_choices
        }
        
        if save_settings(new_settings):
            page.snack_bar = ft.SnackBar(content=ft.Text("설정이 저장되었습니다."))
            page.snack_bar.open = True
            page.update()
        else:
            page.snack_bar = ft.SnackBar(content=ft.Text("설정 저장 중 오류가 발생했습니다."))
            page.snack_bar.open = True
            page.update()
    
    save_settings_button = ft.ElevatedButton(
        "설정 저장",
        on_click=save_settings_action,
        width=300,
        bgcolor=ft.colors.GREEN_700,
        color=ft.colors.WHITE,
    )
    
    # 환경 설정 탭 컨테이너
    settings_tab = ft.Container(
        content=ft.Column([
            ft.Text("환경 설정", size=18, weight=ft.FontWeight.BOLD),
            ft.Divider(),
            ft.Text("계정 정보", weight=ft.FontWeight.BOLD),
            settings_username,
            settings_password,
            ft.Container(height=15),
            ft.Text("장비 관리", weight=ft.FontWeight.BOLD),
            equipment_name,
            equipment_code,
            add_equipment_button,
            ft.Container(height=10),
            ft.Text("등록된 장비", weight=ft.FontWeight.BOLD),
            equipment_list,
            ft.Container(height=15),
            save_settings_button,
        ], spacing=5),
        padding=10,
    )
    
    # 탭 내용 설정
    def on_tab_change(e):
        tabs_content.content = tab_contents[e.control.selected_index]
        
        # 환경설정 탭으로 가면 장비 목록 새로고침
        if e.control.selected_index == 1:
            refresh_equipment_list()
            
        page.update()
    
    tabs.on_change = on_tab_change
    
    # 탭 내용 딕셔너리
    tab_contents = {
        0: automation_tab,
        1: settings_tab
    }
    
    # 탭 내용 컨테이너
    tabs_content = ft.Container(
        content=automation_tab
    )
    
    # 페이지에 컨트롤 추가
    page.add(
        ft.Container(
            content=ft.Column([
                ft.Text("KSNMT QC 자동화", size=20, weight=ft.FontWeight.BOLD, text_align=ft.TextAlign.CENTER),
                tabs,
                tabs_content,
            ]),
            padding=5,
            border_radius=10,
            bgcolor=ft.colors.WHITE,
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=15,
                color=ft.colors.BLACK12,
                offset=ft.Offset(0, 5),
            )
        )
    )
    
    # 초기 장비 목록 로드
    refresh_equipment_list()

# 앱 실행
ft.app(target=main)
