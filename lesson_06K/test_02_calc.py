from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_calc():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 60)

    driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")

    delay_input = wait.until(EC.presence_of_element_located((By.ID, "delay")))
    delay_input.clear()
    delay_input.send_keys("45")

    for key in ["7", "+", "8", "="]:
        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, f"//span[text()='{key}']")
            )
        ).click()

    result = wait.until(
        EC.text_to_be_present_in_element((By.CSS_SELECTOR, ".screen"), "15")
    )
    assert result, "За 45 секунд результат не появился"

    driver.quit()
    print("ТЕСТ ПРОЙДЕН")


if __name__ == "__main__":
    test_calc()
