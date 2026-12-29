from faker import Faker
from models.user import User
from pages.registration_page import RegistrationPage

fake = Faker()


def test_positive_registration(driver):
    new_user = User(
        first_name=fake.first_name(),
        last_name=fake.last_name(),
        email=f"qa_{fake.unique.hexify(text='^^^^^^')}@gmail.com",
        password="Test1234$"
    )
    reg_page = RegistrationPage(driver)
    reg_page.register_user(new_user)

    assert reg_page.is_sign_out_displayed(), "Кнопка Sign out не отображается после регистрации"