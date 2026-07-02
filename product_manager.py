from tkinter import *
from tkinter import ttk, messagebox

from database_functions import DatabaseFunctions
from add_product_dialog import AddProductDialog
from update_product_dialog import UpdateProductDialog
from add_product_dialog import AddProductDialog
import session
from stock_update_dialog import StockUpdateDialog
from stock_update_dialog import StockUpdateDialog
from history_dialog import HistoryDialog

class ProductManager(Frame):

    def __init__(self, master):

        super().__init__(master, bg="#242424")

        self.selected_id = None

        

        

        
        self.current_category = "All Products"
        self.build_ui()
        self.apply_permissions()
        self.refresh_products()
        
    # =====================================
    # UI
    # =====================================

    def build_ui(self):

        # ----------------------------
        # TITLE
        # ----------------------------

        Label(

            self,

            text="STOCK MANAGER",

            bg="#242424",

            fg="white",

            font=("Segoe UI Semibold",18)

        ).pack(

            anchor="w",

            padx=15,

            pady=(10,5)

        )
        
        # ----------------------------
        # TOOLBAR
        # ----------------------------

        toolbar = Frame(

            self,

            bg="#242424"

        )

        toolbar.pack(

            fill=X,

            padx=15,
            ipady=8

        )

        self.btn_add = Button(
            toolbar,
            text="➕ Add",
            width=12,
            bg="#2ECC71",
            fg="white",
            activebackground="#27AE60",
            activeforeground="white",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Segoe UI", 10, "bold"),
            command=self.add_product
        )

        self.btn_add.pack(
            side=LEFT,
            padx=4,
            ipady=8
        )

        self.btn_update = Button(
            toolbar,
            text="✏ Update",
            width=12,
            bg="#3498DB",
            fg="white",
            activebackground="#2980B9",
            activeforeground="white",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Segoe UI",10,"bold"),
            command=self.update_product
        )
        self.btn_update.pack(

            side=LEFT,

            padx=4,
            ipady=8

        )

        self.btn_delete = Button(
            toolbar,
            text="🗑 Delete",
            width=12,
            bg="#E74C3C",
            fg="white",
            activebackground="#C0392B",
            activeforeground="white",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Segoe UI",10,"bold"),
            command=self.delete_product
        )
        self.btn_delete.pack(

            side=LEFT,

            padx=4,
            ipady=8

        )

        self.btn_refresh = Button(
            toolbar,
            text="🔄 Refresh",
            width=12,
            bg="#00BCD4",
            fg="white",
            activebackground="#0097A7",
            activeforeground="white",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Segoe UI",10,"bold"),
            command=self.refresh_products
        )
        self.btn_refresh.pack(

            side=LEFT,

            padx=4,
            ipady=8

        )
        

        self.btn_stock = Button(
            toolbar,
            text="📦 Stock",
            width=12,
            bg="#F39C12",
            fg="white",
            activebackground="#D68910",
            activeforeground="white",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Segoe UI",10,"bold"),
            command=self.stock_update
        )

        self.btn_stock.pack(

            side=LEFT,

            padx=4,
            ipady=8

        )


        self.btn_history = Button(
            toolbar,
            text="📄 History",
            width=12,
            bg="#9B59B6",
            fg="white",
            activebackground="#8E44AD",
            activeforeground="white",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Segoe UI",10,"bold"),
            command=self.open_history
        )
        self.btn_history.pack(

            side=LEFT,

            padx=4,
            ipady=8

        )



        self.btn_outstock = Button(
            toolbar,
            text="🚨 Out of Stock",
            width=16,
            bg="#D32F2F",
            fg="white",
            activebackground="#B71C1C",
            activeforeground="white",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Segoe UI",10,"bold"),
            command=self.out_of_stock_report
        )

        self.btn_outstock.pack(
            side=LEFT,
            padx=4,
            ipady=8
        )



#########Search
        self.search_var = StringVar()
        self.search_var.trace_add(
            "write",
            self.live_search
        )

        search_frame = Frame(
            toolbar,
            bg="#4FC3F7",
            padx=2,
            pady=2
        )

        search_frame.pack(
            side=RIGHT,
            padx=10
        )

        search_box = Entry(
            search_frame,
            textvariable=self.search_var,
            font=("Segoe UI",11),
            bg="white",
            fg="#666666",
            relief=FLAT,
            bd=0,
            width=30
        )

        search_box.pack(
            ipady=7,
            ipadx=6
        )

        search_box.bind(
            "<FocusIn>",
            self.clear_placeholder
        )
        search_box.bind(
            "<KeyRelease>",
            lambda e: self.live_search()
        )
        search_box.bind(
            "<FocusOut>",
            self.add_placeholder
        )
        search_box.insert(0, "🔍 Search products...")

        
        # ----------------------------
        # TREEVIEW
        # ----------------------------

        columns = (

            "ID",

            "Category",

            "Product",

            "Condition",

            "Price",

            "Stock",

            "Created By"

        )

        

        # =====================================
        # TABLE + DETAILS PANEL
        # =====================================

        content = Frame(self, bg="#242424")

        content.pack(
            fill=BOTH,
            expand=True,
            padx=15,
            pady=10
        )

        # -------------------------
        # LEFT : TABLE
        # -------------------------

        table_frame = Frame(content)

        table_frame.pack(
            side=LEFT,
            fill=BOTH,
            expand=True
        )
        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Treeview",
            font=("Arial", 10),
            rowheight=32,
            background="white",
            foreground="black",
            fieldbackground="white"
        )

        style.configure(
            "Treeview.Heading",
            font=("Arial", 10, "bold"),
            background="#E6E6E6",
            foreground="black"
        )

        style.map(
            "Treeview",
            background=[("selected", "#0078D7")],
            foreground=[("selected", "white")]
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=20
        )

        for col in columns:

            self.table.heading(
                col,
                text=col
            )

            self.table.column(
                col,
                width=140,
                anchor=CENTER,
                stretch=True
            )

        self.table.pack(
            fill=BOTH,
            expand=True
        )

        # -------------------------
        # RIGHT : DETAILS
        # -------------------------

        details = Frame(
            content,
            bg="#2E2E2E",
            width=230
        )

        details.pack(
            side=RIGHT,
            fill=Y,
            padx=(10, 0)
        )

        details.pack_propagate(False)

        Label(
            details,
            text="PRODUCT DETAILS",
            bg="#2E2E2E",
            fg="white",
            font=("Arial", 11, "bold")
        ).pack(pady=15)

        self.preview = Label(
            details,
            bg="white",
            relief="solid",
            bd=2
        )

        self.preview.pack(
            pady=10,
            ipadx=20,
            ipady=20
        )

        

        self.lbl_category = Label(
            details,
            text="Category : -",
            bg="#2E2E2E",
            fg="white",
            anchor="w"
        )

        self.lbl_category.pack(
            fill=X,
            padx=10,
            pady=3
        )

        self.lbl_product = Label(
            details,
            text="Product : -",
            bg="#2E2E2E",
            fg="white",
            anchor="w"
        )

        self.lbl_product.pack(
            fill=X,
            padx=10,
            pady=3
        )

        self.lbl_condition = Label(
            details,
            text="Condition : -",
            bg="#2E2E2E",
            fg="white",
            anchor="w"
        )

        self.lbl_condition.pack(
            fill=X,
            padx=10,
            pady=3
        )

        self.lbl_price = Label(
            details,
            text="Price : Rs. -",
            bg="#2E2E2E",
            fg="white",
            anchor="w"
        )

        self.lbl_price.pack(
            fill=X,
            padx=10,
            pady=3
        )

        self.lbl_stock = Label(
            details,
            text="Stock : -",
            bg="#2E2E2E",
            fg="white",
            anchor="w"
        )

        self.lbl_stock.pack(
            fill=X,
            padx=10,
            pady=3
        )

        self.lbl_created = Label(
            details,
            text="Created By : -",
            bg="#2E2E2E",
            fg="white",
            anchor="w"
        )

        self.lbl_created.pack(
            fill=X,
            padx=10,
            pady=3
        )
        # -------------------------
        # EVENTS
        # -------------------------

        self.table.bind(
            "<<TreeviewSelect>>",
            self.show_product_details
        )

        self.table.bind(
            "<Double-1>",
            self.on_double_click
        )

    def open_history(self):

        HistoryDialog(self)


    def out_of_stock_report(self):

        rows = DatabaseFunctions.get_out_of_stock_products()

        self.load_table(rows)

    def clear_placeholder(self, event):

        if self.search_var.get() == "🔍 Search products...":

            self.search_var.set("")


    def add_placeholder(self, event):

        if self.search_var.get() == "":

            self.search_var.set("🔍 Search products...")

        
        
    def stock_update(self):

        if self.selected_id is None:

            messagebox.showwarning(

                "Warning",

                "Please select a product."

            )

            return

        dialog = StockUpdateDialog(

            self,

            self.selected_id

        )

        self.wait_window(dialog)

        self.refresh_products()
            

    def apply_permissions(self):

        if session.CURRENT_ROLE == "User":

            self.btn_add.config(state="disabled")

            self.btn_update.config(state="disabled")

            self.btn_delete.config(state="disabled")

            self.btn_history.config(state="disabled")
            self.btn_stock.config(state="normal")

        else:

            self.btn_add.config(state="normal")

            self.btn_update.config(state="normal")

            self.btn_delete.config(state="normal")

            self.btn_history.config(state="normal")
            self.btn_stock.config(state="normal")

    def show_product_details(self, event=None):

        selected = self.table.focus()

        if not selected:
            return

        values = self.table.item(selected)["values"]

        if len(values) == 0:
            return
        # IMPORTANT
        self.selected_id = values[0]

        print("Selected ID =", self.selected_id)

        

        # Details

        self.lbl_category.config(text=f"Category : {values[1]}")
        self.lbl_product.config(text=f"Product : {values[2]}")
        self.lbl_condition.config(text=f"Condition : {values[3]}")
        price = float(values[4])

        self.lbl_price.config(
            text=f"Price : Rs. {price:,.2f}"
        )
        stock = int(values[5])

        if stock > 0:

            self.lbl_stock.config(
                text=f"Stock : 🟢 {stock} Available",
                fg="#00C853"
            )

        else:

            self.lbl_stock.config(
                text="Stock : 🔴 Out of Stock",
                fg="red"
            )
        self.lbl_created.config(text=f"Created By : {values[6]}")

        # Image (if image_path exists)

        if len(values) > 7 and values[7]:

            try:

                
                image_path = values[7]

                print("IMAGE PATH =", image_path)
                from PIL import Image, ImageTk
                img = Image.open(image_path)

                # High quality resize
                img = img.resize((130, 130), Image.Resampling.LANCZOS)

                self.preview_img = ImageTk.PhotoImage(img)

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




    # =====================================
    # REFRESH PRODUCTS
    # =====================================

    def refresh_products(self):
        print("Refresh Called")

        if self.current_category == "All Products":

            rows = DatabaseFunctions.get_all_products()

        else:

            rows = DatabaseFunctions.get_products_by_category(
                self.current_category
            )

        self.table.delete(*self.table.get_children())

        for row in rows:
            self.table.insert("", "end", values=row)

    # =====================================
    # LOAD TABLE
    # =====================================

    def load_table(self, rows):

        # Clear existing rows
        self.table.delete(*self.table.get_children())

        # Insert fresh rows 

        for index, row in enumerate(rows):

            tag = "even" if index % 2 == 0 else "odd"

            self.table.insert(
                "",
                END,
                values=row,
                tags=(tag,)
            )
        self.table.tag_configure(
            "even",
            background="white"
        )

        self.table.tag_configure(
            "odd",
            background="#F5F5F5"
        )


    # =====================================
    # SEARCH PRODUCT
    # =====================================

    def search_product(self):

        keyword = self.search_var.get().strip()

        try:

            if keyword == "":

                self.refresh_products()

                return

            rows = DatabaseFunctions.search_product(
                keyword
            )

            self.load_table(rows)

        except Exception as e:

            messagebox.showerror(
                "Search Error",
                str(e)
            )

          
# =====================================
# LIVE SEARCH
# =====================================

    def live_search(self, *args):

        keyword = self.search_var.get().strip()

        if keyword == "" or keyword == "🔍 Search products...":

            self.refresh_products()

            return

        rows = DatabaseFunctions.search_product(keyword)

        self.load_table(rows)

        
    # =====================================
    # CATEGORY FILTER
    # =====================================

    def load_category(self, category):

        try:

            rows = DatabaseFunctions.get_products_by_category(
                category
            )

            self.load_table(rows)

        except Exception as e:

            messagebox.showerror(
                "Category Error",
                str(e)
            )


    # =====================================
    # DOUBLE CLICK
    # =====================================

    def on_double_click(self, event):

        item = self.table.focus()

        if not item:
            return

        values = self.table.item(
            item,
            "values"
        )

        self.selected_id = values[0]

        messagebox.showinfo(

            "Selected",

            f"Product ID : {self.selected_id}"

        )     

    # =====================================
    # ADD PRODUCT
    # =====================================

    def add_product(self):
        print("ADD BUTTON CLICKED")
        dialog = AddProductDialog(self)

        self.wait_window(dialog)
        self.refresh_products()

        


    # =====================================
    # UPDATE PRODUCT
    # =====================================

    def update_product(self):

        if self.selected_id is None:

            messagebox.showwarning(
                "Warning",
                "Please select a product."
            )

            return

        dialog = UpdateProductDialog(
            self,
            self.selected_id
        )

        self.wait_window(dialog)

        self.refresh_products()

    # =====================================
    # DELETE PRODUCT
    # =====================================

    def delete_product(self):

        if self.selected_id is None:

            messagebox.showwarning(

                "Warning",

                "Please select a product."

            )

            return

        answer = messagebox.askyesno(

            "Delete",

            "Are you sure you want to delete this product?"

        )

        if not answer:

            return

        try:

            DatabaseFunctions.delete_product(

                self.selected_id

            )

            DatabaseFunctions.log_activity(
                "Admin",

                f"Deleted Product ID {self.selected_id}"

            )

            self.selected_id = None

            self.refresh_products()

            messagebox.showinfo(

                "Success",

                "Product deleted successfully."

            )

        except Exception as e:

            messagebox.showerror(

                "Delete Error",

                str(e)

            )


    
    # =====================================
    # GET SELECTED PRODUCT
    # =====================================

    def get_selected_product(self):

        item = self.table.focus()

        if not item:

            return None

        return self.table.item(item)["values"]


    # =====================================
    # CLEAR SEARCH
    # =====================================

    def clear_search(self):

        self.search_var.set("")

        


    # =====================================
    # RELOAD
    # =====================================

    def reload(self):

        self.selected_id = None

        


    # =====================================
    # LOAD CATEGORY FROM TREE
    # =====================================

    def filter_category(self, category):
        print("Selected Category =", category)
        self.current_category = category

        if category == "All Products":
            self.refresh_products()
        else:
            self.load_category(category)


# =====================================
# TEST WINDOW
# =====================================

if __name__ == "__main__":

    root = Tk()

    root.title("DC STOCK MANAGER")

    root.geometry("1400x800")

    manager = ProductManager(root)

    manager.pack(
        fill=BOTH,
        expand=True
    )

    root.mainloop()