from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

url = "https://www.saucedemo.com/"
userName = "error_user"
password = "secret_sauce"

 #FUNCION: instalar el driver y que me permita abrir el navegador e inicializar la sesión con Selenium
def get_driver():
    #options = Options()
    #options.add_argument("--star-maximized")
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)

    driver.implicitly_wait(10)
    return driver

 #FUNCION: luego de obtener el driver, lo utiliza en la función de login 
def login_saucedemo(driver):
    driver.get(url)
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.NAME,"user-name"))
    ).send_keys(userName)
    driver.find_element(By.NAME,"password").send_keys(password)
    driver.find_element(By.ID,"login-button").click()
    

 