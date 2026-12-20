from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalcPage:

    def __init__(self, driver):
        self.driver = driver
        self.url = "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"

    # Локаторы
    DELAY_INPUT = (By.ID, "delay")
    RESULT_SCREEN = (By.CSS_SELECTOR, "div.screen")

    def open(self):
        self.driver.get(self.url)

    def set_delay(self, seconds: str):
        delay_field = self.driver.find_element(*self.DELAY_INPUT)
        delay_field.clear()
        delay_field.send_keys(seconds)

    def click_button(self, text: str):
        locator = (By.XPATH, f"//span[text()='{text}']")
        button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(locator)
        )
        button.click()

    def get_result(self, expected_text, timeout: int = 50) -> str:
        wait = WebDriverWait(self.driver, timeout)
        wait.until(
            EC.text_to_be_present_in_element(self.RESULT_SCREEN, expected_text)
        )
        return self.driver.find_element(*self.RESULT_SCREEN).text
