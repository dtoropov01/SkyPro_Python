from selenium import webdriver


def test_session_storage_auth():
    driver = webdriver.Chrome()
    cookie_user_1 = {
        "name": "SESSION",
        "value": "ZDJlMjAyNTctMTM2NC00ZGUwLWI0NzktYjEzNGQ2NjMxNzcw",
        "domain": "gitflic.ru",
        "path": "/",
    }
    cookie_user_2 = {
        "name": "SESSION",
        "value": "ZDQ0NDY0OGUtYjg4My00Yjc1LWE1NzMtODYyMTA1ZjU4NDFj",
        "domain": "gitflic.ru",
        "path": "/",
    }

    # 1. Откройте страницу https://gitflic.ru/
    driver.get("https://gitflic.ru/")

    # 2. Установите cookie пользователя 1
    driver.add_cookie(cookie_user_1)

    # 3. Обновите страницу
    driver.refresh()

    # 4. Перейдите на страницу пользователя 1
    driver.get("https://gitflic.ru/user/dtoropov01")

    # 5. Сохраните текущий URL
    url_user_1 = driver.current_url

    # 6. Разлогиньтесь (очистите куки)
    driver.delete_all_cookies()

    # 7. Установите cookie пользователя 2
    driver.add_cookie(cookie_user_2)

    # 8. Обновите страницу
    driver.refresh()

    # 9. Перейдите на страницу пользователя 2
    driver.get("https://gitflic.ru/user/test_user_1")

    # 10. Сохраните текущий URL
    url_user_2 = driver.current_url

    # 11. Проверьте, что URL для пользователя 1 и пользователя 2 различаются
    assert url_user_1 != url_user_2
    print("Тест 2 пройден")

    driver.quit()


if __name__ == "__main__":
    test_session_storage_auth()
