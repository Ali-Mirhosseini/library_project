from controller.member_controller import MemberController
from view import *

from model.entity.member import Member


class MemberView:
    def __init__(self):
        self.win = Tk()
        self.win.title("Member View")
        self.win.geometry("1000x600")

        #  code
        Label(self.win, text="Code").place(x=20, y=20)
        self.code = IntVar()
        Entry(self.win, textvariable=self.code, width=23).place(x=120, y=20)

        # name
        Label(self.win, text="Name").place(x=20, y=70)
        self.name = StringVar()
        Entry(self.win, textvariable=self.name, width=23).place(x=120, y=70)

        # family
        Label(self.win, text="Family").place(x=20, y=120)
        self.family = StringVar()
        Entry(self.win, textvariable=self.family, width=23).place(x=120, y=120)

        # username
        Label(self.win, text="User Name").place(x=20, y=170)
        self.username = StringVar()
        Entry(self.win, textvariable=self.username, width=23).place(x=120, y=170)

        # password
        Label(self.win, text="Password").place(x=20, y=220)
        self.password = StringVar()
        Entry(self.win, textvariable=self.password, width=23).place(x=120, y=220)

        # membership_date
        Label(self.win, text="membership_date").place(x=20, y=270)
        self.membership_date = StringVar()
        Entry(self.win, textvariable=self.membership_date, width=23).place(x=120, y=270)

        # search_by_name_family
        Label(self.win, text="Search by Name").place(x=300, y=20)
        self.search_name = StringVar()
        self.search_name_txt = Entry(self.win, textvariable=self.search_name, width=23, fg="gray64")
        self.search_name_txt.bind("<KeyRelease>", self.search_name_family)
        self.search_name_txt.place(x=420, y=20)

        Label(self.win, text="Search by Family").place(x=550, y=20)
        self.search_family = StringVar()
        self.search_family_txt = Entry(self.win, textvariable=self.search_family, width=23, fg="gray64")
        self.search_family_txt.bind("<KeyRelease>", self.search_name_family)
        self.search_family_txt.place(x=670, y=20)

        # table
        self.table = ttk.Treeview(self.win, columns=[1, 2, 3, 4, 5, 6, 7], show="headings")
        self.table.heading(1, text="Code")
        self.table.heading(2, text="Name")
        self.table.heading(3, text="Family")
        self.table.heading(4, text="Username")
        self.table.heading(5, text="Password")
        self.table.heading(6, text="Membership Date")

        self.table.column(1, width=60)
        self.table.column(2, width=100)
        self.table.column(3, width=100)
        self.table.column(4, width=100)
        self.table.column(5, width=100)
        self.table.column(6, width=100)
        self.table.column(7, width=60)

        self.table.tag_configure("OK", background="lightgreen")
        self.table.tag_configure("Locked", background="pink")
        self.table.bind("<ButtonRelease>", self.select_user)
        self.table.place(x=300, y=100, height=460)

        Button(self.win, text="Save", command=self.save_click, width=34, height=2).place(x=20, y=450)
        Button(self.win, text="Edit", command=self.edit_click, width=15, height=2).place(x=20, y=520)
        Button(self.win, text="Delete", command=self.delete_click, width=15, height=2).place(x=152, y=520)

        self.reset_form()

        self.win.mainloop()

    def save_click(self):
        member_controller = MemberController()
        status, message = member_controller.save(
            self.name.get(),
            self.family.get(),
            self.username.get(),
            self.password.get(),
            self.membership_date.get(),
        )
        if status:
            msg.showinfo("Save", message)
            self.reset_form()
        else:
            msg.showerror("Save Error", message)

    def edit_click(self):
        member_controller = MemberController()
        status, message = member_controller.edit(
            self.name.get(),
            self.family.get(),
            self.username.get(),
            self.password.get(),
            self.membership_date.get(),
        )
        if status:
            msg.showinfo("Edit", message)
            self.reset_form()
        else:
            msg.showerror("Edit Error", message)

    def delete_click(self):
        member_controller = MemberController()
        status, message = member_controller.delete(
            self.code.get(),
        )
        if status:
            msg.showinfo("Remove", message)
            self.reset_form()
        else:
            msg.showerror("Remove Error", message)

    def show_data_on_table(self, status, member_list):
        if status:
            for item in self.table.get_children():
                self.table.delete(item)

            for member in member_list:
                self.table.insert(
                    "",
                    END,
                    values=member
                )
        else:
             msg.showerror("Error", "Error getting users data")

    def reset_form(self):
        self.code.set(0)
        self.name.set("")
        self.family.set("")
        self.username.set("")
        self.password.set("")
        self.membership_date.set("")
        member_controller = MemberController()
        status, member_list = member_controller.find_all()
        self.show_data_on_table(status, member_list)

    def search_name_family(self, event):
        member_controller = MemberController()
        status, user_list = member_controller.find_by_name_family(self.search_name.get(), self.search_family.get())
        self.show_data_on_table(status, user_list)

    def select_user(self, event):
        user = Member(* self.table.item(self.table.focus())["values"])
        self.code.set(user.code)
        self.name.set(user.name)
        self.family.set(user.family)
        self.username.set(user.username)
        self.password.set(user.password)
        self.membership_date.set(user.membership_date)

