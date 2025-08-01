from model.repository.database_creator import create_database
from view.member_view import MemberView

create_database()

ui = MemberView()