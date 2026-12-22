# 🐾 Pet Shelter CLI

A command-line application for managing a pet shelter: register animals, search for them, and let people adopt (or return) them. Built in pure Python as a university project to practice object-oriented design, validation and error handling.

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)

## ✨ Features

- **Add animals**: dogs, cats, birds and dinosaurs 🦖
- **Show all animals** with their status (Available / Adopted)
- **Search** by name (partial match) or by species
- **Adopt** an animal and **return** it later
- **Show available** or **adopted** animals
- **Smart input**: every field is validated immediately and only the wrong field is asked again (type `0` to cancel)
- **Operation log**: every important action is recorded in `operations.log`

## 🚀 Getting Started

Requirements: **Python 3.10 or newer**. No external packages are needed.

```bash
git clone <your-repo-url>
cd petshelter
python main.py
```

## 🖥️ Example

```text
===== Pet Shelter =====
1. Add Animal
2. Show Animals
3. Search Animal
4. Adopt Animal
5. Return Animal
6. Show Available Animals
7. Show Adopted Animals
8. Exit

Choose (1-8): 4
Animal name (0 = cancel): Rex
National id (0 = cancel): 123
Error: National ID '123' is invalid. It must be 10 valid digits.
National id (0 = cancel): 0499370899
Your name (0 = cancel): Ali
Phone (0 = cancel): 09123456789
Rex was adopted by Ali.
```

## 🗂️ Project Structure

```text
petshelter/
├── main.py                 # menu loop and the action of each menu item
├── models/
│   ├── animals.py          # Animal + Dog, Cat, Bird, Dinosaur
│   └── people.py           # Adopter (validation, adoption limit)
├── services/
│   └── shelter.py          # Shelter: add/remove/search/adopt/return
├── core/
│   ├── exceptions.py       # custom exceptions
│   └── decorators.py       # @log_operation decorator
└── cli/
    └── input_helpers.py    # input reading and validation helpers
```

## 🧠 Concepts Used

| Concept | Where |
|---|---|
| Inheritance & polymorphism | `Dog`, `Cat`, `Bird`, `Dinosaur` extend `Animal` and override `make_sound()` |
| Properties | validated `name`, `age`, `gender`, `breed`; read-only `adopted` and `status` |
| `@staticmethod` / `@classmethod` | validators, and `Animal.from_dict()` |
| Custom exceptions | `ShelterError` base class with `AnimalNotFoundError`, `DuplicateAnimalError`, `AnimalAlreadyAdoptedError`, `MaximumAdoptionReachedError`, ... |
| Decorators | `@log_operation` writes `SUCCESS` / `FAILED` lines to `operations.log` |
| Regex | Iranian mobile numbers (`09xxxxxxxxx`) and 10-digit national ids |
| Algorithm | national id check-digit verification |
| Data structures | `dict` for fast lookup by animal name, `list` for each adopter's animals |
| Packages | code split into `models`, `services`, `core` and `cli` |

## 📏 Rules

- Names and breeds cannot be empty; names are unique (case-insensitive).
- Age must be a non-negative integer; gender is `Male` or `Female`.
- Phone numbers must match `09` followed by 9 digits.
- National ids must be 10 digits with a valid check digit.
- One person can adopt **at most 9** animals.
- An animal that is adopted must be returned before it can be adopted again.

## 📝 Log Example

```text
[2026-12-22 13:41:32] SUCCESS add_animal
[2026-12-22 13:41:32] SUCCESS adopt_animal
[2026-12-22 13:41:32] FAILED  return_animal -> AnimalNotAdoptedError: Animal 'Rex' has not been adopted yet.
```

## 📚 About

Created as a Python course assignment (OOP, validation and error handling). Data is kept in memory only, so everything resets when the program exits.
