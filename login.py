from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
from database import cursor
import inventory
import session

APP_WIDTH = 1000
APP_HEIGHT = 600

root = Tk()
print("Window Created")

root.configure(bg="red")

root.title("DC STOCK MANAGER")

root.geometry(f"{APP_WIDTH}x{APP_HEIGHT}")

root.resizable(False, False)

screen_w = root.winfo_screenwidth()
screen_h = root.winfo_screenheight()

x = (screen_w - APP_WIDTH) // 2
y = (screen_h - APP_HEIGHT) // 2

root.geometry(f"{APP_WIDTH}x{APP_HEIGHT}+{x}+{y}")

# ============================================
# PART 2 - BACKGROUND IMAGE
# ============================================

bg_path = os.path.join("images", "logo_bg.jpg")

print("Image Path =", bg_path)

if os.path.exists(bg_path):

    print("Image Found")

    bg_image = Image.open(bg_path)

    bg_image = bg_image.resize(
        (APP_WIDTH, APP_HEIGHT),
        Image.LANCZOS
    )

    bg_photo = ImageTk.PhotoImage(bg_image)

    bg_label = Label(
        root,
        image=bg_photo
    )

    bg_label.image = bg_photo

    bg_label.place(
        x=0,
        y=0,
        relwidth=1,
        relheight=1
    )

else:

    print("Image NOT Found")

    root.configure(bg="#1B1B1B")


# ======================================
# THIS MUST BE THE LAST LINE OF FILE
# ======================================

print("Opening Window...")
# ============================================
# PART 3 - GLASS LOGIN CARD
# ============================================

card = Frame(
    root,
    bg="#202020",
    bd=0
)

card.place(
    relx=0.53,
    rely=0.50,
    anchor="center",
    width=360,
    height=550
)

# ----------------------------
# LOGIN TITLE
# ----------------------------

Label(
    card,
    text="DC STOCK MANAGER",
    font=("Segoe UI", 18, "bold"),
    fg="white",
    bg="#202020"
).pack(
    pady=(20,10)
)

Label(
    card,
    text="Inventory Management System",
    font=("Segoe UI",10),
    fg="#BBBBBB",
    bg="#202020"
).pack()

# ============================================
# PART 4 - LOGO + USERNAME + PASSWORD
# ============================================

# ----------------------------
# COMPANY LOGO
# ----------------------------

logo_path = os.path.join(
    "images",
    "logo.jpeg"
)

try:

    logo_img = Image.open(logo_path)

    logo_img = logo_img.resize(
        (110, 110),
        Image.LANCZOS
    )

    logo_photo = ImageTk.PhotoImage(
        logo_img
    )

    logo_label = Label(
        card,
        image=logo_photo,
        bg="#202020"
    )

    logo_label.image = logo_photo

    logo_label.pack(
        pady=10
    )

except Exception as e:

    print("Logo Error :", e)

    Label(
        card,
        text="LOGO",
        bg="#202020",
        fg="white",
        font=("Segoe UI",14,"bold")
    ).pack(
        pady=10
    )

# ----------------------------
# USERNAME
# ----------------------------

Label(
    card,
    text="Username",
    bg="#202020",
    fg="white",
    font=("Segoe UI",10)
).pack(
    anchor="w",
    padx=35,
    pady=(10,3)
)

username = Entry(
    card,
    font=("Segoe UI",11),
    relief=FLAT
)

username.pack(
    fill=X,
    padx=35,
    ipady=7
)

# ----------------------------
# PASSWORD
# ----------------------------

Label(
    card,
    text="Password",
    bg="#202020",
    fg="white",
    font=("Segoe UI",10)
).pack(
    anchor="w",
    padx=35,
    pady=(15,3)
)

password = Entry(
    card,
    show="*",
    font=("Segoe UI",11),
    relief=FLAT
)

password.pack(
    fill=X,
    padx=35,
    ipady=7
)


# ============================================
# PART 6 - LOGIN FUNCTION
# ============================================

def login():

    user = username.get().strip()

    pwd = password.get().strip()

    if user == "":

        messagebox.showwarning(
            "Warning",
            "Please enter username."
        )

        username.focus()

        return

    if pwd == "":

        messagebox.showwarning(
            "Warning",
            "Please enter password."
        )

        password.focus()

        return

    try:

        cursor.execute(

            """
            SELECT
                username,
                role
            FROM users
            WHERE
                username=%s
                AND password=%s
                AND status='ACTIVE'
            """,

            (
                user,
                pwd
            )

        )

        result = cursor.fetchone()

        if result:

                           

            session.CURRENT_USER = result[0]
            session.CURRENT_ROLE = result[1]
        

            root.destroy()

            inventory.main()

        else:

            messagebox.showerror(

                "Login Failed",

                "Invalid Username or Password."

            )

    except Exception as e:

        messagebox.showerror(

            "Database Error",

            str(e)

        )

# ============================================
# PART 5 - SHOW PASSWORD + BUTTONS
# ============================================

# ----------------------------
# SHOW PASSWORD
# ----------------------------

show_password = BooleanVar()

def toggle_password():

    if show_password.get():

        password.config(show="")

    else:

        password.config(show="*")


Checkbutton(

    card,

    text="Show Password",

    variable=show_password,

    command=toggle_password,

    bg="#202020",

    fg="white",

    activebackground="#202020",

    activeforeground="white",

    selectcolor="#202020",

    font=("Segoe UI",9)

).pack(

    anchor="w",

    padx=30,

    pady=12

)

# ----------------------------
# LOGIN BUTTON
# ----------------------------

Button(

    card,

    text="LOGIN",

    bg="#00A86B",

    fg="white",

    font=("Segoe UI",11,"bold"),

    cursor="hand2",

    relief=FLAT,

    activebackground="#00965F",

    activeforeground="white",

    command=lambda: login()

).pack(

    fill=X,

    padx=35,

    ipady=4,

    pady=(4,4)

)

# ----------------------------
# EXIT BUTTON
# ----------------------------

Button(

    card,

    text="EXIT",

    bg="#D9534F",

    fg="white",

    font=("Segoe UI",11,"bold"),

    cursor="hand2",

    relief=FLAT,

    activebackground="#C9302C",

    activeforeground="white",

    command=root.destroy

).pack(

    fill=X,

    padx=35,

    ipady=4

)

# ----------------------------
# ENTER KEY
# ----------------------------

root.bind(

    "<Return>",

    lambda event: login()

)

# ----------------------------
# FOOTER
# ----------------------------

Label(

    card,

    text="© TVP CREATIONS 2026",

    bg="#202020",

    fg="#BBBBBB",

    font=("Segoe UI",9)

).pack(

    side=BOTTOM,

    pady=15

)


root.mainloop()