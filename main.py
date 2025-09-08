from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

users = ["problem_user", "performance_glitch_user", "error_user", "visual_user"]

service = Service(r"C:\WebDriver\msedgedriver.exe")
driver = webdriver.Edge(service=service)

wait = WebDriverWait(driver, 10)

for user in users:
    driver.get("https://www.saucedemo.com/")

    
    username = wait.until(EC.presence_of_element_located((By.ID, "user-name")))
    username.clear()
    username.send_keys(user)

    password = driver.find_element(By.ID, "password")
    password.clear()
    password.send_keys("secret_sauce")


    login_btn = driver.find_element(By.ID, "login-button")
    login_btn.click()

    try:
   
        wait.until(EC.url_contains("inventory"))
        print(user, "успешно вошел")

        
        menu_btn = wait.until(EC.element_to_be_clickable((By.ID, "react-burger-menu-btn")))
        menu_btn.click()

     
        logout_btn = wait.until(EC.element_to_be_clickable((By.ID, "logout_sidebar_link")))
        logout_btn.click()
        print(user, "успешно вышел")

    except:
        print("Ошибка входа или выхода для", user)

driver.quit()
