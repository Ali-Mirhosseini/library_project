from model.entity.book import Book
from model.repository.book_repository import BookRepository

class BookController:
    def save(self, title, author, isbn, published_year, available):
        try:
            book = Book(None, title, author, isbn, published_year, available)
            book_repo = BookRepository()
            book_repo.save(book)
            return True, f"Book saved {book}"
        except Exception as e:
            return False, f"Error to save book {e}"


    def edit(self, title, author, isbn, published_year, available):
        try:
            book = Book(None, title, author, isbn, published_year, available)
            book_repo = BookRepository()
            book_repo.edit(book)
            return True, f"Book edited {book}"
        except Exception as e:
            return False, f"Error to edit book {e}"

    def delete(self, code):
        try:
            book_repo = BookRepository()
            book_repo.delete(code)
            return True, f"Book Removed {code}"
        except Exception as e:
            return False, f"Error to Remove book {e}"

    def find_all(self):
        try:
            book_repo = BookRepository()
            return True, book_repo.find_all()
        except Exception as e:
            return False, f"Error find all books {e}"

    def find_by_code(self, code):
        try:
            book_repo = BookRepository()
            return True, book_repo.find_by_code(code)
        except Exception as e:
            return False, f"Error find book code : {code}  Error {e}"


    def find_by_title_author(self, title, author):
        try:
            book_repo = BookRepository()
            return True, book_repo.find_by_title_author(title, author)
        except Exception as e:
            return False, f"Error find book title and author: {title}{author} - Error {e}"


    def find_by_isbn(self, isbn):
        try:
            book_repo = BookRepository()
            return True, book_repo.find_by_isbn(isbn)
        except Exception as e:
            return False, f"Error find isbn : {isbn}  Error {e}"