from selenium import webdriver
from selenium.webdriver.common.by import By
import time


def test_text_form():
    driver = webdriver.Chrome()
    driver.get("https://httpbin.qa-territory.online/forms/post")
    start_url = driver.current_url

    driver.find_element(By.NAME, "custname").send_keys("Дмитрий")
    driver.find_element(By.XPATH, "//button[text()='Submit']").click()
    time.sleep(1)

    if driver.current_url != start_url:
        print("Тест 2: Пройден")
    else:
        print(f"Тест 2: Провален (URL не изменился: {driver.current_url})")

    time.sleep(3)
    driver.quit()


if __name__ == "__main__":
    test_text_form()
