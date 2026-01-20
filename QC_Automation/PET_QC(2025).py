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

def main(page: ft.Page):
    page.title = "PET QC 자동화 매크로"
    page.window_width = 800
    page.window_height = 900
    page.padding = 20
    page.scroll = "auto"
    
    # 제목
    title = ft.Text("점검 결과 입력", size=24, weight=ft.FontWeight.BOLD)
    
    # ========== Dose calibrator Info 섹션 ==========
    dose_calibrator_title = ft.Text("Dose calibrator Info.", size=18, weight=ft.FontWeight.BOLD)
    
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
    current_year = datetime.datetime.now().year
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
        value=f"{datetime.datetime.now().month:02d}"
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
    
    # 모델 선택 및 정보
    model_dd = ft.Dropdown(
        label="Model",
        width=350,
        options=[
            ft.dropdown.Option("107", "CRC-25 PET (270216)"),
            ft.dropdown.Option("99", "CRC-25 R (250862)"),
            ft.dropdown.Option("105", "CRC-55t (531371H)"),
            ft.dropdown.Option("106", "CRC-Ultra (410053)")
        ],
        value="107"
    )
    
    # 모델 정보 표시
    company_text = ft.Text("제조사: Capintec", width=200)
    serial_text = ft.Text("Serial No: 270216", width=200)
    install_loc_text = ft.Text("설치장소: PET-CT 주사실", width=200)
    install_date_text = ft.Text("설치일자: 2023-11-06", width=200)
    
    # 모델 정보 업데이트 함수
    def update_model_info(e):
        model_value = model_dd.value
        if model_value == "107":
            company_text.value = "제조사: Capintec"
            serial_text.value = "Serial No: 270216"
            install_loc_text.value = "설치장소: PET-CT 주사실"
            install_date_text.value = "설치일자: 2023-11-06"
        elif model_value == "99":
            company_text.value = "제조사: Capintec"
            serial_text.value = "Serial No: 250862"
            install_loc_text.value = "설치장소: ..."
            install_date_text.value = "설치일자: ..."
        elif model_value == "105":
            company_text.value = "제조사: Capintec"
            serial_text.value = "Serial No: 531371H"
            install_loc_text.value = "설치장소: ..."
            install_date_text.value = "설치일자: ..."
        elif model_value == "106":
            company_text.value = "제조사: Capintec"
            serial_text.value = "Serial No: 410053"
            install_loc_text.value = "설치장소: ..."
            install_date_text.value = "설치일자: ..."
        page.update()
    
    model_dd.on_change = update_model_info
    
    # 모델 정보 레이아웃
    model_info_row1 = ft.Row([
        ft.Container(ft.Text("Model", width=150), padding=5),
        model_dd,
        company_text
    ])
    
    model_info_row2 = ft.Row([
        ft.Container(ft.Text("", width=150), padding=5),
        serial_text,
        install_loc_text
    ])
    
    model_info_row3 = ft.Row([
        ft.Container(ft.Text("", width=150), padding=5),
        install_date_text,
        ft.Text("담당자: ", width=200)
    ])
    
    model_info_row4 = ft.Row([
        ft.Container(ft.Text("", width=150), padding=5),
        ft.Text("관리자 1: ", width=200),
        ft.Text("관리자 2: ", width=200)
    ])
    
    # 도스 칼리브레이터 정보 전체 컨테이너
    dose_calibrator_container = ft.Container(
        content=ft.Column([
            category_container,
            ft.Divider(height=10, color=ft.colors.TRANSPARENT),
            model_info_row1,
            model_info_row2,
            model_info_row3,
            model_info_row4
        ]),
        padding=10,
        bgcolor=ft.colors.WHITE
    )
    
    # ========== Reference Source Info 섹션 ==========
    ref_source_title = ft.Text("Reference Source Info.", size=18, weight=ft.FontWeight.BOLD)
    
    # Reference Source 정보
    ref_source_dd = ft.Dropdown(
        label="핵종",
        width=350,
        options=[
            ft.dropdown.Option("77", "Ba-133 (2009-07-01)"),
            ft.dropdown.Option("76", "Cs-137 (2009-07-01)")
        ],
        value="76"  # Cs-137을 기본값으로 설정
    )
    
    # Reference 정보 표시
    ref_company_text = ft.Text("제조사: ", width=200)
    ref_activity_text = ft.Text("Activity: ", width=200)
    ref_calib_date_text = ft.Text("Calibration date: ", width=200)
    
    # Reference 정보 업데이트 함수
    def update_ref_info(e):
        ref_value = ref_source_dd.value
        if ref_value == "76":  # Cs-137
            ref_company_text.value = "제조사: ..."
            ref_activity_text.value = "Activity: ... μCi"
            ref_calib_date_text.value = "Calibration date: 2009-07-01"
        elif ref_value == "77":  # Ba-133
            ref_company_text.value = "제조사: ..."
            ref_activity_text.value = "Activity: ... μCi"
            ref_calib_date_text.value = "Calibration date: 2009-07-01"
        page.update()
    
    ref_source_dd.on_change = update_ref_info
    
    # Reference 정보 레이아웃
    ref_info_row1 = ft.Row([
        ft.Container(ft.Text("핵종", width=150), padding=5),
        ref_source_dd,
        ref_company_text
    ])
    
    ref_info_row2 = ft.Row([
        ft.Container(ft.Text("", width=150), padding=5),
        ref_activity_text,
        ref_calib_date_text
    ])
    
    # Reference Source 정보 전체 컨테이너
    ref_source_container = ft.Container(
        content=ft.Column([
            ref_info_row1,
            ref_info_row2
        ]),
        padding=10,
        bgcolor=ft.colors.WHITE
    )
    
    # ========== Result Data 섹션 ==========
    result_data_title = ft.Text("Result Data.", size=18, weight=ft.FontWeight.BOLD)
    
    # 측정일자, 측정시간
    current_date = datetime.datetime.now().strftime("%Y-%m-%d")
    res_checkdate = ft.TextField(
        label="측정일자",
        width=200,
        value=current_date,
        read_only=True
    )
    
    # 시간 선택
    hour_dd = ft.Dropdown(
        width=80,
        options=[
            ft.dropdown.Option(f"{hour:02d}", f"{hour:02d}") 
            for hour in range(24)
        ],
        value=f"{datetime.datetime.now().hour:02d}"
    )
    
    minute_dd = ft.Dropdown(
        width=80,
        options=[
            ft.dropdown.Option(f"{minute:02d}", f"{minute:02d}") 
            for minute in range(60)
        ],
        value=f"{datetime.datetime.now().minute:02d}"
    )
    
    # 측정일자, 측정시간 레이아웃
    measure_date_row = ft.Row([
        ft.Container(ft.Text("측정일자", width=150), padding=5),
        res_checkdate,
        ft.Container(ft.Text("측정시간", width=100), padding=5),
        hour_dd,
        ft.Text(":", size=16),
        minute_dd
    ])
    
    # 배후방사능(BKG)
    bkg_field = ft.TextField(
        label="배후방사능(BKG)",
        width=150,
        value="0.00"
    )
    
    bkg_row = ft.Row([
        ft.Container(ft.Text("배후방사능(BKG)", width=150), padding=5),
        bkg_field,
        ft.Text("μCi", size=16)
    ])
    
    # 핵종 1
    nuclide1_dd = ft.Dropdown(
        width=150,
        options=[
            ft.dropdown.Option("", "- Select -"),
            ft.dropdown.Option("12", "Ba-133"),
            ft.dropdown.Option("11", "Cs-137")
        ]
    )
    
    measured_act1 = ft.TextField(
        label="Measured Act.",
        width=150,
        value=""
    )
    
    calculated_act1 = ft.Text("Calculated act.: ", size=16)
    
    nuclide1_row = ft.Row([
        ft.Container(ft.Text("핵종 1", width=150), padding=5),
        nuclide1_dd,
        ft.Container(ft.Text("Measured Act.:", width=120), padding=5),
        measured_act1,
        ft.Text("μCi", size=16),
        calculated_act1
    ])
    
    # Result Data 전체 컨테이너
    result_data_container = ft.Container(
        content=ft.Column([
            measure_date_row,
            bkg_row,
            nuclide1_row
        ]),
        padding=10,
        bgcolor=ft.colors.WHITE
    )
    
    # 허용 범위 안내
    note = ft.Text("※ 허용 범위: ± 0 ~ 5 % : 계속 사용 가능, ± 5 ~ 10 % : 보정 값 적용 후 사용 가능, ± 10 % 이상 : 사용 중지 후 수리 및 교정 후 사용 가능", 
                  size=14, color=ft.colors.GREY_700)
    
    # 시행 버튼
    status_text = ft.Text("", color=ft.colors.GREEN_700, size=14)
    
    async def run_macro(e):
        status_text.value = "자동화 매크로 실행 중..."
        page.update()
        
        try:
            # 측정일자에서 날짜 추출
            check_date = res_checkdate.value.split("-")
            year = check_date[0]
            month = check_date[1]
            day = check_date[2]
            
            # 매크로 실행 함수 호출
            result = await page.run_async(execute_macro, 
                model_dd.value,
                year_dd.value,
                month_dd.value,
                day,
                hour_dd.value,
                minute_dd.value,
                category_radio.value,
                ref_source_dd.value,
                bkg_field.value,
                nuclide1_dd.value,
                measured_act1.value
            )
            
            if result:
                status_text.value = "작업이 성공적으로 완료되었습니다!"
                status_text.color = ft.colors.GREEN_700
            else:
                status_text.value = "작업 중 오류가 발생했습니다."
                status_text.color = ft.colors.RED_700
        except Exception as e:
            status_text.value = f"오류 발생: {str(e)}"
            status_text.color = ft.colors.RED_700
        
        page.update()
    
    submit_button = ft.ElevatedButton(
        "저장",
        width=100,
        bgcolor=ft.colors.BLUE,
        color=ft.colors.WHITE,
        on_click=run_macro
    )
    
    button_container = ft.Container(
        content=ft.Row([submit_button], alignment=ft.MainAxisAlignment.CENTER),
        padding=10
    )
    
    # 화면 구성
    page.add(
        title,
        ft.Divider(),
        dose_calibrator_title,
        dose_calibrator_container,
        ft.Divider(height=20, color=ft.colors.TRANSPARENT),
        ref_source_title,
        ref_source_container,
        ft.Divider(height=20, color=ft.colors.TRANSPARENT),
        result_data_title,
        result_data_container,
        note,
        button_container,
        status_text
    )
    
    # 페이지 로드 시 기본값 설정된 정보 업데이트
    update_model_info(None)
    update_ref_info(None)

def execute_macro(model_sid, year, month, day, hour, minute, category, ref_source, bkg, nuclide1, measured_act1):
    """실제 매크로를 실행하는 함수"""
    try:
        # 웹 드라이버 설정
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        wait = WebDriverWait(driver, 10)
        
        # 로그인 진행
        login_url = "http://dose.ksnmt.or.kr/index.php"
        driver.get(login_url)
        
        # 로그인 정보
        username = "d031_adm"
        password = "qd031"
        
        # ID와 비밀번호 입력
        driver.find_element(By.ID, "id").send_keys(username)
        driver.find_element(By.ID, "passwd").send_keys(password)
        
        # 로그인 버튼 클릭
        driver.find_element(By.XPATH, "//button[contains(text(), '로그인')]").click()
        
        # 폼 페이지로 이동
        form_url = "http://dose.ksnmt.or.kr/regist/postform.php"
        driver.get(form_url)
        
        # 카테고리 선택
        category_radio = driver.find_element(By.ID, f"category{category}")
        category_radio.click()
        
        # 년도 선택
        year_select = Select(driver.find_element(By.ID, "yearv"))
        year_select.select_by_value(year)
        
        # 월 선택
        month_select = Select(driver.find_element(By.ID, "monthv"))
        month_select.select_by_value(month)
        
        # 모델 선택
        model_select = Select(driver.find_element(By.ID, "model_sid"))
        model_select.select_by_value(model_sid)
        
        # Reference Source 정보 입력 (핵종 선택)
        if ref_source:
            ref_source_select = Select(driver.find_element(By.ID, "ref1_nuclide_sid"))
            ref_source_select.select_by_value(ref_source)
        
        # 측정일자 입력
        res_checkdate = driver.find_element(By.ID, "res_checkdate")
        
        # 달력 아이콘 클릭
        datepicker_trigger = driver.find_element(By.CLASS_NAME, "ui-datepicker-trigger")
        datepicker_trigger.click()
        
        time.sleep(1)  # 달력이 나타날 시간 대기
        
        try:
            # 연도 및 월 설정 (필요시)
            # 현재 날짜 클릭 (달력에서 선택)
            formatted_day = str(int(day))  # 앞의 0 제거
            date_xpath = f"//a[text()='{formatted_day}']"
            day_element = wait.until(EC.element_to_be_clickable((By.XPATH, date_xpath)))
            day_element.click()
        except:
            # JavaScript로 직접 값 설정 (백업 방법)
            formatted_date = f"{year}-{month}-{day}"
            driver.execute_script(f"document.getElementById('res_checkdate').value = '{formatted_date}';")
        
        # 시간 선택
        hour_select = Select(driver.find_element(By.ID, "hourv"))
        hour_select.select_by_value(hour)
        
        minute_select = Select(driver.find_element(By.ID, "minutev"))
        minute_select.select_by_value(minute)
        
        # 배후방사능(BKG) 입력
        bkg_field = driver.find_element(By.ID, "res_bkg")
        bkg_field.clear()
        bkg_field.send_keys(bkg)
        
        # 핵종 1 선택 및 값 입력
        if nuclide1:
            nuclide1_select = Select(driver.find_element(By.ID, "res_nuclide1_sid"))
            nuclide1_select.select_by_value(nuclide1)
            
            if measured_act1:
                measured_act1_field = driver.find_element(By.ID, "res_measured_act1")
                measured_act1_field.clear()
                measured_act1_field.send_keys(measured_act1)
                
                # Deviation 선택 (핵종 1 기준)
                deviation_select = Select(driver.find_element(By.ID, "res_deviation_sel"))
                deviation_select.select_by_value("1")
        
        # 저장 버튼 클릭 (실제 작동시에는 주석 해제)
        # submit_button = driver.find_element(By.XPATH, "//input[@type='submit' and @value='저장']")
        # submit_button.click()
        
        # 확인을 위한 대기 시간
        time.sleep(3)
        
        # 스크린샷 저장
        driver.save_screenshot(f"pet_qc_{model_sid}_{year}_{month}_{day}.png")
        
        # 브라우저 종료
        driver.quit()
        
        return True
    except Exception as e:
        print(f"오류 발생: {e}")
        try:
            driver.quit()
        except:
            pass
        return False

# 앱 실행
ft.app(target=main)