# from selenium.webdriver.common.by import By
# from pages.base_page import BasePage
#
#
# class RegistrationPage(BasePage):
#     SIGN_UP_LINK = (By.XPATH, "//a[contains(., 'Sign up')]")
#     FIRST_NAME_INPUT = (By.ID, "name")
#     LAST_NAME_INPUT = (By.ID, "lastName")
#     EMAIL_INPUT = (By.ID, "email")
#     PASSWORD_INPUT = (By.ID, "password")
#     TERMS_CHECKBOX = (By.CSS_SELECTOR, "label[for='terms-of-use'], input#terms-of-use")
#     SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit']")
#
#     def open_registration_form(self):
#         self.click(self.SIGN_UP_LINK)
#
#     def fill_first_name(self, first_name):
#         self.fill(self.FIRST_NAME_INPUT, first_name)
#
#     def fill_last_name(self, last_name):
#         self.fill(self.LAST_NAME_INPUT, last_name)
#
#     def fill_email(self, email):
#         self.fill(self.EMAIL_INPUT, email)
#
#     def fill_password(self, password):
#         self.fill(self.PASSWORD_INPUT, password)
#
#     def accept_terms(self):
#         checkbox = self.driver.find_element(*self.TERMS_CHECKBOX)
#         self.driver.execute_script("arguments[0].click();", checkbox)
#
#     def submit_registration(self):
#         self.click(self.SUBMIT_BUTTON)
#
#     def register_user(self, user):
#         self.open_registration_form()
#         self.fill_first_name(user.first_name)
#         self.fill_last_name(user.last_name)
#         self.fill_email(user.email)
#         self.fill_password(user.password)
#         self.accept_terms()
#         self.submit_registration()
#         self.confirm_popup()
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class RegistrationPage(BasePage):
    SIGN_UP_LINK = (By.XPATH, "//a[contains(., 'Sign up')]")
    FIRST_NAME_INPUT = (By.XPATH, "//input[@id='firstName' or @name='firstName' or @id='name' or @name='name']")
    LAST_NAME_INPUT = (By.XPATH, "//input[@id='lastName' or @name='lastName']")
    EMAIL_INPUT = (By.XPATH, "//input[@id='username' or @id='email' or @name='email' or @type='email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@id='password' or @name='password' or @type='password']")
    TERMS_CHECKBOX = (By.CSS_SELECTOR, "input[type='checkbox'], label[for='terms-of-use']")
    SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit']")

    def open_registration_form(self):
        self.click(self.SIGN_UP_LINK)

    def fill_first_name(self, first_name):
        self.fill(self.FIRST_NAME_INPUT, first_name)

    def fill_last_name(self, last_name):
        self.fill(self.LAST_NAME_INPUT, last_name)

    def fill_email(self, email):
        self.fill(self.EMAIL_INPUT, email)

    def fill_password(self, password):
        self.fill(self.PASSWORD_INPUT, password)

    def accept_terms(self):
        checkbox = self.driver.find_element(*self.TERMS_CHECKBOX)
        if not checkbox.is_selected():
            self.driver.execute_script("arguments[0].click();", checkbox)

    def submit_registration(self):
        self.click(self.SUBMIT_BUTTON)

    def register_user(self, user):
        self.open_registration_form()
        self.fill_first_name(user.first_name)
        self.fill_last_name(user.last_name)
        self.fill_email(user.email)
        self.fill_password(user.password)
        self.accept_terms()
        self.submit_registration()
        self.confirm_popup()
