from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class BasePage:
    OK_BUTTON = (
        By.XPATH,
        "//div[@role='dialog']//*[normalize-space(.)='OK' and not(*)] | "
        "//button[normalize-space(.)='OK']"
    )
    SIGN_OUT_BUTTON = (
        By.XPATH,
        "//*[self::a or self::button or self::span or self::li]"
        "[contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'sign out') "
        "or contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'logout') "
        "or contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'log out')]"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def fill(self, locator, value):
        element = self.find(locator)
        element.clear()
        element.send_keys(value)

    def confirm_popup(self):
        ok_btn = self.find(self.OK_BUTTON)
        ActionChains(self.driver).move_to_element(ok_btn).click().perform()
        try:
            WebDriverWait(self.driver, 3).until(
                EC.invisibility_of_element_located((By.CSS_SELECTOR, ".modal-overlay"))
            )
        except Exception:
            # Если первый клик только сфокусировал диалог, повторяем клик
            ok_btn.click()

    def is_sign_out_displayed(self) -> bool:
        try:
            return self.find(self.SIGN_OUT_BUTTON).is_displayed()
        except Exception:
            return False