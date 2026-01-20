from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 웹 드라이버 설정
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# 로그인 페이지로 이동
login_url = "http://dose.ksnmt.or.kr/index.php"
driver.get(login_url)

# 로그인 정보
username = "d031_adm"
password = "qd031"

try:
    # ID 입력
    id_field = driver.find_element(By.ID, "id")
    id_field.clear()
    id_field.send_keys(username)
    
    # 비밀번호 입력
    pw_field = driver.find_element(By.ID, "passwd")
    pw_field.clear()
    pw_field.send_keys(password)
    
    # 로그인 버튼 클릭
    login_button = driver.find_element(By.XPATH, "//button[contains(text(), '로그인')]")
    login_button.click()
    
    # 로그인 후 페이지 로딩을 위한 명시적 대기 설정 (최대 10초)
    wait = WebDriverWait(driver, 10)
    
    # 로그인 성공 후 URL 확인
    # 현재 URL 가져오기
    current_url = driver.current_url
    expected_url = "http://dose.ksnmt.or.kr/regist/postform.php"
    
    # URL 확인
    if current_url == expected_url:
        print(f"로그인 성공! 예상 URL로 이동됨: {current_url}")
    else:
        print(f"로그인은 성공했으나 다른 URL로 이동됨. 현재 URL: {current_url}, 예상 URL: {expected_url}")
        
        # 로그인 후 자동으로 예상 URL로 이동하지 않는 경우 수동으로 이동
        print("예상 URL로 수동 이동 시도...")
        driver.get(expected_url)
        
        # 수동 이동 후 URL 재확인
        if driver.current_url == expected_url:
            print(f"수동 이동 성공! 현재 URL: {driver.current_url}")
        else:
            print(f"수동 이동 실패. 현재 URL: {driver.current_url}")
    
    # 로그인 성공 여부를 페이지 내용으로도 확인 (예: 로그아웃 버튼 존재 여부)
    try:
        # 로그아웃 버튼이나 사용자 이름 등 로그인 성공 시 표시되는 요소 확인
        # 예시: 로그아웃 버튼 찾기
        logout_element = wait.until(EC.presence_of_element_located((By.XPATH, "//a[contains(text(), '로그아웃')]")))
        print("로그인 상태 확인됨: 로그아웃 버튼 발견")
    except Exception as e:
        print(f"로그인 상태 확인 실패: {e}")
    
except Exception as e:
    print(f"오류 발생: {e}")

finally:
    # 결과 확인을 위한 대기 시간
    time.sleep(5)
    
    # 브라우저 종료
    driver.quit()