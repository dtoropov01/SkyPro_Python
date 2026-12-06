from selenium import webdriver
from selenium.webdriver.common.by import By
import time


def test_navigation():
    driver = webdriver.Chrome()
    base_url = "https://httpbin.qa-territory.online"
    driver.get(base_url)

    driver.find_element(By.LINK_TEXT, "HTML Form").click()
    url_Pass = "/forms/post" in driver.current_url

    driver.back()
    back_Pass = driver.current_url.rstrip("/") == base_url

    if url_Pass and back_Pass:
        print("Тест 1: Пройден")
    else:
        print(f"Тест 1: Провален (url_Pass={url_Pass}, back_Pass={back_Pass})")
    time.sleep(5)
    driver.quit()


if __name__ == "__main__":
    test_navigation()
# добавил эту строчку т.к. иначе окно с бразуером не открывалось
