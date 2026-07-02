from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk

import style
from sidebar import Sidebar

# ===============================
# MAIN WINDOW
# ===============================

root = Tk()

root.title("DC STOCK MANAGER PRO")

root.geometry("1400x800")

root.configure(bg=style.BG)

root.state("zoomed")


# ===============================
# CURRENT USER
# ===============================

current_user = "Admin"

current_role = "ADMIN"


# ===============================
# HEADER
# ===============================

header = Frame(

    root,

    bg=style.CARD,

    height=80

)

header.pack(

    fill=X

)

header.pack_propagate(False)


# ===============================
# COMPANY LOGO
# ===============================

logo_img = Image.open("logo_v2.jpeg")

logo_img = logo_img.resize((60,60))

logo_photo = ImageTk.PhotoImage(logo_img)


logo = Label(

    header,

    image=logo_photo,

    bg=style.CARD

)

logo.pack(

    side=LEFT,

    padx=15

)


# ===============================
# TITLE
# ===============================

Label(

    header,

    text="DC STOCK MANAGER",

    bg=style.CARD,

    fg="white",

    font=style.TITLE_FONT

).pack(

    side=LEFT

)


# ===============================
# SEARCH
# ===============================

search_box = Entry(

    header,

    font=("Arial",12),

    width=35

)

search_box.pack(

    side=RIGHT,

    padx=15

)


Button(

    header,

    text="SEARCH",

    bg=style.BLUE,

    fg="white",

    font=style.BUTTON_FONT,

    width=12

).pack(

    side=RIGHT

)


# ===============================
# WELCOME
# ===============================

welcome = Label(

    header,

    text=f"Welcome : {current_user} ({current_role})",

    bg=style.CARD,

    fg=style.GREEN,

    font=style.SUB_FONT

)

welcome.pack(

    side=RIGHT,

    padx=25

)



# ===============================
# BODY
# ===============================

body = Frame(
    root,
    bg=style.BG
)

body.pack(
    fill=BOTH,
    expand=True
)

# ===============================
# SIDEBAR
# ===============================

sidebar = Sidebar(body)

sidebar.pack(
    side=LEFT,
    fill=Y
)

# ===============================
# MAIN AREA
# ===============================

main = Frame(
    body,
    bg=style.BG
)

main.pack(
    side=LEFT,
    fill=BOTH,
    expand=True,
    padx=15,
    pady=15
)

# ===============================
# DASHBOARD TITLE
# ===============================

Label(
    main,
    text="Dashboard",
    bg=style.BG,
    fg="white",
    font=("Arial",24,"bold")
).pack(
    anchor="w"
)

Label(
    main,
    text="Inventory Overview",
    bg=style.BG,
    fg=style.GRAY,
    font=("Arial",11)
).pack(
    anchor="w",
    pady=(0,20)
)

# ===============================
# CARD FRAME
# ===============================

card_frame = Frame(
    main,
    bg=style.BG
)

card_frame.pack(
    fill=X
)

# ===============================
# CARD FUNCTION
# ===============================

def create_card(parent,title,value,color):

    card=Frame(
        parent,
        bg=style.CARD,
        width=240,
        height=130,
        highlightbackground=color,
        highlightthickness=2
    )

    card.pack(
        side=LEFT,
        padx=12
    )

    card.pack_propagate(False)

    Label(
        card,
        text=title,
        bg=style.CARD,
        fg=style.GRAY,
        font=("Arial",11,"bold")
    ).pack(
        pady=(18,5)
    )

    Label(
        card,
        text=value,
        bg=style.CARD,
        fg="white",
        font=("Arial",30,"bold")
    ).pack()

    return card

# ===============================
# DASHBOARD CARDS
# ===============================

create_card(
    card_frame,
    "Total Products",
    "0",
    style.GREEN
)

create_card(
    card_frame,
    "Total Stock",
    "0",
    style.BLUE
)

create_card(
    card_frame,
    "Low Stock",
    "0",
    style.ORANGE
)

create_card(
    card_frame,
    "Out Of Stock",
    "0",
    style.RED
)

# ===============================
# SPACE
# ===============================

Frame(
    main,
    bg=style.BG,
    height=25
).pack()

# ===============================
# RECENT ACTIVITY
# ===============================

activity = Frame(
    main,
    bg=style.CARD
)

activity.pack(
    fill=BOTH,
    expand=True
)

Label(
    activity,
    text="Recent Activities",
    bg=style.CARD,
    fg="white",
    font=("Arial",18,"bold")
).pack(
    anchor="w",
    padx=20,
    pady=15
)

activity_box = Listbox(
    activity,
    bg="#252525",
    fg="white",
    font=("Consolas",11),
    bd=0,
    highlightthickness=0
)

activity_box.pack(
    fill=BOTH,
    expand=True,
    padx=20,
    pady=(0,20)
)

activity_box.insert(END,"System Started...")
activity_box.insert(END,"Waiting for Activities...")

# ===============================
# STATUS BAR
# ===============================

status_bar = Label(
    root,
    text="DC STOCK MANAGER PRO V2 | Ready",
    bg="#111111",
    fg="white",
    anchor="w",
    padx=15,
    font=style.STATUS_FONT
)

status_bar.pack(fill=X, side=BOTTOM)


# ===============================
# DASHBOARD UPDATE FUNCTIONS
# ===============================

def update_dashboard():

    """
    Later we will connect MySQL here.

    This function will update:
        • Total Products
        • Total Stock
        • Low Stock
        • Out Of Stock
    """

    pass


# ===============================
# SEARCH
# ===============================

def search_products():

    keyword = search_box.get().strip()

    if keyword == "":
        status_bar.config(
            text="Ready"
        )
        return

    status_bar.config(
        text=f"Searching : {keyword}"
    )

    # Later connect MySQL


# Search Button command

for widget in header.winfo_children():

    if isinstance(widget, Button):
        widget.config(command=search_products)


# ===============================
# SIDEBAR EVENTS
# ===============================

def menu_clicked(menu_name):

    status_bar.config(
        text=f"Selected : {menu_name}"
    )


# Later we will connect sidebar buttons.


# ===============================
# START DASHBOARD
# ===============================

def start_dashboard():

    update_dashboard()

    root.deiconify()


# ===============================
# MAIN
# ===============================

if __name__ == "__main__":

    start_dashboard()

    root.mainloop()