from pages.login_page import LoginPage


def test_positive_login(driver):
    login_page = LoginPage(driver)
    # Вставьте ваш зарегистрированный email и пароль
    login_page.login("qa.lernen@gmail.com", "Test1234$")

    assert login_page.is_sign_out_displayed(), "Кнопка Sign out не отображается после авторизации"