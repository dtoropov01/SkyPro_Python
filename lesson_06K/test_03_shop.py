from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_shop():
    driver = webdriver.Firefox()
    wait = WebDriverWait(driver, 10)

    driver.get("https://www.saucedemo.com/")

    wait.until(EC.presence_of_element_located((By.ID, "user-name"))).send_keys(
        "standard_user"
    )
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    items = [
        "Sauce Labs Backpack",
        "Sauce Labs Bolt T-Shirt",
        "Sauce Labs Onesie",
    ]
    for item in items:
        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, f"//div[text()='{item}']/ancestor::div[@class='inventory_item']//button")
            )
        ).click()

    wait.until(
        EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))
    ).click()

    wait.until(
        EC.element_to_be_clickable((By.ID, "checkout"))
    ).click()

    wait.until(EC.presence_of_element_located((By.ID, "first-name"))).send_keys("Питер")
    driver.find_element(By.ID, "last-name").send_keys("Паркер")
    driver.find_element(By.ID, "postal-code").send_keys("852712")

    wait.until(
        EC.element_to_be_clickable((By.ID, "continue"))
    ).click()

    total_text = wait.until(
        EC.presence_of_element_located((By.CLASS_NAME, "summary_total_label"))
    ).text

    driver.quit()

    total_value = total_text.replace("Total: ", "").strip()
    assert total_value == "$58.29", f"Итоговая сумма {total_value}, ожидаемая - $58.29"
    print("ТЕСТ ПРОЙДЕН")


if __name__ == "__main__":
    test_shop()
