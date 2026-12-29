# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
#
# class LoginPage:
#     # Локаторы элементов
#     LOGIN_LINK = (By.XPATH, "//a[contains(text(), 'Log in') or contains(text(), 'Sign in')]")
#     EMAIL_INPUT = (By.XPATH, "//input[@id='email' or @name='email' or @type='email']")
#     PASSWORD_INPUT = (By.XPATH, "//input[@id='password' or @name='password' or @type='password']")
#     SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit']")
#     OK_BUTTON = (By.XPATH, "//button[translate(normalize-space(.), 'OK', 'ok')='ok'] | "
#                            "//div[translate(normalize-space(.), 'OK', 'ok')='ok']")
#     SIGN_OUT_BUTTON = (By.XPATH, "//*[self::a or self::button or self::span or self::li][contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'sign out') or contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'logout') or contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'log out')]")
#
#     def __init__(self, driver):
#         self.driver = driver
#         self.wait = WebDriverWait(driver, 10)
#
#     def open_login_form(self):
#         self.wait.until(EC.element_to_be_clickable(self.LOGIN_LINK)).click()
#
#     def enter_email(self, email):
#         email_field = self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))
#         email_field.clear()
#         email_field.send_keys(email)
#
#     def enter_password(self, password):
#         password_field = self.wait.until(EC.visibility_of_element_located(self.PASSWORD_INPUT))
#         password_field.clear()
#         password_field.send_keys(password)
#
#     def click_submit(self):
#         self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BUTTON)).click()
#
#     def confirm_popup(self):
#         self.wait.until(EC.element_to_be_clickable(self.OK_BUTTON)).click()
#
#     def login(self, email, password):
#         self.open_login_form()
#         self.enter_email(email)
#         self.enter_password(password)
#         self.click_submit()
#         self.confirm_popup()
#
#     def is_sign_out_displayed(self):
#         sign_out_btn = self.wait.until(EC.visibility_of_element_located(self.SIGN_OUT_BUTTON))
#         return sign_out_btn.is_displayed()
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    LOGIN_LINK = (By.XPATH, "//a[contains(text(), 'Log in') or contains(text(), 'Sign in')]")
    EMAIL_INPUT = (By.XPATH, "//input[@id='email' or @name='email' or @type='email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@id='password' or @name='password' or @type='password']")
    SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit']")

    def open_login_form(self):
        self.click(self.LOGIN_LINK)

    def enter_email(self, email):
        self.fill(self.EMAIL_INPUT, email)

    def enter_password(self, password):
        self.fill(self.PASSWORD_INPUT, password)

    def click_submit(self):
        self.click(self.SUBMIT_BUTTON)

    def login(self, email, password):
        self.open_login_form()
        self.enter_email(email)
        self.enter_password(password)
        self.click_submit()
        self.confirm_popup()