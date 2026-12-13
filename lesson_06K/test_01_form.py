from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_form():
    driver = webdriver.Edge()
    wait = WebDriverWait(driver, 10)

    driver.get("https://bonigarcia.dev/selenium-webdriver-java/data-types.html")

    fields = {
        "first-name": "Иван",
        "last-name": "Петров",
        "address": "Ленина, 55-3",
        "e-mail": "test@skypro.com",
        "phone": "+7985899998787",
        "city": "Москва",
        "country": "Россия",
        "job-position": "QA",
        "company": "SkyPro",
    }

    for name, value in fields.items():
        element = wait.until(EC.presence_of_element_located((By.NAME, name)))
        element.clear()
        element.send_keys(value)

    zip_input = wait.until(EC.presence_of_element_located((By.NAME, "zip-code")))
    zip_input.clear()

    submit = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))
    )
    submit.click()

    zip_field = wait.until(
        EC.presence_of_element_located((By.ID, "zip-code"))
    )
    zip_class = zip_field.get_attribute("class")
    assert "alert-danger" in zip_class, f"Zip-code не красный: {zip_class}"

    green_ids = [
        "first-name",
        "last-name",
        "address",
        "e-mail",
        "phone",
        "city",
        "country",
        "job-position",
        "company",
    ]
    for field_id in green_ids:
        element = wait.until(EC.presence_of_element_located((By.ID, field_id)))
        cls = element.get_attribute("class")
        assert "alert-success" in cls, f"Поле {field_id} не зелёное: {cls}"
    driver.quit()
    print("ТЕСТ ПРОЙДЕН")


if __name__ == "__main__":
    test_form()
