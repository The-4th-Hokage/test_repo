from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_form_edge():
    driver = webdriver.Edge()
    wait = WebDriverWait(driver, 10)
    url = "https://bonigarcia.dev/selenium-webdriver-java/data-types.html"
    driver.get(url)
    driver.maximize_window()

    # Заполняем поле Fist name
    First_name = wait.until(EC.element_to_be_clickable
                            ((By.CSS_SELECTOR, "[name='first-name']")))
    First_name.send_keys("Иван")

    # Заполняем поле Last name
    Last_name = wait.until(EC.element_to_be_clickable
                           ((By.CSS_SELECTOR, "[name='last-name']")))
    Last_name.send_keys("Петров")

    # Заполняем поле Address
    Address = wait.until(EC.element_to_be_clickable
                         ((By.CSS_SELECTOR, "[name='address']")))
    Address.send_keys("Ленина, 55-3")

    # Заполняем поле Email
    Email = wait.until(EC.element_to_be_clickable
                       ((By.CSS_SELECTOR, "[name='e-mail']")))
    Email.send_keys("test@skypro.com")

    # Заполняем поле Phone number
    Phone_number = wait.until(EC.element_to_be_clickable
                              ((By.CSS_SELECTOR, "[name='phone']")))
    Phone_number.send_keys("+7985899998787")

    # Заполняем поле City
    City = wait.until(EC.element_to_be_clickable
                      ((By.CSS_SELECTOR, "[name='city']")))
    City.send_keys("Москва")

    # Заполняем Country
    Country = wait.until(EC.element_to_be_clickable
                         ((By.CSS_SELECTOR, "[name='country']")))
    Country.send_keys("Россия")

    # Заполняем Job position
    Job_position = wait.until(EC.element_to_be_clickable
                              ((By.CSS_SELECTOR, "[name='job-position']")))
    Job_position.send_keys("QA")

    # Заполняем поле Company
    Company = wait.until(EC.element_to_be_clickable
                         ((By.CSS_SELECTOR, "[name='company']")))
    Company.send_keys("SkyPro")

    # Нажимаем кнопку Submit
    Submit_btn = wait.until(EC.element_to_be_clickable
                            ((By.CLASS_NAME, "btn-outline-primary")))
    Submit_btn.click()

    # Проверяем что заполненные поля подсвечены зеленым цветом
    First_name_actual_class = wait.until(EC.visibility_of_element_located
                                         ((By.ID, "first-name"))
                                         ).get_attribute("class")
    assert "alert-success" in First_name_actual_class, print(
        "Поле НЕ подсвечено зеленым")

    Last_name_actual_class = wait.until(EC.visibility_of_element_located
                                        ((By.ID, "last-name"))
                                        ).get_attribute("class")
    assert "alert-success" in Last_name_actual_class, print(
        "Поле НЕ подсвечено зеленым")

    Address_actual_class = wait.until(EC.visibility_of_element_located
                                      ((By.ID, "address"))
                                      ).get_attribute("class")
    assert "alert-success" in Address_actual_class, print(
        "Поле НЕ подсвечено зеленым")

    Email_actual_class = wait.until(EC.visibility_of_element_located
                                    ((By.ID, "e-mail"))
                                    ).get_attribute("class")
    assert "alert-success" in Email_actual_class, print(
        "Поле НЕ подсвечено зеленым")

    Phone_number_actual_class = wait.until(EC.visibility_of_element_located
                                           ((By.ID, "phone"))
                                           ).get_attribute("class")
    assert "alert-success" in Phone_number_actual_class, print(
        "Поле НЕ подсвечено зеленым")

    City_actual_class = wait.until(EC.visibility_of_element_located
                                   ((By.ID, "city"))
                                   ).get_attribute("class")
    assert "alert-success" in City_actual_class, print(
        "Поле НЕ подсвечено зеленым")

    Country_actual_class = wait.until(EC.visibility_of_element_located
                                      ((By.ID, "country"))
                                      ).get_attribute("class")
    assert "alert-success" in Country_actual_class, print(
        "Поле НЕ подсвечено зеленым")

    Job_position_actual_class = wait.until(EC.visibility_of_element_located
                                           ((By.ID, "job-position"))
                                           ).get_attribute("class")
    assert "alert-success" in Job_position_actual_class, print(
        "Поле НЕ подсвечено зеленым")

    Company_actual_class = wait.until(EC.visibility_of_element_located
                                      ((By.ID, "company"))
                                      ).get_attribute("class")
    assert "alert-success" in Company_actual_class, print(
        "Поле НЕ подсвечено зеленым")

    # Проверяем что НЕзаполненные поля подсвечены красным
    Zip_code = wait.until(EC.visibility_of_element_located
                          ((By.ID, "zip-code"))).get_attribute("class")
    assert "alert-danger" in Zip_code, print(
        "Поле НЕ подсвечено красным")

    driver.quit()
