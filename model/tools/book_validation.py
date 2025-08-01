import re
from datetime import datetime, date


def title_validator(title):
    if not (type(title) == str and re.match(r"^[a-zA-Z\s]{3,30}$", title)):
        raise ValueError("Title is not valid")


def author_validator(author):
    if not (type(author) == str and re.match(r"^[a-zA-Z\s]{3,30}$", author)):
        raise ValueError("Author is not valid")


def isbn_validator(isbn):
    if not (type(isbn) == int and re.match(r"^[\d]{13}$", isbn)):
        raise ValueError("ISBN code is not valid")


def published_year_validator(value):
    if type(value) == str:
        datetime.strptime(value, "%Y-%m-%d").date()
    elif type(value) == date:
        pass
    else:
        raise ValueError("Date is not valid")
