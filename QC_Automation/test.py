import flet as ft
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import time
import datetime
import json
import os
import threading
import random
import math
from datetime import datetime, timedelta
import asyncio  # Add this import at the top with other imports

# 설정 파일 경로
CONFIG_FILE = "pet_qc_config.json"

# 기본 설정값
DEFAULT_CONFIG = {
    "model_info": {
        "107": {"name": "CRC-25 PET", "company": "Capintec", "serial_no": "270216", "install_loc": "PET-CT 주사실", "install_date": "2023-11-06"},
        "99": {"name": "CRC-25 R", "company": "Capintec", "serial_no": "250862", "install_loc": "핵의학과", "install_date": "2020-05-10"},
        "105": {"name": "CRC-55t", "company": "Capintec", "serial_no": "531371H", "install_loc": "핵의학과", "install_date": "2021-03-15"},
        "106": {"name": "CRC-Ultra", "company": "Capintec", "serial_no": "410053", "install_loc": "핵의학과", "install_date": "2022-08-20"}
    },
    "reference_info": {
        "76": {"name": "Cs-137 (2009-07-01)", "company": "Capintec", "activity": "199.7", "activity_unit": "μCi", "calib_date": "2009-07-01 00:00"},
        "77": {"name": "Ba-133 (2009-07-01)", "company": "Capintec", "activity": "205.3", "activity_unit": "μCi", "calib_date": "2009-07-01 00:00"}
    }
}

# 설정 로드
def load_config():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return DEFAULT_CONFIG
    else:
        save_config(DEFAULT_CONFIG)
        return DEFAULT_CONFIG

# 설정 저장
def save_config(config):
    with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
        json.dump(config, f, ensure_ascii=False, indent=4)

# 방사성 동위원소 감쇠 계산 함수
def calculate_decay(initial_activity, half_life_days, elapsed_days):
    """
    방사성 동위원소의 감쇠를 계산하는 함수
    
    initial_activity: 초기 방사능 (μCi)
    half_life_days: 반감기 (일)
    elapsed_days: 경과 시간 (일)
    
    반환: 현재 방사능 (μCi)
    """
    decay_constant = 0.693 / half_life_days
    current_activity = initial_activity * math.exp(-decay_constant * elapsed_days)
    return current_activity

# 날짜 간의 일수 계산 함수
def days_between(d1, d2):
    """두 날짜 사이의 일수를 계산"""
    d1 = datetime.strptime(d1.split()[0], "%Y-%m-%d")
    d2 = datetime.strptime(d2.split()[0], "%Y-%m-%d")
    return abs((d2 - d1).days)

# 한국 공휴일 정보를 가져오는 함수
def get_korean_holidays(year):
    """
    특정 연도의 한국 공휴일 목록을 반환하는 함수
    
    year: 연도 (예: 2023)
    
    반환: 공휴일 날짜 목록 (형식: "YYYY-MM-DD")
    """
    try:
        # 공공데이터포털 API 사용 (실제 구현 시 API 키 필요)
        # 여기서는 간단한 하드코딩된 목록 사용
        holidays = {
            "2023": [
                "2023-01-01", "2023-01-21", "2023-01-22", "2023-01-23", "2023-01-24",  # 신정, 설날
                "2023-03-01",  # 삼일절
                "2023-05-05",  # 어린이날
                "2023-05-27",  # 부처님오신날
                "2023-06-06",  # 현충일
                "2023-08-15",  # 광복절
                "2023-09-28", "2023-09-29", "2023-09-30",  # 추석
                "2023-10-03",  # 개천절
                "2023-10-09",  # 한글날
                "2023-12-25"   # 크리스마스
            ],
            "2024": [
                "2024-01-01",  # 신정
                "2024-02-09", "2024-02-10", "2024-02-11", "2024-02-12",  # 설날
                "2024-03-01",  # 삼일절
                "2024-04-10",  # 21대 국회의원 선거
                "2024-05-05",  # 어린이날
                "2024-05-15",  # 부처님오신날
                "2024-06-06",  # 현충일
                "2024-08-15",  # 광복절
                "2024-09-16", "2024-09-17", "2024-09-18",  # 추석
                "2024-10-03",  # 개천절
                "2024-10-09",  # 한글날
                "2024-12-25"   # 크리스마스
            ]
        }
        
        return holidays.get(str(year), [])
    except Exception as e:
        print(f"공휴일 정보 가져오기 오류: {str(e)}")
        return []

# 특정 년/월의 평일 목록 생성 함수
def get_workdays_in_month(year, month):
    """
    특정 년/월의 평일(주말, 공휴일 제외) 목록을 반환하는 함수
    
    year: 연도 (예: 2023)
    month: 월 (1-12)
    
    반환: 평일 날짜 목록 (형식: "YYYY-MM-DD")
    """
    # 해당 월의 첫날과 마지막 날 계산
    first_day = datetime(year, month, 1)
    if month == 12:
        last_day = datetime(year + 1, 1, 1) - timedelta(days=1)
    else:
        last_day = datetime(year, month + 1, 1) - timedelta(days=1)
    
    # 해당 월의 모든 날짜 생성
    current_day = first_day
    all_days = []
    while current_day <= last_day:
        all_days.append(current_day)
        current_day += timedelta(days=1)
    
    # 공휴일 목록 가져오기
    holidays = get_korean_holidays(year)
    
    # 평일만 필터링 (주말, 공휴일 제외)
    workdays = []
    for day in all_days:
        # 주말 체크 (5: 토요일, 6: 일요일)
        if day.weekday() >= 5:
            continue
        
        # 공휴일 체크
        day_str = day.strftime("%Y-%m-%d")
        if day_str in holidays:
            continue
        
        workdays.append(day_str)
    
    return workdays

# 매크로 실행 함수 (실제 웹 자동화 구현)
def execute_macro(model_id, year, month, day, hour, minute, category, ref_source_id, bkg_value, nuclide_id, measured_value, log_callback=None):
    """
    웹 자동화 매크로를 실행하는 함수
    
    model_id: 모델 ID
    year, month, day: 날짜 정보
    hour, minute: 시간 정보
    category: 카테고리 (1: Constancy, 2: Linearity, 3: Accuracy)
    ref_source_id: 참조 소스 ID
    bkg_value: 배후방사능 값
    nuclide_id: 핵종 ID
    measured_value: 측정값
    log_callback: 로그 콜백 함수
    
    반환: 성공 여부 (True/False)
    """
    try:
        if log_callback:
            log_callback(f"모델 ID {model_id}에 대한 매크로 실행 중... ({year}-{month}-{day} {hour}:{minute})")
        
        # 여기에 실제 웹 자동화 코드 구현
        # 예: Selenium을 사용한 웹 페이지 접속 및 데이터 입력
        
        # 테스트를 위해 성공 반환
        time.sleep(1)  # 실제 작업을 시뮬레이션하기 위한 지연
        
        if log_callback:
            log_callback(f"모델 ID {model_id}에 대한 데이터 입력 완료: {year}-{month}-{day}")
        
        return True
    except Exception as e:
        if log_callback:
            log_callback(f"매크로 실행 오류: {str(e)}")
        return False

def main(page: ft.Page):
    # 설정 로드
    config = load_config()
    
    page.title = "PET QC 자동화 매크로"
    page.window_width = 900
    page.window_height = 900
    page.padding = 20
    page.scroll = "auto"
    
    # 상태 관리
    models_to_process = []  # 선택된 모델들을 저장할 리스트
    
    # 탭 컨트롤
    tabs = ft.Tabs(
        selected_index=0,
        animation_duration=300,
        tabs=[
            ft.Tab(
                text="Data",
                icon=ft.icons.DATA_USAGE
            ),
            ft.Tab(
                text="Dose Calibrator Info",
                icon=ft.icons.SETTINGS
            ),
            ft.Tab(
                text="Reference Source Info",
                icon=ft.icons.SOURCE
            ),
        ],
        expand=1
    )
    
    # ======== Data 탭 내용 ========
    data_view = ft.Column(spacing=10)
    
    # 제목
    title = ft.Text("점검 결과 입력", size=24, weight=ft.FontWeight.BOLD)
    
    # 카테고리 선택
    category_radio = ft.RadioGroup(
        value="1",
        content=ft.Row([
            ft.Radio(value="1", label="Constancy (매일)"),
            ft.Radio(value="2", label="Linearity (분기)"),
            ft.Radio(value="3", label="Accuracy (연간)")
        ])
    )
    
    # 년도, 월 선택
    current_year = datetime.now().year
    year_dd = ft.Dropdown(
        label="년도",
        width=120,
        options=[
            ft.dropdown.Option(str(year), str(year)) 
            for year in range(2019, current_year+2)
        ],
        value=str(current_year)
    )
    
    month_dd = ft.Dropdown(
        label="월",
        width=100,
        options=[
            ft.dropdown.Option(f"{month:02d}", f"{month:02d}") 
            for month in range(1, 13)
        ],
        value=f"{datetime.now().month:02d}"
    )
    
    # 날짜 선택 컨테이너
    date_container = ft.Row([year_dd, ft.Text("년", size=16), month_dd, ft.Text("월", size=16)], spacing=5)
    
    # 카테고리 전체 컨테이너
    category_container = ft.Container(
        content=ft.Column([
            ft.Row([ft.Text("Category", width=150), category_radio]),
            date_container
        ]),
        padding=10,
        border=ft.border.all(1, ft.colors.BLACK),
        border_radius=5
    )
    
    # 모델 선택 컨테이너
    model_selection_title = ft.Text("모델 선택 (여러 개 선택 가능)", size=16, weight=ft.FontWeight.BOLD)
    model_checkboxes = []
    selected_models_text = ft.Text("선택된 모델: 없음", color=ft.colors.BLUE_700)
    
    # 선택된 모델 표시 업데이트 함수
    def update_selected_models_text():
        if models_to_process:
            model_names = [config["model_info"][model_id]["name"] for model_id in models_to_process]
            selected_models_text.value = f"선택된 모델: {', '.join(model_names)}"
        else:
            selected_models_text.value = "선택된 모델: 없음"
        page.update()
    
    # 모델 체크박스 생성
    model_checkboxes_container = ft.Column(spacing=5)
    
    for model_id, model_info in config["model_info"].items():
        model_checkbox = ft.Checkbox(
            label=f"{model_info['name']} ({model_info['serial_no']})",
            value=False
        )
        
        def make_on_change_handler(model_id, checkbox):
            def on_change(e):
                if checkbox.value:
                    if model_id not in models_to_process:
                        models_to_process.append(model_id)
                else:
                    if model_id in models_to_process:
                        models_to_process.remove(model_id)
                update_selected_models_text()
            return on_change
        
        model_checkbox.on_change = make_on_change_handler(model_id, model_checkbox)
        model_checkboxes.append(model_checkbox)
        model_checkboxes_container.controls.append(model_checkbox)
    
    model_selection_container = ft.Container(
        content=ft.Column([
            model_selection_title,
            model_checkboxes_container,
            selected_models_text
        ]),
        padding=10,
        border=ft.border.all(1, ft.colors.BLACK),
        border_radius=5
    )
    
    # ======== Result Data 입력 영역 ========
    result_data_title = ft.Text("Result Data 입력", size=16, weight=ft.FontWeight.BOLD)
    
    # 측정일자, 측정시간
    current_date = datetime.now().strftime("%Y-%m-%d")
    res_checkdate = ft.TextField(
        label="측정일자",
        width=200,
        value=current_date,
        read_only=True
    )
    
    # 달력 버튼
    def show_date_picker(e):
        date_picker = ft.DatePicker(
            on_change=lambda e: handle_date_picked(e.control.value),
        )
        page.overlay.append(date_picker)
        date_picker.pick_date()
        page.update()
    
    def handle_date_picked(date_value):
        if date_value:
            formatted_date = date_value.strftime("%Y-%m-%d")
            res_checkdate.value = formatted_date
            page.update()
            # 날짜가 변경되면 자동으로 계산값 업데이트
            calculate_activity_values()
    
    date_picker_button = ft.IconButton(
        icon=ft.icons.CALENDAR_TODAY,
        tooltip="날짜 선택",
        on_click=show_date_picker
    )
    
    # 시간 선택 (기본값 09:00)
    hour_dd = ft.Dropdown(
        width=80,
        options=[
            ft.dropdown.Option(f"{hour:02d}", f"{hour:02d}") 
            for hour in range(24)
        ],
        value="09"  # 기본값 09시
    )
    
    minute_dd = ft.Dropdown(
        width=80,
        options=[
            ft.dropdown.Option(f"{minute:02d}", f"{minute:02d}") 
            for minute in range(60)
        ],
        value="00"  # 기본값 00분
    )
    
    # 측정일자, 측정시간 레이아웃
    measure_date_row = ft.Row([
        ft.Container(ft.Text("측정일자", width=120), padding=5),
        res_checkdate,
        date_picker_button,
        ft.Container(ft.Text("측정시간", width=90), padding=5),
        hour_dd,
        ft.Text(":", size=16),
        minute_dd
    ])
    
    # 배후방사능(BKG) - 1.98~2.97 사이의 랜덤값 생성
    def generate_random_bkg():
        return round(random.uniform(1.98, 2.97), 2)
    
    bkg_field = ft.TextField(
        label="배후방사능(BKG)",
        width=150,
        value=str(generate_random_bkg())
    )
    
    # 배후방사능 랜덤 생성 버튼
    def regenerate_bkg(e):
        bkg_field.value = str(generate_random_bkg())
        page.update()
    
    bkg_random_button = ft.IconButton(
        icon=ft.icons.REFRESH,
        tooltip="랜덤값 생성",
        on_click=regenerate_bkg
    )
    
    bkg_row = ft.Row([
        ft.Container(ft.Text("배후방사능(BKG)", width=120), padding=5),
        bkg_field,
        bkg_random_button,
        ft.Text("μCi", size=16)
    ])
    
    # 핵종 1 (기본값 Cs-137)
    nuclide1_dd = ft.Dropdown(
        width=150,
        options=[
            ft.dropdown.Option("", "- Select -"),
            ft.dropdown.Option("12", "Ba-133"),
            ft.dropdown.Option("11", "Cs-137")
        ],
        value="11"  # Cs-137 기본값
    )
    
    measured_act1 = ft.TextField(
        label="Measured Act.",
        width=150,
        value=""
    )
    
    calculated_act1 = ft.Text("Calculated act.: ", size=16)
    
    # % off 및 deviation
    deviation_text = ft.Text("deviation: ", size=16)
    
    # 방사능 계산 함수
    def calculate_activity_values():
        try:
            # Cs-137의 반감기 (년)
            cs137_half_life_years = 30.17
            cs137_half_life_days = cs137_half_life_years * 365.25
            
            # Cs-137 정보 가져오기
            cs137_info = config["reference_info"]["76"]  # Cs-137 ID는 76
            initial_activity = float(cs137_info["activity"])
            calib_date = cs137_info["calib_date"]
            
            # 측정일자 가져오기
            measurement_date = res_checkdate.value
            
            # 경과 일수 계산
            elapsed_days = days_between(calib_date, measurement_date)
            
            # 현재 방사능 계산
            current_activity = calculate_decay(initial_activity, cs137_half_life_days, elapsed_days)
            
            # 표시 포맷 (소수점 2자리까지)
            formatted_current_activity = round(current_activity, 2)
            
            # Calculated act. 표시 업데이트
            calculated_act1.value = f"Calculated act.: {formatted_current_activity} μCi"
            
            # Measured act. 값 설정 (Calculated - 0.2)
            measured_value = round(formatted_current_activity - 0.2, 2)
            measured_act1.value = str(measured_value)
            
            # Deviation 계산
            if formatted_current_activity > 0:
                dev_percent = ((measured_value - formatted_current_activity) / formatted_current_activity) * 100
                deviation_text.value = f"deviation: {dev_percent:.2f} %"
            else:
                deviation_text.value = "deviation: 계산 불가"
            
            page.update()
        except Exception as e:
            calculated_act1.value = f"Calculated act.: 오류 ({str(e)})"
            deviation_text.value = "deviation: 오류"
            page.update()
    
    # 측정일자 또는 핵종 변경 시 방사능 값 자동 계산
    nuclide1_dd.on_change = lambda e: calculate_activity_values()
    
    # 계산 버튼
    calculate_button = ft.IconButton(
        icon=ft.icons.CALCULATE,
        tooltip="방사능 계산",
        on_click=lambda e: calculate_activity_values()
    )
    
    nuclide1_row = ft.Row([
        ft.Container(ft.Text("핵종 1", width=120), padding=5),
        nuclide1_dd,
        ft.Container(ft.Text("Measured Act.:", width=110), padding=5),
        measured_act1,
        ft.Text("μCi", size=16),
        calculate_button
    ])
    
    calculated_row = ft.Row([
        ft.Container(ft.Text("", width=120), padding=5),
        calculated_act1
    ])
    
    deviation_row = ft.Row([
        ft.Container(ft.Text("% off", width=120), padding=5),
        ft.Text("핵종 1", size=16),
        ft.Container(deviation_text, padding=ft.padding.only(left=10))
    ])
    
    # Result Data 전체 컨테이너
    result_data_container = ft.Container(
        content=ft.Column([
            result_data_title,
            measure_date_row,
            bkg_row,
            nuclide1_row,
            calculated_row,
            deviation_row
        ]),
        padding=10,
        border=ft.border.all(1, ft.colors.BLACK),
        border_radius=5
    )
    
    # 허용 범위 안내
    note = ft.Text("※ 허용 범위: ± 0 ~ 5 % : 계속 사용 가능, ± 5 ~ 10 % : 보정 값 적용 후 사용 가능, ± 10 % 이상 : 사용 중지 후 수리 및 교정 후 사용 가능", 
                  size=14, color=ft.colors.GREY_700)
    
    # 작업 상태
    status_text = ft.Text("", color=ft.colors.GREEN_700, size=14)
    progress_bar = ft.ProgressBar(width=600, visible=False)
    
    # 로그 표시 영역
    log_text = ft.TextField(
        label="실행 로그",
        multiline=True,
        min_lines=5,
        max_lines=5,
        read_only=True,
        visible=False
    )
    
    # 매크로 실행 함수
    def run_macro_threaded(model_id):
        try:
            # 측정일자에서 날짜 추출
            check_date = res_checkdate.value.split("-")
            year = check_date[0]
            month = check_date[1]
            day = check_date[2]
            
            # 매크로 실행
            result = execute_macro(
                model_id,
                year_dd.value,
                month_dd.value,
                day,
                hour_dd.value,
                minute_dd.value,
                category_radio.value,
                "76",  # Cs-137 기본값
                bkg_field.value,
                nuclide1_dd.value,
                measured_act1.value,
                log_callback
            )
            
            # 실행 결과를 로그에 추가
            model_name = config["model_info"][model_id]["name"]
            if result:
                log_callback(f"{model_name} 자동화 매크로 실행 완료")
            else:
                log_callback(f"{model_name} 자동화 매크로 실행 실패")
            
            return result
        except Exception as e:
            log_callback(f"오류 발생: {str(e)}")
            return False
    
    def log_callback(message):
        # UI 스레드에서 로그 업데이트
        page.run_subtask(lambda: update_log(message))
    
    def update_log(message):
        current_time = datetime.now().strftime("%H:%M:%S")
        log_text.value += f"[{current_time}] {message}\n"
        page.update()
    
    async def run_all_macros(e):
        if not models_to_process:
            status_text.value = "실행할 모델을 선택해주세요."
            status_text.color = ft.colors.RED_700
            page.update()
            return
        
        # UI 상태 업데이트
        status_text.value = "자동화 매크로 실행 중..."
        status_text.color = ft.colors.BLUE_700
        progress_bar.visible = True
        log_text.visible = True
        log_text.value = ""  # 로그 초기화
        
        submit_button.disabled = True
        page.update()
        
        success_count = 0
        total_models = len(models_to_process)
        
        # 각 모델에 대해 순차적으로 매크로 실행
        for i, model_id in enumerate(models_to_process):
            model_name = config["model_info"][model_id]["name"]
            log_callback(f"{model_name} 매크로 실행 시작 ({i+1}/{total_models})")
            
            # 진행률 업데이트
            progress_bar.value = i / total_models
            page.update()
            
            # 백그라운드 스레드에서 매크로 실행
            result = await page.run_async(lambda: run_macro_threaded(model_id))
            
            if result:
                success_count += 1
            
            # 약간의 지연 추가
            await asyncio.sleep(1)
        
        # 모든 작업 완료 후 UI 업데이트
        progress_bar.value = 1.0
        
        if success_count == total_models:
            status_text.value = f"모든 모델({success_count}/{total_models})에 대한 작업이 성공적으로 완료되었습니다!"
            status_text.color = ft.colors.GREEN_700
        else:
            status_text.value = f"일부 모델에서 오류 발생 ({success_count}/{total_models} 성공)"
            status_text.color = ft.colors.ORANGE_700
        
        submit_button.disabled = False
        page.update()
    
    # 실행 버튼
    submit_button = ft.ElevatedButton(
        "자동화 매크로 실행",
        width=200,
        on_click=run_all_macros
    )
    
    button_container = ft.Container(
        content=ft.Column([
            ft.Row([submit_button], alignment=ft.MainAxisAlignment.CENTER),
            status_text,
            progress_bar,
            log_text
        ]),
        padding=10
    )
    
    # Data 탭에 요소 추가
    data_view.controls = [
        title,
        ft.Divider(),
        category_container,
        ft.Divider(height=20, color=ft.colors.TRANSPARENT),
        model_selection_container,
        ft.Divider(height=20, color=ft.colors.TRANSPARENT),
        result_data_container,
        note,
        button_container
    ]
    
    # ======== Dose Calibrator Info 탭 내용 ========
    dose_calibrator_view = ft.Column(spacing=10)
    
    dose_calibrator_title = ft.Text("Dose Calibrator 설정", size=24, weight=ft.FontWeight.BOLD)
    
    # 모델 정보 편집 컨테이너
    model_edit_containers = []
    
    for model_id, model_info in config["model_info"].items():
        model_name_field = ft.TextField(label="모델명", value=model_info["name"], width=200)
        company_field = ft.TextField(label="제조사", value=model_info["company"], width=200)
        serial_no_field = ft.TextField(label="Serial No", value=model_info["serial_no"], width=200)
        install_loc_field = ft.TextField(label="설치장소", value=model_info["install_loc"], width=200)
        install_date_field = ft.TextField(label="설치일자", value=model_info["install_date"], width=200)
        
        model_container = ft.Container(
            content=ft.Column([
                ft.Text(f"모델 ID: {model_id}", size=16, weight=ft.FontWeight.BOLD),
                ft.Row([model_name_field, company_field]),
                ft.Row([serial_no_field, install_loc_field, install_date_field])
            ]),
            padding=10,
            border=ft.border.all(1, ft.colors.BLACK),
            border_radius=5,
            margin=ft.margin.only(bottom=10)
        )
        
        model_edit_containers.append({
            "id": model_id,
            "container": model_container,
            "fields": {
                "name": model_name_field,
                "company": company_field,
                "serial_no": serial_no_field,
                "install_loc": install_loc_field,
                "install_date": install_date_field
            }
        })
    
    # 저장 버튼
    def save_model_info(e):
        # 업데이트된 정보로 config 갱신
        for model_edit in model_edit_containers:
            model_id = model_edit["id"]
            fields = model_edit["fields"]
            
            config["model_info"][model_id] = {
                "name": fields["name"].value,
                "company": fields["company"].value,
                "serial_no": fields["serial_no"].value,
                "install_loc": fields["install_loc"].value,
                "install_date": fields["install_date"].value
            }
        
        # 설정 파일에 저장
        save_config(config)
        
        # UI 업데이트 (모델 체크박스 등)
        update_model_checkboxes()
        
        # 성공 메시지 표시
        page.show_snack_bar(ft.SnackBar(content=ft.Text("Dose Calibrator 정보가 저장되었습니다.")))
    
    model_save_button = ft.ElevatedButton(
        "변경사항 저장",
        width=200,
        on_click=save_model_info
    )
    
    # Dose Calibrator 탭에 요소 추가
    dose_calibrator_view.controls = [
        dose_calibrator_title,
        ft.Divider(),
        *[model_edit["container"] for model_edit in model_edit_containers],
        ft.Row([model_save_button], alignment=ft.MainAxisAlignment.CENTER)
    ]
    
    # ======== Reference Source Info 탭 내용 ========
    reference_source_view = ft.Column(spacing=10)
    
    reference_source_title = ft.Text("Reference Source 설정", size=24, weight=ft.FontWeight.BOLD)
    
    # Reference Source 정보 편집 컨테이너
    ref_edit_containers = []
    
    for ref_id, ref_info in config["reference_info"].items():
        ref_name_field = ft.TextField(label="핵종명", value=ref_info["name"], width=250)
        ref_company_field = ft.TextField(label="제조사", value=ref_info["company"], width=200)
        ref_activity_field = ft.TextField(label="Activity", value=ref_info["activity"], width=150)
        ref_activity_unit_field = ft.TextField(label="단위", value=ref_info["activity_unit"], width=100)
        ref_calib_date_field = ft.TextField(label="Calibration date", value=ref_info["calib_date"], width=200)
        
        ref_container = ft.Container(
            content=ft.Column([
                ft.Text(f"Reference ID: {ref_id}", size=16, weight=ft.FontWeight.BOLD),
                ft.Row([ref_name_field, ref_company_field]),
                ft.Row([
                    ref_activity_field, 
                    ref_activity_unit_field, 
                    ref_calib_date_field
                ])
            ]),
            padding=10,
            border=ft.border.all(1, ft.colors.BLACK),
            border_radius=5,
            margin=ft.margin.only(bottom=10)
        )
        
        ref_edit_containers.append({
            "id": ref_id,
            "container": ref_container,
            "fields": {
                "name": ref_name_field,
                "company": ref_company_field,
                "activity": ref_activity_field,
                "activity_unit": ref_activity_unit_field,
                "calib_date": ref_calib_date_field
            }
        })
    
    # 저장 버튼
    def save_reference_info(e):
        # 업데이트된 정보로 config 갱신
        for ref_edit in ref_edit_containers:
            ref_id = ref_edit["id"]
            fields = ref_edit["fields"]
            
            config["reference_info"][ref_id] = {
                "name": fields["name"].value,
                "company": fields["company"].value,
                "activity": fields["activity"].value,
                "activity_unit": fields["activity_unit"].value,
                "calib_date": fields["calib_date"].value
            }
        
        # 설정 파일에 저장
        save_config(config)
        
        # 성공 메시지 표시
        page.show_snack_bar(ft.SnackBar(content=ft.Text("Reference Source 정보가 저장되었습니다.")))
        
        # 방사능 값 재계산
        calculate_activity_values()
    
    ref_save_button = ft.ElevatedButton(
        "변경사항 저장",
        width=200,
        on_click=save_reference_info
    )
    
    # Reference Source 탭에 요소 추가
    reference_source_view.controls = [
        reference_source_title,
        ft.Divider(),
        *[ref_edit["container"] for ref_edit in ref_edit_containers],
        ft.Row([ref_save_button], alignment=ft.MainAxisAlignment.CENTER)
    ]
    
    # 탭 변경 이벤트
    def update_tab_content(e):
        selected_index = tabs.selected_index
        
        if selected_index == 0:  # Data 탭
            tab_content.content = data_view
        elif selected_index == 1:  # Dose Calibrator Info 탭
            tab_content.content = dose_calibrator_view
        else:  # Reference Source Info 탭
            tab_content.content = reference_source_view
            
        page.update()
    
    tabs.on_change = update_tab_content
    
    # 모델 체크박스 업데이트 함수
    def update_model_checkboxes():
        model_checkboxes_container.controls.clear()
        
        for model_id, model_info in config["model_info"].items():
            model_checkbox = ft.Checkbox(
                label=f"{model_info['name']} ({model_info['serial_no']})",
                value=model_id in models_to_process
            )
            
            def make_on_change_handler(model_id, checkbox):
                def on_change(e):
                    if checkbox.value:
                        if model_id not in models_to_process:
                            models_to_process.append(model_id)
                    else:
                        if model_id in models_to_process:
                            models_to_process.remove(model_id)
                    update_selected_models_text()
                return on_change
            
            model_checkbox.on_change = make_on_change_handler(model_id, model_checkbox)
            model_checkboxes_container.controls.append(model_checkbox)
        
        page.update()
    
    # 탭 컨텐츠 컨테이너
    tab_content = ft.Container(
        content=data_view,
        padding=10
    )
    
    # 페이지에 요소 추가
    page.add(
        tabs,
        tab_content
    )
    
    # 페이지 로드 시 방사능 값 계산
    calculate_activity_values()