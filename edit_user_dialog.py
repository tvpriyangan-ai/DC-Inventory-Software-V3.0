from tkinter import *
from tkinter import ttk
from tkinter import messagebox

from database_functions import DatabaseFunctions

class EditUserDialog(Toplevel):

    def __init__(

        self,

        master,

        user_id

    ):

        super().__init__(master)

        self.user_id = user_id

        self.title("Edit User")

        self.geometry("450x500")

        self.configure(bg="#242424")

        self.grab_set()

        self.create_variables()

        self.build_ui()

        self.load_user()


    def create_variables(self):

        self.full_name = StringVar()

        self.username = StringVar()

        self.password = StringVar()

        self.role = StringVar()

        self.status = StringVar()

    def load_user(self):

        row = DatabaseFunctions.get_user_by_id(

            self.user_id

        )

        self.full_name.set(row[1])

        self.username.set(row[2])

        self.password.set(row[3])

        self.role.set(row[4])

        self.status.set(row[5])    
        

    def save_user(self):

        DatabaseFunctions.update_user(

            self.user_id,

            self.full_name.get(),

            self.username.get(),

            self.password.get(),

            self.role.get(),

            self.status.get()

        )

        messagebox.showinfo(

            "Success",

            "User Updated."

        )

        self.destroy()    


    def build_ui(self):

        Label(

            self,

            text="EDIT USER",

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

            text="UPDATE USER",

            bg="#28A745",

            fg="white",

            font=("Segoe UI",11,"bold"),

            command=self.save_user

        ).pack(fill=X,ipady=8)    