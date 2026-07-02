from tkinter import *
from tkinter import ttk
from tkinter import messagebox

from database_functions import DatabaseFunctions
import session

class StockUpdateDialog(Toplevel):

    def __init__(self, master, product_id):

        super().__init__(master)

        self.master = master

        self.product_id = product_id

        self.title("Stock Update")

        self.geometry("450x420")

        self.configure(bg="#2B2B2B")

        self.resizable(False, False)

        self.grab_set()

        self.focus_force()

        self.center_window()

        self.create_variables()

        self.build_ui()

        self.load_product()

    def create_variables(self):

        self.product_name = StringVar()

        self.current_stock = IntVar()

        self.quantity = IntVar(value=1)

        self.operation = StringVar(value="IN")
 
    def center_window(self):

        self.update_idletasks()

        width = 450

        height = 420

        screen_width = self.winfo_screenwidth()

        screen_height = self.winfo_screenheight()

        x = (screen_width // 2) - (width // 2)

        y = (screen_height // 2) - (height // 2)

        self.geometry(
            f"{width}x{height}+{x}+{y}"
        )

    # =====================================
    # BUILD UI
    # =====================================

    def build_ui(self):

        Label(

            self,

            text="📦 STOCK UPDATE",

            bg="#2B2B2B",

            fg="white",

            font=("Arial",18,"bold")

        ).pack(

            pady=15

        )

        body = Frame(

            self,

            bg="#2B2B2B"

        )

        body.pack(

            fill=BOTH,

            expand=True,

            padx=25

        )
               
        Label(

            body,

            text="Product",

            bg="#2B2B2B",

            fg="white",

            font=("Arial",10,"bold")

        ).pack(anchor="w")

        Entry(

            body,

            textvariable=self.product_name,

            state="readonly",

            font=("Arial",11)

        ).pack(

            fill=X,

            pady=(5,15)

        )
        Label(

            body,

            text="Current Stock",

            bg="#2B2B2B",

            fg="white",

            font=("Arial",10,"bold")

        ).pack(anchor="w")

        Entry(

            body,

            textvariable=self.current_stock,

            state="readonly",

            justify="center",

            font=("Arial",12,"bold")

        ).pack(

            fill=X,

            pady=(5,15)

        )


        Label(

            body,

            text="Quantity",

            bg="#2B2B2B",

            fg="white",

            font=("Arial",10,"bold")

        ).pack(anchor="w")

        Spinbox(

            body,

            from_=1,

            to=10000,

            textvariable=self.quantity,

            font=("Arial",11)

        ).pack(

            fill=X,

            pady=(5,20)

        )

        Label(

            body,

            text="Operation",

            bg="#2B2B2B",

            fg="white",

            font=("Arial",10,"bold")

        ).pack(anchor="w")

        Radiobutton(

            body,

            text="📥 Stock IN",

            variable=self.operation,

            value="IN",

            bg="#2B2B2B",

            fg="white",

            selectcolor="#2B2B2B"

        ).pack(

            anchor="w",

            pady=3

        )

        Radiobutton(

            body,

            text="📤 Stock OUT",

            variable=self.operation,

            value="OUT",

            bg="#2B2B2B",

            fg="white",

            selectcolor="#2B2B2B"

        ).pack(

            anchor="w",

            pady=3

        )
        
        # =====================================
        # BUTTONS
        # =====================================

        button_frame = Frame(
            self,
            bg="#2B2B2B"
        )

        button_frame.pack(
            fill=X,
            pady=20
        )

        Button(

            button_frame,

            text="💾 SAVE",

            bg="#28A745",

            fg="white",

            font=("Arial",11,"bold"),

            width=15,

            command=self.save_stock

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

            width=15,

            command=self.destroy

        ).pack(

            side=RIGHT,

            padx=30

        )

    # =====================================
    # LOAD PRODUCT
    # =====================================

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

        self.product_name.set(row[2])

        self.current_stock.set(row[5])

    # =====================================
    # SAVE STOCK
    # =====================================

    def save_stock(self):

        try:

            qty = int(self.quantity.get())

            current = int(self.current_stock.get())

            if qty <= 0:

                messagebox.showwarning(

                    "Warning",

                    "Quantity must be greater than zero."

                )

                return

            # -------------------------
            # STOCK IN
            # -------------------------

            if self.operation.get() == "IN":

                new_stock = current + qty

            # -------------------------
            # STOCK OUT
            # -------------------------

            else:

                if qty > current:

                    messagebox.showerror(

                        "Stock Error",

                        "Not enough stock available."

                    )

                    return

                new_stock = current - qty

            # -------------------------
            # DATABASE UPDATE
            # -------------------------

            DatabaseFunctions.update_stock(

                self.product_id,

                new_stock

            )

            # -------------------------
            # ACTIVITY LOG
            # -------------------------

            DatabaseFunctions.log_activity(

                session.CURRENT_USER,

                f"Stock {self.operation.get()} : {self.product_name.get()} ({current} → {new_stock})"

            )

            messagebox.showinfo(

                "Success",

                "Stock updated successfully."

            )

            self.destroy()

        except Exception as e:

            messagebox.showerror(

                "Error",

                str(e)

            )

            