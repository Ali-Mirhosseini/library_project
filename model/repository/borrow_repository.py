import sqlite3

class BorrowRepository:
    def connect(self):
        self.connection = sqlite3.connect("./model/repository/library_db.sqlite")
        self.cursor = self.connection.cursor()

    def disconnect(self, commit=False):
        if commit:
            self.connection.commit()
        self.connection.close()
        self.cursor.close()




    def save(self, borrow):
        self.connect()
        self.cursor.execute(
                """insert into borrow
                    (code, book_code, book_name, member_code, member_name, member_family, borrow_date)
                    values
                    (?,?,?,?,?,?,?)""",
            [borrow.code, borrow.book_code, borrow.book_name, borrow.member_code, borrow.member_name, borrow.member_family, borrow.borrow_date]
        )
        self.disconnect(commit=True)


    def edit(self, borrow):
        self.connect()
        self.cursor.execute("update borrow set book_code=?, book_name=? member_code=?, member_name=?, member_family=?, borrow_date=? where code=?",
                       [borrow.book_code, borrow.book_name, borrow.member_code, borrow.member_name, borrow.member_family, borrow.borrow_date, borrow.code])
        self.disconnect(commit=True)

    def delete(self, code):
        self.connect()
        self.cursor.execute("delete from borrow where code=?", [code])
        self.disconnect(commit=True)

    def find_all(self):
        self.connect()
        self.cursor.execute("select * from borrow")
        borrow_list = self.cursor.fetchall()
        self.disconnect(commit=True)
        return borrow_list


    def find_by_code(self, code):
        self.connect()
        self.cursor.execute("select * from borrow where code = ?", [code])
        borrow = self.cursor.fetchone()
        self.disconnect(commit=True)
        return borrow


    def find_by_member_name_family(self, member_name, member_family):
        self.connect()
        self.cursor.execute("select * from borrow where member_name like ? and member_family like ?", [member_name+"%", member_family+"%"])
        borrow_list = self.cursor.fetchall()
        self.disconnect(commit=True)
        return borrow_list


    def find_by_book_code(self, book_code):
        self.connect()
        self.cursor.execute("select * from borrow where book_code = ?", [book_code])
        borrow = self.cursor.fetchone()
        self.disconnect(commit=True)
        return borrow



    def find_by_member_code(self, member_code):
        self.connect()
        self.cursor.execute("select * from borrow where member_code = ?", [member_code])
        borrow = self.cursor.fetchone()
        self.disconnect(commit=True)
        return borrow