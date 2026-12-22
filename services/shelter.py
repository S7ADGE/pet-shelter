from models.animals import Animal
from core.decorators import log_operation
from core.exceptions import (
    AnimalAlreadyAdoptedError,
    AnimalNotAdoptedError,
    AnimalNotFoundError,
    DuplicateAnimalError,
    InvalidDataError
)
from models.people import Adopter


class Shelter:
    """Manages the animals and the adoptions of the shelter."""

    def __init__(self) -> None:
        self._animals = {}  
        self._owners = {}    

    @staticmethod
    def _key(name: str) -> str:
        return str(name).strip().lower()

    def _get(self, name: str) -> Animal:
        try:
            return self._animals[self._key(name)]
        
        except KeyError:
            raise AnimalNotFoundError(name) from None

    @log_operation
    def add_animal(self, animal: Animal) -> None:
        if not isinstance(animal, Animal):
            raise InvalidDataError("Expected an Animal instance.")
        
        key = self._key(animal.name)
        
        if key in self._animals:
            raise DuplicateAnimalError(animal.name)
        
        self._animals[key] = animal

    @log_operation
    def remove_animal(self, name: str) -> None:
        animal = self._get(name)
        
        if animal.adopted:
            raise AnimalAlreadyAdoptedError(animal.name)
        
        del self._animals[self._key(name)]

    
    def search_by_name(self, query: str) -> list[Animal]:
        query = self._key(query)
        return [a for a in self._animals.values() if query in a.name.lower()]

    
    def search_by_species(self, species: str) -> list[Animal]:
        species = self._key(species)
        return [a for a in self._animals.values() if a.species.lower() == species]

    
    def get_all(self) -> list[Animal]:
        return list(self._animals.values())

    
    def get_available(self) -> list[Animal]:
        return [a for a in self._animals.values() if not a.adopted]

    
    def get_adopted(self) -> list[Animal]:
        return [a for a in self._animals.values() if a.adopted]

    
    @log_operation
    def adopt_animal(self, name: str, adopter: Adopter) -> None:
        animal = self._get(name)
        
        if animal.adopted:
            raise AnimalAlreadyAdoptedError(animal.name)

        adopter.add_animal(animal)   
        self._owners[self._key(name)] = adopter
        animal.mark_adopted()

    @log_operation
    def return_animal(self, name: str) -> None:
        animal = self._get(name)
        
        if not animal.adopted:
            raise AnimalNotAdoptedError(animal.name)

        key = self._key(name)
        adopter = self._owners[key]
        adopter.remove_animal(animal)
        del self._owners[key]
        animal.mark_available()

    
    def get_owner(self, name: str) -> Adopter | None:
        """Returns the Adopter of an animal (or None)."""
        return self._owners.get(self._key(name))