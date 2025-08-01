from model.entity.borrow import Borrow
from model.repository.borrow_repository import BorrowRepository

class BorrowControllr:
    def save(self, book_code, book_name ,member_code, member_name , member_family, borrow_date):
        try:
            borrow = Borrow(None, book_code, book_name ,member_code, member_name , member_family, borrow_date)
            borrow_repo = BorrowRepository()
            borrow_repo.save(borrow)
            return True, f" saved {borrow}"
        except Exception as e:
            return False, f"Error to save borrowing {e}"


    def edit(self, book_code, book_name ,member_code, member_name , member_family, borrow_date):
        try:
            borrow = Borrow(None, book_code, book_name ,member_code, member_name , member_family, borrow_date)
            borrow_repo = BorrowRepository()
            borrow_repo.edit(borrow)
            return True, f"Borrowing edited {borrow}"
        except Exception as e:
            return False, f"Error to edit borrow {e}"


    def delete(self, code):
        try:
            borrow_repo = BorrowRepository()
            borrow_repo.delete(code)
            return True, f" Removed {code}"
        except Exception as e:
            return False, f"Error to Remove borrowing {e}"

    def find_all(self):
        try:
            borrow_repo = BorrowRepository()
            return True, borrow_repo.find_all()
        except Exception as e:
            return False, f"Error find all borrowing {e}"


    def find_by_code(self, borrow_code):
        try:
            borrow_repo = BorrowRepository()
            return True, borrow_repo.find_by_code(borrow_code)
        except Exception as e:
            return False, f"Error find member code : {borrow_code}  Error {e}"


    def find_by_member_name_family(self, member_name, member_family):
        try:
            borrow_repo = BorrowRepository()
            return True, borrow_repo.find_by_member_name_family(member_name, member_family)
        except Exception as e:
            return False, f"Error find member name and family: {member_name}{member_family} - Error {e}"


    def find_by_book_code(self, book_code):
        try:
            borrow_repo = BorrowRepository()
            return True, borrow_repo.find_by_book_code(book_code)
        except Exception as e:
            return False, f"Error find book_code : {book_code}  Error {e}"


    def find_by_member_code(self, member_code):
        try:
            borrow_repo = BorrowRepository()
            return True, borrow_repo.find_by_member_code(member_code)
        except Exception as e:
            return False, f"Error find member_code : {member_code}  Error {e}"



