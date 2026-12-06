"""
Module defining the Person data class for storing test data.

Provides a structured representation of personal and employment
information used by test data generators and automated UI tests.
"""
from dataclasses import dataclass


@dataclass
class Person:
    """
    Data class representing a person with personal and employment information.

    Stores generated test data used in automated form submissions
    and web table interactions.

    Attributes:
        full_name (str): The person's full name.
        first_name (str): The person's first name.
        last_name (str): The person's last name.
        age (int): The person's age.
        salary (int): The person's salary.
        department (str): The person's department.
        email (str): The person's email address.
        current_address (str): The person's current address.
        permanent_address (str): The person's permanent address.
        mobile (int): The person's mobile phone number.
        date_of_birth (str): The person's date of birth.
    """

    full_name: str = None
    first_name: str = None
    last_name: str = None
    age: int = None
    salary: int = None
    department: str = None
    email: str = None
    current_address: str = None
    permanent_address: str = None
    mobile: int = None
    date_of_birth: str = None

@dataclass
class Color:
    """
    Store a list of color names.

    Attributes:
        color_name (list): A list of predefined color names.
            Defaults to None.
    """
    color_name: list = None
