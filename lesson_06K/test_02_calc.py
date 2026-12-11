from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_calc_chrome():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 45)
    driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")
    driver.maximize_window()

    # Вводим в поле по локатору delay значение 45
    delay = wait.until(EC.element_to_be_clickable
                       ((By.ID, "delay")))
    delay.clear()
    delay.send_keys("45")

    # Нажимаем кнопки 7 + 8 =
    btn_7_xpath = "//span[@class='btn btn-outline-primary' and text()='7']"
    btn_7 = wait.until(EC.element_to_be_clickable
                       ((By.XPATH, btn_7_xpath)))
    btn_7.click()

    plus_btn_xpath = ("//span[@class='operator btn btn-outline-success'"
                      "and text()='+']")
    plus_btn = wait.until(EC.element_to_be_clickable
                          ((By.XPATH, plus_btn_xpath)))
    plus_btn.click()

    btn_8_xpath = "/span[@class='btn btn-outline-primary' and text()='8']"
    btn_8 = wait.until(EC.element_to_be_clickable
                       ((By.XPATH, btn_8_xpath)))
    btn_8.click()

    equals_btn = wait.until(EC.element_to_be_clickable
                            ((By.CLASS_NAME, "btn-outline-warning")))
    equals_btn.click()

    # Проверяем что результат 15 появится через 45 секунд
    result_field = wait.until(EC.text_to_be_present_in_element
                              ((By.CLASS_NAME, "screen"), "15"))

    driver.quit()
