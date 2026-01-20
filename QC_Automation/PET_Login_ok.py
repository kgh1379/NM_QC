from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# 웹 드라이버 설정
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# 로그인 페이지로 이동 (실제 URL로 변경해야 합니다)
login_url = "http://dose.ksnmt.or.kr/index.php"  # 실제 로그인 페이지 URL로 변경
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
    
    # 로그인 완료 후 잠시 대기 (페이지 로딩 시간 고려)
    time.sleep(3)
    
    # 로그인 성공 여부 확인 (로그인 후 리다이렉트되는 페이지의 특정 요소를 확인)
    # 예: 로그인 후 사용자 이름이 표시되는지 확인
    if "로그인 성공 확인을 위한 요소" in driver.page_source:
        print("로그인 성공!")
    else:
        print("로그인 실패 또는 확인 불가")
    
except Exception as e:
    print(f"오류 발생: {e}")

finally:
    # 몇 초 대기 후 브라우저 종료 (결과 확인용)
    time.sleep(3)
