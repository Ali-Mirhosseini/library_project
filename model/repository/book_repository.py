import sqlite3

class BookRepository:
    def connect(self):
        self.connection = sqlite3.connect("./model/repository/library_db.sqlite")
        self.cursor = self.connection.cursor()

    def disconnect(self, commit=False):
        if commit:
            self.connection.commit()
        self.connection.close()
        self.cursor.close()

    def save(self, book):
        self.connect()
        self.cursor.execute(
                """insert into books
                    (code, title, author, isbn, published_year, available)
                    values
                    (?,?,?,?,?,?)""",
            [book.code, book.title, book.author, book.isbn,book.published_year, book.available]
        )
        self.disconnect(commit=True)


    def edit(self, book):
        self.connect()
        self.cursor.execute("update books set title=?, author=? isbn=?, published_year=?, available=? where code=?",
                       [book.title, book.author, book.isbn, book.published_year, book.available, book.code])
        self.disconnect(commit=True)

    def delete(self, code):
        self.connect()
        self.cursor.execute("delete from books where code=?", [code])
        self.disconnect(commit=True)

    def find_all(self):
        self.connect()
        self.cursor.execute("select * from books")
        book_list = self.cursor.fetchall()
        self.disconnect(commit=True)
        return book_list


    def find_by_code(self, code):
        self.connect()
        self.cursor.execute("select * from books where code = ?", [code])
        book = self.cursor.fetchone()
        self.disconnect(commit=True)
        return book


    def find_by_title_author(self, title, author):
        self.connect()
        self.cursor.execute("select * from books where title like ? and author like ?", [title+"%", author+"%"])
        member_list = self.cursor.fetchall()
        self.disconnect(commit=True)
        return member_list


    def find_by_isbn(self, isbn):
        self.connect()
        self.cursor.execute("select * from books where isbn = ?", [isbn])
        member = self.cursor.fetchone()
        self.disconnect(commit=True)
        return member

