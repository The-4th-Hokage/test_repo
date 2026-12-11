from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_shop_firefox():
    driver = webdriver.Firefox()
    wait = WebDriverWait(driver, 10)
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()

    # Авторизуемся как пользователь standard_user
    login_input = wait.until(EC.element_to_be_clickable
                             ((By.ID, "user-name")))
    login_input.send_keys("standard_user")
    password_input = wait.until(EC.element_to_be_clickable
                                ((By.ID, "password")))
    password_input.send_keys("secret_sauce")
    login_btn = wait.until(EC.element_to_be_clickable
                           ((By.ID, "login-button")))
    login_btn.click()

    # Добавляем в корзину товарты Sauce Labs Backpack,
    # Sauce Labs Bolt T-Shirt, Sauce Labs Onesie.
    Add_backpack = wait.until(EC.element_to_be_clickable
                              ((By.ID, "add-to-cart-sauce-labs-backpack")))
    Add_backpack.click()
    Add_t_short = wait.until(EC.element_to_be_clickable
                             ((By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")))
    Add_t_short.click()
    Add_onesie = wait.until(EC.element_to_be_clickable
                            ((By.ID, "add-to-cart-sauce-labs-onesie")))
    Add_onesie.click()

    # Переходим в корзину
    Shopping_cart_btn = wait.until(EC.element_to_be_clickable
                                   ((By.CLASS_NAME, "shopping_cart_link")))
    Shopping_cart_btn.click()

    # Нажимаем Checkout
    Checkout_btn = wait.until(EC.element_to_be_clickable
                              ((By.ID, "checkout")))
    Checkout_btn.click()

    # Заолняем форму данными
    First_name = wait.until(EC.element_to_be_clickable
                            ((By.ID, "first-name")))
    First_name.send_keys("Name")
    Last_name = wait.until(EC.element_to_be_clickable
                           ((By.ID, "last-name")))
    Last_name.send_keys("Surname")
    Zip_code = wait.until(EC.element_to_be_clickable
                          ((By.ID, "postal-code")))
    Zip_code.send_keys("101891")

    # Нажимаем кнопку Continue
    Continue_btn = wait.until(EC.element_to_be_clickable
                              ((By.ID, "continue")))
    Continue_btn.click()

    # Читаем итоговую стоимость
    Total = wait.until(EC.visibility_of_element_located
                       ((By.CLASS_NAME, "summary_total_label"))).text

    # Закрываем браузер
    driver.quit()

    assert Total == "Total: $58.29", f"Итогвая сумма = {Total}"
