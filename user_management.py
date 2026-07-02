from tkinter import *
from tkinter import ttk
from tkinter import messagebox

from database_functions import DatabaseFunctions
from add_user_dialog import AddUserDialog
from edit_user_dialog import EditUserDialog


class UserManagement(Toplevel):
    def __init__(self, master):
        print("UserManagement Window Started")

        super().__init__(master)

        self.title("User Management")

        self.geometry("950x600")

        self.configure(bg="#242424")

        self.resizable(False, False)

        self.grab_set()

        self.focus_force()

        self.center_window()
        self.selected_id = None

        self.build_ui()

        self.load_users()

    def center_window(self):

        self.update_idletasks()

        width = 950
        height = 600

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()

        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)

        self.geometry(f"{width}x{height}+{x}+{y}")

        # =====================================
        # SELECT USER
        # =====================================

    def select_user(self, event):

        selected = self.table.focus()

        if not selected:

            return

        values = self.table.item(

            selected,

            "values"

        )

        if len(values) == 0:

            return

        self.selected_id = values[0]

        print(

            "Selected User:",

            self.selected_id

        )


    def build_ui(self):

        toolbar = Frame(
            self,
            bg="#242424"
        )

        toolbar.pack(
            fill=X,
            padx=15,
            pady=10
        )

        Button(
            toolbar,
            text="➕ Add User",
            width=15,
            command=self.add_user
        ).pack(side=LEFT,padx=5)

        Button(
            toolbar,
            text="✏ Edit User",
            width=15,
            command=self.edit_user
        ).pack(side=LEFT,padx=5)

        self.btn_block = Button(
            toolbar,
            text="🔒 Block / Unblock",
            width=18,
            command=self.toggle_status
        )

        self.btn_block.pack(side=LEFT,padx=5)

        Button(
            toolbar,
            text="🗑 Delete User",
            width=15,
            command=self.delete_user
        ).pack(side=LEFT,padx=5)

        Button(
            toolbar,
            text="🔄 Refresh",
            width=15,
            command=self.load_users
        ).pack(side=LEFT,padx=5)

        columns = (
            "id",
            "name",
            "username",
            "role",
            "status"
        )

        self.table = ttk.Treeview(
            self,
            columns=columns,
            show="headings",
            height=18
        )

        self.table.heading("id",text="ID")
        self.table.heading("name",text="Full Name")
        self.table.heading("username",text="Username")
        self.table.heading("role",text="Role")
        self.table.heading("status",text="Status")

        self.table.column("id",width=60)
        self.table.column("name",width=220)
        self.table.column("username",width=180)
        self.table.column("role",width=120)
        self.table.column("status",width=120)

        self.table.pack(
            fill=BOTH,
            expand=True,
            padx=15,
            pady=10
        )

        self.table.bind(
            "<<TreeviewSelect>>",
            self.select_user
        )




    def load_users(self):

        rows = DatabaseFunctions.get_all_users()

        print(rows)

        self.table.delete(*self.table.get_children())

        for row in rows:

            self.table.insert("", END, values=row)

    

    def toggle_status(self):

        if self.selected_id is None:

            messagebox.showwarning(

                "Warning",

                "Please select a user."

            )

            return

        status = DatabaseFunctions.get_user_status(
            self.selected_id
        )

        if status == "Active":

            DatabaseFunctions.update_user_status(
                self.selected_id,
                "Inactive"
            )

        else:

            DatabaseFunctions.update_user_status(
                self.selected_id,
                "Active"
            )

        self.load_users()


    def add_user(self):

        dialog = AddUserDialog(self)

        self.wait_window(dialog)

        self.load_users()


    def edit_user(self):

        if self.selected_id is None:

            messagebox.showwarning(

                "Warning",

                "Please select a user."

            )

            return

        dialog = EditUserDialog(

            self,

            self.selected_id

        )

        self.wait_window(dialog)

        self.load_users()


    def delete_user(self):

        if self.selected_id is None:

            messagebox.showwarning(
                "Warning",
                "Please select a user."
            )

            return

        answer = messagebox.askyesno(
            "Delete User",
            "Are you sure you want to delete this user?"
        )

        if not answer:
            return

        try:

            DatabaseFunctions.delete_user(
                self.selected_id
            )

            messagebox.showinfo(
                "Success",
                "User deleted successfully."
            )

            self.load_users()

            self.selected_id = None

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )