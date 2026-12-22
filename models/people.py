import re

from models.animals import Animal
from core.exceptions import (
    InvalidDataError, 
    InvalidPhoneError, 
    InvalidNationalIDError, 
    MaximumAdoptionReachedError,
    AnimalAlreadyInAdoptionListError
)

PHONE_PATTERN = re.compile(r"^09\d{9}$")
NATIONAL_ID_PATTERN = re.compile(r"^\d{10}$")


class Adopter:
    """A person who wants to adopt animals from the shelter."""
    MAX_ADOPTIONS = 9

    def __init__(self, name: str, phone: str, national_id: str) -> None:
        self.name = name
        self.phone = phone
        self.national_id = national_id
        self.adopted_animals: list[Animal] = []

    @staticmethod
    def validate_name(name) -> str:
        if not isinstance(name, str) or not name.strip():
            raise InvalidDataError("Adopter name must be a non-empty string.")

        return name.strip()

    @staticmethod
    def validate_phone(phone) -> str:
        if not isinstance(phone, str):
            raise InvalidPhoneError(phone)

        phone = phone.strip()

        if not PHONE_PATTERN.fullmatch(phone):
            raise InvalidPhoneError(phone)
        
        return phone

    @staticmethod
    def validate_national_id_checksum(national_id: str) -> bool:
        digits = [int(digit) for digit in national_id]

        total = sum(
            digits[i] * (10 - i)
            for i in range(9)
        )

        remainder = total % 11
        check_digit = digits[9]

        if remainder < 2:
            return check_digit == remainder

        return check_digit == 11 - remainder
    
    @staticmethod
    def validate_national_id(national_id) -> str:
        if not isinstance(national_id, str):
            raise InvalidNationalIDError(national_id)
        
        national_id = national_id.strip()

        if not NATIONAL_ID_PATTERN.fullmatch(national_id):
            raise InvalidNationalIDError(national_id)

        if len(set(national_id)) == 1:
            raise InvalidNationalIDError(national_id)

        if not Adopter.validate_national_id_checksum(national_id):
            raise InvalidNationalIDError(national_id)

        return national_id

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        self._name = self.validate_name(value)

    @property
    def phone(self) -> str:
        return self._phone 

    @phone.setter
    def phone(self, value: str) -> None:
        self._phone = self.validate_phone(value)

    @property
    def national_id(self) -> str:
        return self._national_id 

    @national_id.setter
    def national_id(self, value: str) -> None:
        self._national_id = self.validate_national_id(value)

    @property
    def can_adopt(self) -> bool:
        return len(self.adopted_animals) < self.MAX_ADOPTIONS


    def add_animal(self, animal: Animal) -> None:
        if not isinstance(animal, Animal):
            raise InvalidDataError("Expected an Animal instance.")

        if animal in self.adopted_animals:
            raise AnimalAlreadyInAdoptionListError(animal.name)

        if not self.can_adopt:
            raise MaximumAdoptionReachedError(self.MAX_ADOPTIONS)

        self.adopted_animals.append(animal)


    def remove_animal(self, animal: Animal) -> None:
        self.adopted_animals.remove(animal)


    def __str__(self) -> str:
        return (f"{self.name} | Phone: {self.phone} | National_id: "
                f"{self.national_id} | Animals: {len(self.adopted_animals)}")
    