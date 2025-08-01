import sqlite3


def create_database():
    connection = sqlite3.connect("./model/repository/library_db.sqlite")

    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS MEMBERS (
        code integer primary key AUTOINCREMENT,
        name text not null,
        family text not null,
        username text not null unique,
        password text not null,
        membership_date text not null
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS BOOKS (
        code integer primary key,
        title text not null,
        author text not null,
        isbn text not null unique,
        published_year text not null,
        available tinyint default 0
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS BORROW (
        code integer primary key,
        book_code text not null,
        book_name text not null,
        member_code text not null,
        member_name text not null,
        member_family text not null,
        borrow_date text not null
    )
    """)

    connection.commit()

    cursor.close()
    connection.close()
