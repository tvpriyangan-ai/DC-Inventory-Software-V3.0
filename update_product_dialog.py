from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter import filedialog

from PIL import Image, ImageTk

import os

from database_functions import DatabaseFunctions

class UpdateProductDialog(Toplevel):
    def __init__(self, master, product_id):

        super().__init__(master)

        self.master = master

        self.product_id = product_id

        self.image_path = ""

        self.title("Update Product")

        self.geometry("700x720")

        self.resizable(False, False)

        self.configure(bg="#2B2B2B")

        self.grab_set()

        self.focus_force()

        self.center_window()

        self.create_variables()

        self.build_ui()

        self.load_product()

    def create_variables(self):

        self.category = StringVar()

        self.product = StringVar()

        self.condition = StringVar()

        self.price = StringVar()

        self.stock = StringVar()

        self.created_by = StringVar()

    def center_window(self):

        self.update_idletasks()

        w = 700

        h = 720

        sw = self.winfo_screenwidth()

        sh = self.winfo_screenheight()

        x = (sw // 2) - (w // 2)

        y = (sh // 2) - (h // 2)

        self.geometry(f"{w}x{h}+{x}+{y}")    

    def build_ui(self):

        Label(
            self,
            text="UPDATE PRODUCT",
            bg="#2B2B2B",
            fg="white",
            font=("Arial",18,"bold")
        ).pack(
            pady=15
        )

        form = Frame(
            self,
            bg="#2B2B2B"
        )

        form.pack(
            fill=BOTH,
            expand=True,
            padx=20
        )

        Label(
            form,
            text="Category",
            bg="#2B2B2B",
            fg="white"
        ).pack(anchor="w")

        self.cmb_category = ttk.Combobox(

            form,

            textvariable=self.category,

            state="readonly",

            values=[

                "CCTV",

                "Accessories",

                "Power Supply",

                "Hard Disk",

                "Networking",

                "Monitor",

                "SD Cards",

                "Cables"

            ]

        )

        self.cmb_category.pack(

            fill=X,

            pady=(5,12)

        )

        Label(

            form,

            text="Product Name",

            bg="#2B2B2B",

            fg="white"

        ).pack(anchor="w")

        Entry(

            form,

            textvariable=self.product,

            font=("Arial",11)

        ).pack(

            fill=X,

            pady=(5,12)

        )

        Label(

            form,

            text="Condition",

            bg="#2B2B2B",

            fg="white"

        ).pack(anchor="w")

        ttk.Combobox(

            form,

            textvariable=self.condition,

            state="readonly",

            values=[

                "New",

                "Used"

            ]

        ).pack(

            fill=X,

            pady=(5,12)

        )

        Label(

            form,

            text="Price",

            bg="#2B2B2B",

            fg="white"

        ).pack(anchor="w")

        Entry(

            form,

            textvariable=self.price,

            font=("Arial",11)

        ).pack(

            fill=X,

            pady=(5,12)

        )

        Label(

            form,

            text="Stock Quantity",

            bg="#2B2B2B",

            fg="white"

        ).pack(anchor="w")

        Entry(

            form,

            textvariable=self.stock,

            font=("Arial",11)

        ).pack(

            fill=X,

            pady=(5,12)

        )

        Label(

            form,

            text="Created By",

            bg="#2B2B2B",

            fg="white"

        ).pack(anchor="w")

        Entry(

            form,

            textvariable=self.created_by,

            font=("Arial",11)

        ).pack(

            fill=X,

            pady=(5,12)

        )

        self.preview = Label(

            form,

            text="No Image",

            bg="white",

            relief="solid",

            width=28,

            height=10

        )

        self.preview.pack(

            pady=15

        )

        image_frame = Frame(
            form,
            bg="#2B2B2B"
        )

        image_frame.pack(
            fill=X,
            pady=10
        )

        Button(

            image_frame,

            text="📂 Browse Image",

            width=18,

            command=self.browse_image

        ).pack(
            side=LEFT
        )

        self.lbl_image = Label(

            image_frame,

            text="No Image Selected",

            bg="#2B2B2B",

            fg="white"

        )

        self.lbl_image.pack(

            side=LEFT,

            padx=15

        )

        button_frame = Frame(

            self,

            bg="#2B2B2B"

        )

        button_frame.pack(

            fill=X,

            pady=15

        )

        Button(

            button_frame,

            text="💾 UPDATE",

            bg="#28A745",

            fg="white",

            font=("Arial",11,"bold"),

            width=18,

            command=self.update_product

        ).pack(

            side=LEFT,

            padx=30

        )

        Button(

            button_frame,

            text="❌ CANCEL",

            bg="#DC3545",

            fg="white",

            font=("Arial",11,"bold"),

            width=18,

            command=self.destroy

        ).pack(

            side=RIGHT,

            padx=30

        )
    def browse_image(self):

        filename = filedialog.askopenfilename(

            title="Select Product Image",

            filetypes=[

                ("Image Files","*.jpg *.jpeg *.png *.webp")

            ]

        )

        if filename == "":

            return

        self.image_path = filename

        self.lbl_image.config(

            text=os.path.basename(filename),

            fg="green"

        )

        img = Image.open(filename)

        img.thumbnail((220,220))

        self.preview_img = ImageTk.PhotoImage(img)

        self.preview.config(

            image=self.preview_img,

            text=""

        )



    # ======================================
    # LOAD PRODUCT
    # ======================================

    def load_product(self):

        row = DatabaseFunctions.get_product_by_id(
            self.product_id
        )

        if row is None:

            messagebox.showerror(
                "Error",
                "Product not found."
            )

            self.destroy()

            return

        self.category.set(row[1])

        self.product.set(row[2])

        self.condition.set(row[3])

        self.price.set(row[4])

        self.stock.set(row[5])

        self.created_by.set(row[6])

        self.image_path = row[7]


        if self.image_path:

            try:

                self.lbl_image.config(

                    text=os.path.basename(self.image_path),

                    fg="green"

                )

                img = Image.open(
                    self.image_path
                )

                img.thumbnail(
                    (220,220)
                )

                self.preview_img = ImageTk.PhotoImage(
                    img
                )

                self.preview.config(

                    image=self.preview_img,

                    text=""

                )

            except:

                self.preview.config(

                    image="",

                    text="No Image"

                )

        else:

            self.preview.config(

                image="",

                text="No Image"

            )

    # ======================================
    # UPDATE PRODUCT
    # ======================================

    def update_product(self):

        if self.product.get().strip() == "":

            messagebox.showwarning(
                "Warning",
                "Please enter Product Name."
            )

            return

        if self.price.get().strip() == "":

            messagebox.showwarning(
                "Warning",
                "Please enter Product Price."
            )

            return

        if self.stock.get().strip() == "":

            messagebox.showwarning(
                "Warning",
                "Please enter Stock Quantity."
            )

            return

        try:

            DatabaseFunctions.update_product(

                self.product_id,

                self.category.get(),

                self.product.get(),

                self.condition.get(),

                float(self.price.get()),

                int(self.stock.get()),

                self.created_by.get(),

                self.image_path

            )

            DatabaseFunctions.log_activity(

                "Admin",

                f"Updated Product : {self.product.get()}"

            )

            messagebox.showinfo(

                "Success",

                "Product updated successfully."

            )

            self.destroy()

        except ValueError:

            messagebox.showerror(

                "Input Error",

                "Price and Stock must be numeric."

            )

        except Exception as e:

            messagebox.showerror(

                "Database Error",

                str(e)

            )  

            
                  

