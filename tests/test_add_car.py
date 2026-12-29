from faker import Faker
from models.car import Car
from pages.add_car_page import AddCarPage

fake = Faker()

def test_add_new_car(authenticated_driver):
    car_example = Car(
        location="Tel Aviv",
        manufacture="Toyota",
        model="Camry",
        year="2023",
        fuel="Hybrid",
        seats="5",
        car_class="Sedan",
        serial_number=f"IL-{fake.unique.random_number(digits=6)}",
        price="60",
        about="Clean and reliable car"
    )
    add_car_page = AddCarPage(authenticated_driver)
    add_car_page.create_car(car_example)

    assert add_car_page.is_car_added_visible(), "Ошибка при добавлении автомобиля: форма не принята"