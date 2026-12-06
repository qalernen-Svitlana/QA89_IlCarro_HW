from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    # Локаторы
    LOGIN_LINK = (By.XPATH, "//a[contains(text(), 'Log in')]")
    EMAIL_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit']")
    OK_BUTTON = (By.XPATH, "//button[text()='Ok']")
    LOGOUT_BUTTON = (By.XPATH, "//a[contains(text(), 'Logout') or contains(text(), 'Sign out')]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_login_form(self):
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_LINK)).click()

    def enter_email(self, email):
        email_field = self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))
        email_field.clear()
        email_field.send_keys(email)

    def enter_password(self, password):
        password_field = self.wait.until(EC.visibility_of_element_located(self.PASSWORD_INPUT))
        password_field.clear()
        password_field.send_keys(password)

    def click_submit(self):
        self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BUTTON)).click()

    def confirm_popup(self):
        self.wait.until(EC.element_to_be_clickable(self.OK_BUTTON)).click()

    def login(self, email, password):
        self.open_login_form()
        self.enter_email(email)
        self.enter_password(password)
        self.click_submit()
        self.confirm_popup()

    def is_logout_displayed(self):
        logout_btn = self.wait.until(EC.visibility_of_element_located(self.LOGOUT_BUTTON))
        return logout_btn.is_displayed()