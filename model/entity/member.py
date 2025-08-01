from model.tools.member_validation import *

class Member:
    def __init__(self, code, name, family, username, password, membership_date):
        self.code = code
        self.name = name
        self.family = family
        self.username = username
        self.password = password
        self.membership_date = membership_date


    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        name_validator(value)
        self._name = value


    @property
    def family(self):
        return self._family

    @family.setter
    def family(self, value):
        family_validator(value)
        self._family = value


    @property
    def username(self):
        return self._username

    @username.setter
    def username(self, value):
        username_validator(value)
        self._username = value


    @property
    def password(self):
        return self._password

    @password.setter
    def password(self, value):
        password_validator(value)
        self._password = value

    @property
    def membership_date(self):
        return self._membership_date

    @membership_date.setter
    def membership_date(self, value):
        membership_date_validator(value)
        self._membership_date = value





    def __repr__(self):
        return f"{self.code} {self.name} {self.family}"

