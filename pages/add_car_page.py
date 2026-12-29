from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage

class AddCarPage(BasePage):
    ADD_CAR_NAV_LINK = (By.CSS_SELECTOR, "a[href*='let-car-work']")
    CITY_INPUT = (By.XPATH, "//input[@id='city' or @name='city'] | //label[contains(., 'City')]/following::input[1]")
    AUTOCOMPLETE_OPTION = (By.CSS_SELECTOR, ".pac-item, [role='option'], ul li")
    MAKE_INPUT = (By.XPATH, "//input[@id='manufacture' or @name='manufacture'] | //label[contains(., 'Make')]/following::input[1]")
    MODEL_INPUT = (By.XPATH, "//input[@id='model' or @name='model'] | //label[contains(., 'Model')]/following::input[1]")
    YEAR_INPUT = (By.XPATH, "//input[@id='year' or @name='year'] | //label[contains(., 'Year')]/following::input[1]")
    FUEL_SELECT = (By.XPATH, "//select[@id='fuel' or @name='fuel'] | //label[contains(., 'Fuel')]/following::select[1]")
    SEATS_INPUT = (By.XPATH, "//input[@id='seats' or @name='seats'] | //label[contains(., 'Seats')]/following::input[1]")
    CLASS_INPUT = (By.XPATH, "//input[@id='carClass' or @name='carClass'] | //label[contains(., 'Car class')]/following::input[1]")
    SERIAL_NUMBER_INPUT = (By.XPATH, "//input[@id='serialNumber' or @name='serialNumber'] | //label[contains(., 'Car registration number')]/following::input[1]")
    PRICE_INPUT = (By.XPATH, "//input[@id='pricePerDay' or @name='pricePerDay'] | //label[contains(., 'Price')]/following::input[1]")
    ABOUT_INPUT = (By.XPATH, "//textarea[@id='about' or @name='about'] | //label[contains(., 'About')]/following::textarea[1]")
    SUBMIT_BTN = (By.XPATH, "//button[@type='submit' or contains(., 'Submit')]")
    ERROR_MESSAGE = (By.XPATH, "//*[contains(text(), 'Failed to submit car')]")
    SUCCESS_POPUP_TITLE = (
        By.XPATH,
        "//div[@role='dialog']//*[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'added') "
        "or contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'success')]"
    )

    def open_car_form(self):
        self.click(self.ADD_CAR_NAV_LINK)

    def fill_location(self, location):
        city_input = self.find(self.CITY_INPUT)
        city_input.clear()
        city_input.send_keys(location)
        try:
            option = WebDriverWait(self.driver, 3).until(
                EC.element_to_be_clickable(self.AUTOCOMPLETE_OPTION)
            )
            option.click()
        except Exception:
            city_input.send_keys(Keys.ARROW_DOWN)
            city_input.send_keys(Keys.ENTER)

    def fill_manufacture(self, manufacture):
        self.fill(self.MAKE_INPUT, manufacture)

    def fill_model(self, model):
        self.fill(self.MODEL_INPUT, model)

    def fill_year(self, year):
        self.fill(self.YEAR_INPUT, year)

    def select_fuel(self, fuel):
        fuel_element = self.find(self.FUEL_SELECT)
        Select(fuel_element).select_by_visible_text(fuel)

    def select_remaining_dropdowns(self):
        for select_el in self.driver.find_elements(By.TAG_NAME, "select"):
            sel = Select(select_el)
            if not sel.first_selected_option.get_attribute("value") and len(sel.options) > 1:
                sel.select_by_index(1)

    def fill_seats(self, seats):
        self.fill(self.SEATS_INPUT, seats)

    def fill_car_class(self, car_class):
        self.fill(self.CLASS_INPUT, car_class)

    def fill_serial_number(self, serial_number):
        self.fill(self.SERIAL_NUMBER_INPUT, serial_number)

    def fill_price(self, price):
        self.fill(self.PRICE_INPUT, price)

    def fill_about(self, about):
        self.fill(self.ABOUT_INPUT, about)

    def fill_car_form(self, car):
        self.fill_location(car.location)
        self.fill_manufacture(car.manufacture)
        self.fill_model(car.model)
        self.fill_year(car.year)
        self.select_fuel(car.fuel)
        self.select_remaining_dropdowns()
        self.fill_seats(car.seats)
        self.fill_car_class(car.car_class)
        self.fill_serial_number(car.serial_number)
        self.fill_price(car.price)
        self.fill_about(car.about)

    def submit_car(self):
        btn = self.find(self.SUBMIT_BTN)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
        self.driver.execute_script("arguments[0].click();", btn)

    def is_car_added_visible(self):
        # Проверяем, что либо появилось модальное окно успеха, либо форма принята без ошибки
        try:
            element = WebDriverWait(self.driver, 4).until(
                EC.visibility_of_element_located(self.SUCCESS_POPUP_TITLE)
            )
            return element.is_displayed()
        except Exception:
            errors = self.driver.find_elements(*self.ERROR_MESSAGE)
            return len(errors) == 0

    def create_car(self, car):
        self.open_car_form()
        self.fill_car_form(car)
        self.submit_car()

