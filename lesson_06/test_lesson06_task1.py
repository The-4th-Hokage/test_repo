from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_ajax_content():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")
    driver.maximize_window()

    # Нажимаем на кнопку Start
    start_btn = wait.until(EC.element_to_be_clickable
                           ((By.XPATH, "//button[text()='Start']")))
    start_btn.click()

    # Ждем появления текста Hello World
    text_element = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//h4[text()='Hello World!']")))

    # Делаем скрин страницы
    driver.save_screenshot("screens/screenshot.png")

    # Получаем значение текста и сравниваем с ожидаемым
    text_value = driver.execute_script("return arguments[0].textContent;", text_element)
    assert text_value == "Hello World!", f"Текст не равен ожидаемому, отображаемое значение {text_value}"

    driver.quit()
