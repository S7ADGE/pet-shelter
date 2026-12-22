from cli.input_helpers import (
    CancelInput,
    ask,
    choose_species,
    existing_animal_name,
    new_animal_name,
    parse_age,
    parse_gender,
    print_animals,
)
from core.exceptions import ShelterError
from models.animals import Animal
from models.people import Adopter
from services.shelter import Shelter

MENU = """
===== Pet Shelter =====
1. Add Animal
2. Show Animals
3. Search Animal
4. Adopt Animal
5. Return Animal
6. Show Available Animals
7. Show Adopted Animals
8. Exit
"""


def add_animal(shelter: Shelter) -> None:
    animal_class = choose_species()

    if animal_class is None:
        return

    data = {
        "name": ask("Name", new_animal_name(shelter)),
        "age": ask("Age", parse_age),
        "gender": ask("Gender (Male/Female)", parse_gender),
        "breed": ask("Breed", Animal.validate_animal_breed),
    }
    animal = animal_class.from_dict(data)
    shelter.add_animal(animal)
    print(f"{animal.name} was added.")


def search_animal(shelter: Shelter) -> None:
    while True:
        choice = input("Search by 1) name  2) species  3) back: ").strip()

        if choice == "1":
            print_animals(shelter.search_by_name(input("Name: ")))
            return

        if choice == "2":
            print_animals(shelter.search_by_species(input("Species: ")))
            return

        if choice == "3":
            return

        print("Error: Invalid search choice.")


def adopt_animal(shelter: Shelter, adopters: dict) -> None:
    name = ask("Animal name", existing_animal_name(shelter, must_be_adopted=False))
    national_id = ask("National id", Adopter.validate_national_id)
    adopter = adopters.get(national_id)

    if adopter is None:
        adopter = Adopter(
            ask("Your name", Adopter.validate_name),
            ask("Phone", Adopter.validate_phone),
            national_id,
        )

    shelter.adopt_animal(name, adopter)
    adopters[adopter.national_id] = adopter
    print(f"{name} was adopted by {adopter.name}.")


def return_animal(shelter: Shelter) -> None:
    name = ask("Animal name", existing_animal_name(shelter, must_be_adopted=True))
    shelter.return_animal(name)
    print(f"{name} was returned to the shelter.")


def main() -> None:
    shelter = Shelter()
    adopters = {}

    while True:
        print(MENU)
        choice = input("Choose (1-8): ").strip()

        if choice == "8":
            print("Goodbye!")
            break

        try:
            if choice == "1":
                add_animal(shelter)

            elif choice == "2":
                print_animals(shelter.get_all())

            elif choice == "3":
                search_animal(shelter)

            elif choice == "4":
                adopt_animal(shelter, adopters)

            elif choice == "5":
                return_animal(shelter)

            elif choice == "6":
                print_animals(shelter.get_available())

            elif choice == "7":
                print_animals(shelter.get_adopted())

            else:
                print("Please choose a number between 1 and 8.")

        except CancelInput:
            print("Cancelled.")

        except ShelterError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()