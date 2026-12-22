from core.exceptions import InvalidDataError


class Animal:
    """Represents an animal in the shelter."""
    species = "Animal"

    def __init__(self, name: str, age: int, gender: str, breed: str) -> None:
        self.name = name
        self.age = age
        self.gender = gender
        self.breed = breed
        self._adopted = False


    @staticmethod
    def validate_animal_name(name) -> str:
        """Validates the animal's name."""
        if not isinstance(name, str) or not name.strip():
            raise InvalidDataError("Animal name must be a non-empty string.")
        
        return name.strip()

    @staticmethod
    def validate_animal_age(age) -> int:
        """Validates the animal's age."""
        if not isinstance(age, int) or isinstance(age, bool) or age < 0:
            raise InvalidDataError("Animal age must be a non-negative integer.")

        return age

    @staticmethod
    def validate_animal_gender(gender) -> str:
        """Validates the animal's gender."""
        if not isinstance(gender, str) or gender not in ["Male", "Female"]:
            raise InvalidDataError("Animal gender must be 'Male' or 'Female'.")
        
        return gender

    @staticmethod
    def validate_animal_breed(breed) -> str:
        """Validates the animal's breed."""
        if not isinstance(breed, str) or not breed.strip():
            raise InvalidDataError("Animal breed must be a non-empty string.")
        
        return breed.strip()

    @property
    def status(self) -> str:
        return "Adopted" if self.adopted else "Available"

    @property
    def adopted(self) -> bool:
        return self._adopted

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        self._name = self.validate_animal_name(value)

    @property
    def age(self) -> int:
        return self._age

    @age.setter
    def age(self, value: int) -> None:
        self._age = self.validate_animal_age(value)

    @property
    def gender(self) -> str:
        return self._gender

    @gender.setter
    def gender(self, value: str) -> None:
        self._gender = self.validate_animal_gender(value)

    @property
    def breed(self) -> str:
        return self._breed

    @breed.setter
    def breed(self, value: str) -> None:
        self._breed = self.validate_animal_breed(value)

    @classmethod
    def from_dict(cls, data: dict) -> "Animal":
        '''Creates an Animal instance from a dictionary.'''
        return cls(data["name"], data["age"], data["gender"], data["breed"])


    def mark_adopted(self) -> None:
        self._adopted = True


    def mark_available(self) -> None:
        self._adopted = False


    def make_sound(self) -> str:
        """Returns the sound made by the animal."""
        return "Some generic animal sound"


    def show_info(self) -> str:
        """Returns a string representation of the animal's information."""
        return (f"[{self.species}] {self.name}, Age: {self.age} | "
                f"Gender: {self.gender} | Breed: {self.breed} | {self.status}")


    def __str__(self) -> str:
        return self.show_info()


class Dog(Animal):
    """Represents a dog in the shelter."""
    species = "Dog"

    def make_sound(self) -> str:
        return "Woof!"


class Cat(Animal):
    """Represents a cat in the shelter."""
    species = "Cat"

    def make_sound(self) -> str:
        return "Meow!"


class Bird(Animal):
    """Represents a bird in the shelter."""
    species = "Bird"

    def make_sound(self) -> str:
        return "Tweet!"


class Dinosaur(Animal):
    """Represents a dinosaur in the shelter."""
    species = "Dinosaur"

    def make_sound(self) -> str:
        return "Roar!"
