"""Helpers for reading and validating user input in the CLI."""
from core.exceptions import (
    AnimalAlreadyAdoptedError,
    AnimalNotAdoptedError,
    AnimalNotFoundError,
    DuplicateAnimalError,
    InvalidDataError,
    ShelterError,
)
from models.animals import Animal, Bird, Cat, Dinosaur, Dog
from services.shelter import Shelter

SPECIES = {"1": Dog, "2": Cat, "3": Bird, "4": Dinosaur}


class CancelInput(Exception):
    """Raised when the user types 0 to go back to the main menu."""


def ask(prompt: str, validator):
    """Asks until the validator accepts the input (type 0 to cancel)."""
    while True:
        text = input(f"{prompt} (0 = cancel): ").strip()

        if text == "0":
            raise CancelInput

        try:
            return validator(text)

        except ShelterError as error:
            print(f"Error: {error}")  


def parse_age(text: str) -> int:
    try:
        age = int(text)

    except ValueError:
        raise InvalidDataError("Animal age must be a non-negative integer.") from None

    return Animal.validate_animal_age(age)


def parse_gender(text: str) -> str:
    return Animal.validate_animal_gender(text.capitalize())


def new_animal_name(shelter: Shelter):
    def check(text: str) -> str:
        name = Animal.validate_animal_name(text)

        if any(a.name.lower() == name.lower() for a in shelter.get_all()):
            raise DuplicateAnimalError(name)

        return name

    return check


def existing_animal_name(shelter: Shelter, must_be_adopted: bool):
    def check(text: str) -> str:
        name = text.strip().lower()

        for animal in shelter.get_all():
            if animal.name.lower() == name:
                if must_be_adopted and not animal.adopted:
                    raise AnimalNotAdoptedError(animal.name)

                if not must_be_adopted and animal.adopted:
                    raise AnimalAlreadyAdoptedError(animal.name)

                return animal.name

        raise AnimalNotFoundError(text)

    return check


def choose_species():
    """Asks until a valid species is chosen. Returns None if user chose Back."""
    while True:
        print("Species: 1) Dog  2) Cat  3) Bird  4) Dinosaur 5) Back to main menu")
        choose = input("Choose:").strip()

        if choose == "5":
            return None

        try:
            animal_class = SPECIES.get(choose)

            if animal_class is None:
                raise InvalidDataError("Invalid species choice.")

            return animal_class

        except InvalidDataError as error:
            print(f"Error: {error}")


def print_animals(animals) -> None:
    if not animals:
        print("No animals found.")
        return

    for animal in animals:
        print(f"  {animal}  ->  {animal.make_sound()}")