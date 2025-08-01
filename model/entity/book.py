from model.tools.book_validation import *


class Book:
    def __init__(self, code, title, author, isbn, published_year, available=False):
        self.code = code
        self.title = title
        self.author = author
        self.isbn = isbn
        self.published_year = published_year
        self.available = available

    def __repr__(self):
        return f"{self.code} {self.title} {self.author} {self.isbn} {self.published_year}"

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        title_validator(value)
        self._title = value

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        author_validator(value)
        self._author = value

    @property
    def isdn(self):
        return self._isbn

    @isdn.setter
    def isdn(self, value):
        isbn_validator(value)
        self._isbn = value

    @property
    def published_year(self):
        return self._published_year

    @published_year.setter
    def published_year(self, value):
        published_year_validator(value)
        self._published_year = value

    @property
    def available(self):
        return self._available

    @available.setter
    def available(self, value):
        available_validator(value)
        self._available = value
