from model.entity.member import Member
from model.repository.member_repository import MemberRepository


class MemberController:
    def save(self, name, family, username, password, membership_date):
        try:
            member = Member(None, name, family, username, password, membership_date)
            member_repo = MemberRepository()
            member_repo.save(member)
            return True, f"Member saved {member}"
        except Exception as e:
            return False, f"Error to save member {e}"

    def edit(self, name, family, username, password, membership_date):
        try:
            member = Member(None, name, family, username, password, membership_date)
            member_repo = MemberRepository()
            member_repo.edit(member)
            return True, f"Member edited {member}"
        except Exception as e:
            return False, f"Error to edit member {e}"


    def delete(self, code):
        try:
            member_repo = MemberRepository()
            member_repo.delete(code)
            return True, f"Member Removed {code}"
        except Exception as e:
            return False, f"Error to Remove member {e}"


    def find_all(self):
        try:
            member_repo = MemberRepository()
            return True, member_repo.find_all()
        except Exception as e:
            return False, f"Error find all members {e}"



    def find_by_code(self, code):
        try:
            member_repo = MemberRepository()
            return True, member_repo.find_by_code(code)
        except Exception as e:
            return False, f"Error find member code : {code}  Error {e}"



    def find_by_name_family(self, name, family):
        try:
            member_repo = MemberRepository()
            return True, member_repo.find_by_name_family(name, family)
        except Exception as e:
            return False, f"Error find member name and family: {name}{family} - Error {e}"


    def find_by_username(self, username):
        try:
            member_repo = MemberRepository()
            return True, member_repo.find_by_username(username)
        except Exception as e:
            return False, f"Error find username : {username}  Error {e}"

    def find_by_username_password(self, username, password):
        try:
            member_repo = MemberRepository()
            return True, member_repo.find_by_username_password(username, password)
        except Exception as e:
            return False, f"Error find username ad password : {username}{password}  Error {e}"

