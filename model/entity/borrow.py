

class Borrow:
    def __init__(self, code, book_code, book_name ,member_code, member_name , member_family, borrow_date):
        self.code = code
        self.book_code = book_code
        self.book_name = book_name
        self.member_code = member_code
        self.member_name = member_name
        self.member_family = member_family
        self.borrow_date = borrow_date



    def __repr__(self):
        return f"{self.code} {self.book_code} {self.book_name} {self.member_code} {self.member_name} {self.member_family}) {self.borrow_date}"