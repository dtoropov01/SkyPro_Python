from selenium import webdriver
from selenium.webdriver.common.by import By
import time


def test_elements():
    driver = webdriver.Chrome()
    driver.get("https://httpbin.qa-territory.online/links/10")

    links = driver.find_elements(By.TAG_NAME, "a")

    count_Pass = len(links) == 9
    displayed_Pass = all(link.is_displayed() for link in links)
    text_Pass = "1" in links[0].text

    if count_Pass and displayed_Pass and text_Pass:
        print("Тест 3: Пройден")
    else:
        print(f"Тест 3: Провален (count_Pass={count_Pass}, displayed_Pass={displayed_Pass}, text_Pass={text_Pass})")

    time.sleep(3)
    driver.quit()


if __name__ == "__main__":
    test_elements()
