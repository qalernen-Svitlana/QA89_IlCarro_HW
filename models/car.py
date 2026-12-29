from dataclasses import dataclass


@dataclass
class Car:
    location: str
    manufacture: str
    model: str
    year: str
    fuel: str
    seats: str
    car_class: str
    serial_number: str
    price: str
    about: str = "Clean and reliable car"