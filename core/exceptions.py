class ShelterError(Exception):
    """Base class for all shelter errors."""
    pass


class AnimalNotFoundError(ShelterError):
    """Raised when an animal is not found in the shelter."""
    def __init__(self, name):
        super().__init__(f"Animal '{name}' was not found.")


class DuplicateAnimalError(ShelterError):
    """Raised when trying to add an animal that already exists in the shelter."""
    def __init__(self, name):
        super().__init__(f"Animal '{name}' already exists in the shelter.")


class AnimalAlreadyAdoptedError(ShelterError):
    """Raised when trying to adopt an animal that has already been adopted."""
    def __init__(self, name):
        super().__init__(f"Animal '{name}' has already been adopted.")


class AnimalAlreadyInAdoptionListError(ShelterError):
    """Raised when an animal is already in an adopter's list."""
    def __init__(self, name: str):
        super().__init__(
            f"Animal '{name}' is already in the adoption list."
        )


class MaximumAdoptionReachedError(ShelterError):
    """Raised when the maximum number of adoptions has been reached."""
    def __init__(self, max_adoptions):
        super().__init__(f"An adopter can adopt at most {max_adoptions} animals.")


class AnimalNotAdoptedError(ShelterError):
    """Raised when trying to return an animal that has not been adopted."""
    def __init__(self, name):
        super().__init__(f"Animal '{name}' has not been adopted yet.")


class InvalidDataError(ShelterError):
    """Raised when phone, national id, age, ... are invalid."""
    pass


class InvalidPhoneError(InvalidDataError):
    """Raised when the phone number is invalid."""
    def __init__(self, phone):
        super().__init__(f"Phone number '{phone}' is invalid.")


class InvalidNationalIDError(InvalidDataError):
    """Raised when the national ID is invalid."""
    def __init__(self, national_id):
        super().__init__(f"National ID '{national_id}' is invalid. It must be 10 valid digits.")
