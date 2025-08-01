import re
from datetime import datetime, date


def name_validator(name):
    if not (type(name) == str and re.match(r"^[a-zA-Z\s]{3,30}$", name)):
        raise ValueError("Name is not valid")


def family_validator(family):
    if not (type(family) == str and re.match(r"^[a-zA-Z/s]{3,30}$", family)):
        raise ValueError("Family is not valid")


def username_validator(username):
    if not re.match(r"^[a-zA-Z0-9\s]{3,30}$", username):
        raise ValueError("Username is not valid")


def password_validator(password):
    if not re.match(r"^[a-zA-Z0-9\S]{3,30}$", password):
        raise ValueError("Password is not valid")


def membership_date_validator(value):
    if type(value) == str:
        datetime.strptime(value, "%Y-%m-%d").date()
    elif type(value) == date:
        pass
    else:
        raise ValueError("Birth Date is not valid")
