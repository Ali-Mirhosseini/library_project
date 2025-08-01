import sqlite3

class MemberRepository:
    def connect(self):
        self.connection = sqlite3.connect("./model/repository/library_db.sqlite")
        self.cursor = self.connection.cursor()


    def disconnect(self, commit=False):
        if commit:
            self.connection.commit()
        self.cursor.close()
        self.connection.close()


    def save(self, member):
        self.connect()
        self.cursor.execute(
                """insert into members
                    (name, family, username, password, membership_date)
                    values
                    (?,?,?,?,?)""",
            [member.code, member.name, member.family, member.username, member.password, member.membership_date]
        )
        self.disconnect(commit=True)


    def edit(self, member):
        self.connect()
        self.cursor.execute("update members set name=?, family=?, username=?, password=?, membership_date=? where code=?",
                       [member.name, member.family, member.username, member.password, member.membership_date, member.code])
        self.disconnect(commit=True)


    def delete(self, code):
        self.connect()
        self.cursor.execute("delete from members where code=?", [code])
        self.disconnect(commit=True)


    def find_all(self):
        self.connect()
        self.cursor.execute("select * from members")
        member_list = self.cursor.fetchall()
        self.disconnect(commit=True)
        return member_list


    def find_by_code(self, code):
        self.connect()
        self.cursor.execute("select * from members where code = ?", [code])
        member = self.cursor.fetchone()
        self.disconnect(commit=True)
        return member


    def find_by_name_family(self, name, family):
        self.connect()
        self.cursor.execute("select * from members where name like ? and family like ?", [name+"%", family+"%"])
        member_list = self.cursor.fetchall()
        self.disconnect(commit=True)
        return member_list


    def find_by_username(self, username):
        self.connect()
        self.cursor.execute("select * from members where username = ?", [username])
        member = self.cursor.fetchone()
        self.disconnect(commit=True)
        return member


    def find_by_username_password(self, username, password):
        self.connect()
        self.cursor.execute("select * from members where username = ? and password = ?", [username, password])
        member = self.cursor.fetchone()
        self.disconnect(commit=True)
        return member

