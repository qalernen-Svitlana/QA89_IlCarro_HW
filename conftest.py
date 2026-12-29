# import pytest
# from selenium import webdriver
#
#
# @pytest.fixture
# def driver():
#     driver = webdriver.Chrome()
#     driver.maximize_window()
#     driver.implicitly_wait(10)
#     driver.get("https://icarro-v1.netlify.app/")
#     yield driver
#     driver.quit()

from datetime import datetime
import logging
from pathlib import Path
import re
from faker import Faker
import pytest
from selenium import webdriver
from selenium.webdriver.support.event_firing_webdriver import EventFiringWebDriver

from models.car import Car
from models.user import User
from pages.add_car_page import AddCarPage
from pages.login_page import LoginPage
from utils.logger_config import configure_logger
from utils.selenium_listener import SeleniumEventListener

configure_logger()
logger = logging.getLogger(__name__)
SCREENSHOTS_DIR = Path(__file__).resolve().parent / "screenshots"
BASE_URL = "https://icarro-v1.netlify.app/"
fake = Faker()

@pytest.fixture(scope="session")
def test_user() -> User:
    return User(
        first_name="QA",
        last_name="Lernen",
        email="qa.lernen@gmail.com",
        password="Test1234$"
    )

@pytest.fixture(scope="function")
def driver():
    logger.info("Start driver")
    raw_driver = webdriver.Chrome()
    raw_driver.implicitly_wait(5)
    raw_driver.maximize_window()
    raw_driver.get(BASE_URL)

    yield EventFiringWebDriver(raw_driver, SeleniumEventListener())

    logger.info("End driver")
    raw_driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)

@pytest.fixture(autouse=True)
def save_screenshot_on_failure(request, driver):
    yield

    setup_report = getattr(request.node, "rep_setup", None)
    call_report = getattr(request.node, "rep_call", None)
    failed = (setup_report and setup_report.failed) or (call_report and call_report.failed)

    if not failed:
        return

    SCREENSHOTS_DIR.mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    safe_test_name = re.sub(r'[<>:"/\\|?*]', '_', request.node.name)
    filename = f"{safe_test_name}_{timestamp}.png"
    screenshot_path = SCREENSHOTS_DIR / filename

    logger.error("Test failed: %s", request.node.nodeid)
    if driver.save_screenshot(str(screenshot_path)):
        logger.info("Screenshot saved: %s", screenshot_path)

@pytest.fixture(scope="function")
def authenticated_driver(driver, test_user):
    login_page = LoginPage(driver)
    logger.info("Logging in user: %s", test_user.email)
    login_page.login(test_user.email, test_user.password)
    return driver

@pytest.fixture(scope="function")
def ensure_car_added(authenticated_driver):
    add_car_page = AddCarPage(authenticated_driver)
    car_example = Car(
        location="Tel Aviv",
        manufacture="Toyota",
        model="Camry",
        year="2023",
        fuel="Hybrid",
        seats="5",
        car_class="Sedan",
        serial_number=f"IL-{fake.unique.random_number(digits=6)}",
        price="60"
    )
    add_car_page.create_car(car_example)
    add_car_page.confirm_popup()
    return car_example