from tkinter import *
from tkinter import ttk
from tkinter import messagebox

from database_functions import DatabaseFunctions


class AddUserDialog(Toplevel):
    def __init__(self, master):

        super().__init__(master)

        self.title("Add User")

        self.geometry("450x480")

        self.configure(bg="#242424")

        self.resizable(False, False)

        self.grab_set()

        self.focus_force()

        self.center_window()

        self.create_variables()

        self.build_ui()
    def create_variables(self):

        self.full_name = StringVar()

        self.username = StringVar()

        self.password = StringVar()

        self.role = StringVar(value="User")

        self.status = StringVar(value="Active")


    def center_window(self):

        self.update_idletasks()

        w = 450

        h = 480

        sw = self.winfo_screenwidth()

        sh = self.winfo_screenheight()

        x = (sw // 2) - (w // 2)

        y = (sh // 2) - (h // 2)

        self.geometry(f"{w}x{h}+{x}+{y}")

    def build_ui(self):

        Label(

            self,

            text="ADD USER",

            bg="#242424",

            fg="white",

            font=("Segoe UI",18,"bold")

        ).pack(pady=15)

        frame = Frame(

            self,

            bg="#242424"

        )

        frame.pack(fill=BOTH, expand=True, padx=25)

        Label(frame,text="Full Name",bg="#242424",fg="white").pack(anchor="w")

        Entry(
            frame,
            textvariable=self.full_name
        ).pack(fill=X,pady=(5,12))


        Label(frame,text="Username",bg="#242424",fg="white").pack(anchor="w")

        Entry(
            frame,
            textvariable=self.username
        ).pack(fill=X,pady=(5,12))

        Label(frame,text="Password",bg="#242424",fg="white").pack(anchor="w")

        Entry(
            frame,
            textvariable=self.password,
            show="*"
        ).pack(fill=X,pady=(5,12))



        Label(frame,text="Role",bg="#242424",fg="white").pack(anchor="w")

        ttk.Combobox(

            frame,

            textvariable=self.role,

            state="readonly",

            values=[

                "Admin",

                "User"

            ]

        ).pack(fill=X,pady=(5,12))



        Label(frame,text="Status",bg="#242424",fg="white").pack(anchor="w")

        ttk.Combobox(

            frame,

            textvariable=self.status,

            state="readonly",

            values=[

                "Active",

                "Inactive"

            ]

        ).pack(fill=X,pady=(5,20))



        Button(

            frame,

            text="SAVE USER",

            bg="#28A745",

            fg="white",

            font=("Segoe UI",11,"bold"),

            command=self.save_user

        ).pack(fill=X,ipady=8)



    def save_user(self):

        DatabaseFunctions.add_user(

            self.full_name.get(),

            self.username.get(),

            self.password.get(),

            self.role.get(),

            self.status.get()

        )

        messagebox.showinfo(

            "Success",

            "User Added Successfully."

        )

        self.destroy()