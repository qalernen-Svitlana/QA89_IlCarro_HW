from pages.login_page import LoginPage


def test_positive_login(driver):
    login_page = LoginPage(driver)
    # Укажите данные заранее зарегистрированного тестового пользователя
    login_page.login("qa.lernen@gmail.com", "Test1234$")

    assert login_page.is_logout_displayed(), "Кнопка Sign out / Logout не отображается на странице"