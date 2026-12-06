"""
Module for generating test data and temporary files.
"""

from pathlib import Path

import random

from faker import Faker
from data.data import Color, Person

faker_en = Faker("en")
Faker.seed()


def generated_person():
    """
    Generate random person data using Faker and random values.

    Creates and returns a Person object containing randomly generated
    personal information, contact details, and employment data.

    Generated fields:
        - Full name
        - First name
        - Last name
        - Age (16–80)
        - Salary (1000–5000)
        - Email
        - Department
        - Current address
        - Permanent address
        - Mobile
        - Date of Birth

    Yields:
        Person: A Person object populated with randomly generated data.
    """

    yield Person(
        full_name=faker_en.first_name() + " " + faker_en.last_name(),
        first_name=faker_en.first_name(),
        last_name=faker_en.last_name(),
        age=random.randint(16, 80),
        salary=random.randint(1000, 5000),
        email=faker_en.email(),
        department=faker_en.company(),
        current_address=faker_en.address(),
        permanent_address=faker_en.address(),
        mobile=faker_en.numerify("##########"),
        date_of_birth=faker_en.date_of_birth(None, 16, 85),
    )


def generated_file():
    """
    Generate a temporary text file with random content.

    Creates a file in the project's temp directory, writes random
    text into it, and returns the file name and its full path.

    Returns:
        tuple: File name and full path to the generated file.
    """
    file_name = f"file_test{random.randint(0, 999)}.txt"
    path = Path(__file__).resolve().parent.parent / "temp" / file_name
    file = open(path, "w+")
    file.write(f"Hello world {random.randint(0, 999)}")
    file.close()
    file_path = file.name
    return file_path, file_name


def generator_subjects():
    """
    Generate a random subject from a predefined list of subjects.

    Steps:
        1. Create a list of available subjects.
        2. Select a random subject from the list.
        3. Return the selected subject.

    Returns:
        str: A randomly selected subject.
    """

    subject = [
        "Hindi",
        "English",
        "Maths",
        "Physics",
        "Chemistry",
        "Biology",
        "Computer Science",
        "Commerce",
        "Accounting",
        "Economics",
        "Arts",
        "Social Studies",
        "History",
        "Civics",
    ]
    random_subject = random.choice(subject)
    return random_subject


def generator_color():
    """
    Generate a Color object containing a list of predefined color names.

    Yields:
        Color: A Color object with a list of color names.
    """

    yield Color(
        color_name=[
            "Red",
            "Blue",
            "Green",
            "Yellow",
            "Purple",
            "Black",
            "White",
            "Voilet",
            "Indigo",
            "Magenta",
            "Aqua",
        ]
    )
