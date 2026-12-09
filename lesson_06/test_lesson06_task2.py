from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_session_storage_auth():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)
    driver.get("https://gitflic.ru/")
    driver.maximize_window()

    # Добавляем куки Пользователя 1
    driver.add_cookie({
    "name": "SESSION",
    "value": "YWZiMWYyNTQtNzU1Zi00MDU0LTg3ZWItNjVjOWEyODQyOTVi",
    "domain": "gitflic.ru"
    })
    driver.add_cookie({
    "name": "cookiesAccepted",
    "value": "True",
    "domain": "gitflic.ru"
    })

    # Обновляем страницу
    driver.refresh()
    driver.get("https://gitflic.ru/project?sort=updated_at&direction=ASC")

    # Переходим на страницу пользователя 1
    profile_link = wait.until(EC.element_to_be_clickable
                                ((By.CLASS_NAME, "profile-page__profile-name")))
    profile_link.click()

    # Получаем URL профиля пользователя
    User1_profile_URL = driver.current_url

    # Чистим куки
    driver.delete_all_cookies()

    # Добавляем куки Пользователя 2
    driver.add_cookie({
        "name": "SESSION",
        "value": "ZmI2YjQ1ZGMtMjE4Mi00MWQ4LWE3ZjktY2JlMWE1ZDdhMzhk",
        "domain": "gitflic.ru"
        })
    driver.add_cookie({
        "name": "cookiesAccepted",
        "value": "True",
        "domain": "gitflic.ru"
        })

    # Обновляем страницу
    driver.refresh()
    driver.get("https://gitflic.ru/project?sort=updated_at&direction=ASC")

    # Переходим на страницу пользователя 2
    profile_link = wait.until(EC.element_to_be_clickable
                                ((By.CLASS_NAME, "profile-page__profile-name")))
    profile_link.click()
    
    # Получаем URL профиля пользователя
    User2_profile_URL = driver.current_url

    # Сравниваем URL профилей Пользователя 1 и Пользователя 2
    assert User1_profile_URL != User2_profile_URL, "URL профилей пользователей совпадают"

    driver.quit()
    