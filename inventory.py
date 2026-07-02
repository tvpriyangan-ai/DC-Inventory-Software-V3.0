# ==========================================
# DC STOCK MANAGER
# inventory.py
# ==========================================

from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

import style

from tree_menu import InventoryTree
from product_manager import ProductManager
from database_functions import DatabaseFunctions
from user_management import UserManagement
from datetime import datetime

today = datetime.now().strftime("%d %b %Y")
time_now = datetime.now().strftime("%I:%M %p")


class Inventory(Frame):

    def __init__(self, master):

        super().__init__(master, bg=style.BG)
        self.master = master

        self.pack(fill=BOTH, expand=True)

        self.build_header()

        self.build_body()
        

        self.build_status()

    def set_product_manager(self, manager):

        self.manager = manager
    # ==================================
    # HEADER
    # ==================================

    def build_header(self):

        header = Frame(
            self,
            bg=style.CARD,
            height=70
        )

        header.pack(fill=X)

        header.pack_propagate(False)

        try:

            img = Image.open("logo_v2.jpeg")

            img = img.resize((60,60))

            self.logo = ImageTk.PhotoImage(img)

            Label(
                header,
                image=self.logo,
                bg=style.CARD
            ).pack(
                side=LEFT,
                padx=12
            )

        except:
            pass


        Label(

            header,

            text="DC STOCK MANAGER",

            bg=style.CARD,

            fg="white",

            font=("CASTELLAR",24,"bold")

        ).pack(

            side=LEFT

        )

        menu = Frame(
            header,
            bg=style.CARD
        )

        menu.pack(
            side=RIGHT,
            padx=15
        )

        Button(

            menu,

            text="👥 Users",

            bg="#2E8B57",

            fg="white",

            font=("Segoe UI",10,"bold"),

            relief=FLAT,

            cursor="hand2",

            command=self.open_users

        ).pack(

            side=LEFT,

            padx=5

        )
        # self.search_var = StringVar()

        # Entry(

        #     header,

        #     textvariable=self.search_var,

        #     width=35,

        #     font=("Arial",11)

        # ).pack(

        #     side=RIGHT,

        #     padx=10

        # )


        # Button(

        #     header,

        #     text="SEARCH",

        #     bg=style.BLUE,

        #     fg="white",

        #     width=12,

        #     command=self.search_product

        # ).pack(

        #     side=RIGHT

        # )


    # ==================================
    # BODY
    # ==================================

    def build_body(self):

        body = Frame(
            self,
            bg=style.BG
        )

        body.pack(
            fill=BOTH,
            expand=True
        )


        
# -------------------------
# LEFT PANEL
# -------------------------

        left = Frame(
            body,
            bg="#2B2B2B",
            width=340,
            height=700,
            bd=0,
            highlightthickness=1,
            highlightbackground="#3B3B3B"
        )

        left.pack(
            side=LEFT,
            fill=Y,
            padx=(10,5),
            pady=10
        )

        left.pack_propagate(False)
        

        Label(
            left,
            text="📂 Categories",

            bg="#2B2B2B",

            fg="#4FC3F7",

            font=("Segoe UI", 16, "bold")

        ).pack(

            pady=(18,5)
        )


        
       
       




        tree_card = Frame(

            left,

            bg="#F7F9FC",

            bd=1,

            relief="solid",

            highlightbackground="#D8E3F0",

            highlightthickness=1

        )

        tree_card.pack(
            fill=BOTH,
            expand=True,
            padx=15,
            pady=(8, 15)
        )

        
        Label(
            tree_card,
            text="PRODUCT CATEGORIES",
            bg="#ECEFF4",
            fg="#2C3E50",
            font=("Segoe UI",10,"bold")
        ).pack(fill=X, pady=5)


        self.tree = InventoryTree(tree_card)
        print("InventoryTree Created")

        self.tree.pack(

            fill=BOTH,

            expand=True,

            padx=2,

            pady=2

        )

        footer = Label(
            tree_card,
            text="© TVP Creations | 2026",
            bg="white",
            fg="gray",
            font=("Segoe UI", 9)
        )

        footer.pack(side=BOTTOM, pady=8)



        # -------------------------
        # RIGHT PANEL
        # -------------------------

        right = Frame(

            body,

            bg=style.BG

        )

        right.pack(
            side=LEFT,
            fill=BOTH,
            expand=True
        )

        # ===================================
        # WELCOME CARD
        # ===================================

        welcome = Frame(

            right,

            bg="#2F3542",

            height=60,

            bd=1,

            highlightbackground="#4FC3F7",

            highlightthickness=1

        )

        welcome.pack(

            fill=X,

            padx=20,

            pady=(8))
        welcome.pack_propagate(False)


        # ==========================
        # LEFT
        # ==========================

        left_info = Frame(welcome, bg="#2F3542")
        welcome.grid_columnconfigure(0, weight=3)
        left_info.grid(row=0, column=0, sticky="w", padx=20, pady=8)


        Label(
            left_info,
            text="👋 Welcome Admin",
            bg="#2F3542",
            fg="#4FC3F7",
            font=("Segoe UI",16,"bold")
        ).pack(anchor="w")

        # Label(
        #     left_info,
        #     text="Inventory Administrator",
        #     bg="#2F3542",
        #     fg="#B0BEC5",
        #     font=("Segoe UI",10)
        # ).pack(anchor="w", pady=(3,0))

        # ==========================
        # MIDDLE
        # ==========================

        middle_info = Frame(welcome, bg="#2F3542")
        welcome.grid_columnconfigure(1, weight=1)
        middle_info.grid(row=0, column=1)

        Label(
            middle_info,
            text="🟢 Online",
            bg="#2F3542",
            fg="#2ECC71",
            font=("Segoe UI",12,"bold")
        ).pack(anchor="center")
        middle_info.pack(
            side=LEFT,
            expand=True,
            padx=8
        )

        # ==========================
        # RIGHT
        # ==========================

        right_info = Frame(welcome, bg="#2F3542")
        right_info.pack(side=RIGHT)
        right_info.grid(row=0, column=2, sticky="e", padx=20)

        Label(
            right_info,
            text="📅 " + today,
            bg="#2F3542",
            fg="white",
            font=("Segoe UI",10)
        ).pack(anchor="e")

        Label(
            right_info,
            text="🕒 " + time_now,
            bg="#2F3542",
            fg="white",
            font=("Segoe UI",10)
        ).pack(anchor="e")

        print("Left panel created")
        print("Tree children:", self.tree.get_children())
        content = Frame(

            right,

            bg=style.BG

        )

        content.pack(

            fill=BOTH,

            expand=True

        )

        self.manager = ProductManager(content)

        self.manager.pack(

            fill=BOTH,

            expand=True

        )
        self.tree.set_product_manager(self.manager)

    def open_users(self):


        #UserManagement(self.master)

        
        try:

            UserManagement(self.master)

            print("Window Created")

        except Exception as e:

            print("ERROR:", e)

            import traceback
            traceback.print_exc()








    def logout(self):

        answer = messagebox.askyesno(

            "Logout",

            "Do you want to logout?"

        )

        if not answer:

            return

        self.master.destroy()

        import login

        login.main()

        



    # ==================================
    # STATUS BAR
    # ==================================

    def build_status(self):

        self.status = Label(

            self,

            text="Ready",

            bg="#111111",

            fg="white",

            anchor="w",

            padx=15,

            font=("Arial",10)

        )

        self.status.pack(

            fill=X,

            side=BOTTOM

        )
        
        
    # ==================================
    # SEARCH
    # ==================================

    def search_product(self):

        keyword = self.search_var.get().strip()

        if keyword == "":

            self.manager.refresh_products()

            self.status.config(
                text="All Products Loaded"
            )

            return

        try:

            rows = DatabaseFunctions.search_product(keyword)

            self.manager.load_table(rows)

            self.status.config(

                text=f"{len(rows)} Product(s) Found"

            )

        except Exception as e:

            messagebox.showerror(

                "Search Error",

                str(e)

            )



    def refresh(self):

        self.manager.refresh_products()

        self.status.config(

            text="Inventory Refreshed"

        )






    

    def open_users(self):
        print("Users Button Clicked")
        UserManagement(self.master)



    # ==================================
    # START
    # ==================================

    def start(self):

        

        self.refresh()



# ==========================================
# MAIN FUNCTION
# ==========================================

def main():

    root = Tk()

    root.title("DC STOCK MANAGER")

    root.state("zoomed")

    root.configure(bg=style.BG)

    app = Inventory(root)

    app.start()

    root.mainloop()

# ==========================================
# RUN
# ==========================================

if __name__ == "__main__":

    main()