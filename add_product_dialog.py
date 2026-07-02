from tkinter import *
from tkinter import ttk, filedialog, messagebox

from PIL import Image, ImageTk

import shutil
import os

from database_functions import DatabaseFunctions


class AddProductDialog(Toplevel):

    def __init__(self, parent):

        super().__init__(parent)

        self.parent = parent

        self.title("Add Product")

        self.geometry("500x750")

        self.resizable(True, True)

        self.image_path = ""

        self.preview_img = None

        self.build_ui()

    def build_ui(self):

        Label(
            self,
            text="ADD NEW PRODUCT",
            font=("Arial", 18, "bold")
        ).pack(pady=15)

        # ----------------------------
        # VARIABLES
        # ----------------------------

        self.category = StringVar(value="CCTV")

        self.product = StringVar()

        self.condition = StringVar(value="New")

        self.price = StringVar()

        self.stock = StringVar()

        self.created = StringVar(value="Admin")

    # ----------------------------
    # CATEGORY
    # ----------------------------

        Label(
            self,
            text="Category"
        ).pack(
            anchor="w",
            padx=20
        )

        self.category_box = ttk.Combobox(
            self,
            textvariable=self.category,
            state="readonly",
            values=[
                "CCTV",
                "Hard Disk",
                "Accessories",
                "Networking",
                "Monitor",
                "Power Supply",
                "SD Cards",
                "Cables"
            ]
        )

        self.category_box.pack(
            fill=X,
            padx=20,
            pady=5
        )
        
       

     
    # ----------------------------
    # PRODUCT NAME
    # ----------------------------

        Label(
            self,
            text="Product Name"
        ).pack(
            anchor="w",
            padx=20
        )

        Entry(
            self,
            textvariable=self.product
        ).pack(
            fill=X,
            padx=20,
            pady=5
        )

    # ----------------------------
    # CONDITION
    # ----------------------------

        Label(
            self,
            text="Condition"
        ).pack(
            anchor="w",
            padx=20
        )

        ttk.Combobox(
            self,
            textvariable=self.condition,
            state="readonly",
            values=[
                "New",
                "Used"
            ]
        ).pack(
            fill=X,
            padx=20,
            pady=5
        )

        # ----------------------------
        # PRICE
        # ----------------------------

        Label(
            self,
            text="Price (Rs)"
        ).pack(
            anchor="w",
            padx=20
        )

        Entry(
            self,
            textvariable=self.price
        ).pack(
            fill=X,
            padx=20,
            pady=5
        )

        # ----------------------------
        # STOCK
        # ----------------------------

        Label(
            self,
            text="Stock Quantity"
        ).pack(
            anchor="w",
            padx=20
        )

        Entry(
            self,
            textvariable=self.stock
        ).pack(
            fill=X,
            padx=20,
            pady=5
        )

        # ----------------------------
        # CREATED BY
        # ----------------------------

        Label(
            self,
            text="Created By"
        ).pack(
            anchor="w",
            padx=20
        )

        Entry(
            self,
            textvariable=self.created
        ).pack(
            fill=X,
            padx=20,
            pady=5
        )    


    # ----------------------------
    # PRODUCT IMAGE
    # ----------------------------

        Label(
            self,
            text="Product Image"
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 0)
        )

        image_frame = Frame(self)

        image_frame.pack(
            fill=X,
            padx=20,
            pady=5
        )

        Button(
            image_frame,
            text="📂 Browse Image",
            command=self.browse_image
        ).pack(side=LEFT)

        self.image_name = Label(
            image_frame,
            text="No Image Selected",
            fg="gray"
        )

        self.image_name.pack(
            side=LEFT,
            padx=15
        )

        # ----------------------------
        # IMAGE PREVIEW
        # ----------------------------

        preview_frame = Frame(
            self,
            width=150,
            height=150,
            bd=1,
            relief="solid"
        )

        preview_frame.pack(pady=15)

        preview_frame.pack_propagate(False)

        self.preview = Label(
            preview_frame,
            text="No Image"
        )

        self.preview.pack(expand=True)
        button_frame = Frame(self)
        button_frame.pack(pady=10)
        Button(
            button_frame,
            text="💾 SAVE PRODUCT",
            bg="#28A745",
            fg="white",
            font=("Arial",11,"bold"),
            width=18,
            command=self.save_product
        ).grid(row=0, column=0, padx=5)

        Button(
            button_frame,
            text="🧹 Clear",
            width=12,
            command=self.clear_form
        ).grid(row=0, column=1, padx=5)

        Button(
            button_frame,
            text="❌ Cancel",
            width=12,
            command=self.cancel
        ).grid(row=0, column=2, padx=5)

        # ======================================
    # BROWSE IMAGE
    # ======================================

    def browse_image(self):

        filename = filedialog.askopenfilename(
            title="Select Product Image",
            filetypes=[
                ("Image Files", "*.jpg *.jpeg *.png *.webp")
            ]
        )

        if filename == "":
            return

        os.makedirs("images", exist_ok=True)

        new_name = os.path.basename(filename)

        destination = os.path.join(
            "images",
            new_name
        )

        # Prevent SameFileError
        if os.path.abspath(filename) != os.path.abspath(destination):
            shutil.copy(filename, destination)

        self.image_path = destination

        self.image_name.config(
            text=new_name,
            fg="green"
        )

        img = Image.open(destination)

        img.thumbnail((220,220))

        self.preview_img = ImageTk.PhotoImage(img)

        self.preview.config(
            image=self.preview_img,
            text=""
        )


    # ======================================
    # CLEAR FORM
    # ======================================

    def clear_form(self):

        self.category.set("CCTV")

        self.product.set("")

        self.condition.set("New")

        self.price.set("")

        self.stock.set("")

        self.created.set("Admin")

        self.image_path = ""

        self.image_name.config(
            text="No Image Selected",
            fg="gray"
        )

        self.preview.config(
            image="",
            text="No Image"
        )

        self.preview.image = None


    # ======================================
    # CANCEL
    # ======================================

    def cancel(self):

        self.destroy()
    
        # ======================================
    # SAVE PRODUCT
    # ======================================

    def save_product(self):

        # Product Name Validation
        if self.product.get().strip() == "":

            messagebox.showwarning(
                "Warning",
                "Please enter Product Name."
            )

            return

        # Price Validation
        if self.price.get().strip() == "":

            messagebox.showwarning(
                "Warning",
                "Please enter Product Price."
            )

            return

        # Stock Validation
        if self.stock.get().strip() == "":

            messagebox.showwarning(
                "Warning",
                "Please enter Stock Quantity."
            )

            return

        try:

            DatabaseFunctions.add_product(

                self.category.get(),

                self.product.get(),

                self.condition.get(),

                float(self.price.get()),

                int(self.stock.get()),

                self.created.get(),

                self.image_path

            )

            DatabaseFunctions.log_activity(
                "Admin",

                f"Added Product : {self.product.get()}"

            )

            messagebox.showinfo(

                "Success",

                "Product added successfully."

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


        

if __name__ == "__main__":

    root = Tk()

    root.withdraw()

    AddProductDialog(root)

    root.mainloop()