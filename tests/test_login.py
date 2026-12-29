from pages.login_page import LoginPage


def test_positive_login(driver, test_user):
    login_page = LoginPage(driver)
    login_page.login(test_user.email, test_user.password)

    assert login_page.is_sign_out_displayed(), "Кнопка Sign out не отображается после авторизации"