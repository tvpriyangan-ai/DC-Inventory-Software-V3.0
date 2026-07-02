from tkinter import *
from tkinter import ttk
from database_functions import DatabaseFunctions


class HistoryDialog(Toplevel):

    def __init__(self, parent):

        super().__init__(parent)

        self.title("📜 Activity History")
        self.geometry("900x550")
        self.configure(bg="#242424")
        self.resizable(True, True)

        self.build_ui()
        self.load_history()

    # ======================================
    # UI
    # ======================================

    def build_ui(self):

        # ---------------- Header ----------------

        header = Frame(self, bg="#2F3542", height=55)
        header.pack(fill=X)
        header.pack_propagate(False)

        Label(
            header,
            text="📜 ACTIVITY HISTORY",
            bg="#2F3542",
            fg="white",
            font=("Segoe UI", 16, "bold")
        ).pack(side=LEFT, padx=15)

        Button(
            header,
            text="❌ Close",
            bg="#E74C3C",
            fg="white",
            relief=FLAT,
            font=("Segoe UI", 10, "bold"),
            command=self.destroy
        ).pack(side=RIGHT, padx=10, pady=10)

        # ---------------- Search ----------------

        top = Frame(self, bg="#242424")
        top.pack(fill=X, padx=15, pady=10)

        Label(
            top,
            text="Search",
            bg="#242424",
            fg="white",
            font=("Segoe UI", 10)
        ).pack(side=LEFT)

        self.search_var = StringVar()
        self.search_var.trace_add(
            "write",
            self.search_history
        )

        self.search = Entry(
            top,
            textvariable=self.search_var,
            font=("Segoe UI", 10),
            width=35
        )

        self.search.pack(side=LEFT, padx=8)

        Button(
            top,
            text="🔄 Refresh",
            bg="#4FC3F7",
            fg="white",
            relief=FLAT,
            font=("Segoe UI", 10, "bold"),
            command=self.load_history
        ).pack(side=RIGHT)

        # ---------------- Table ----------------

        table_frame = Frame(self)
        table_frame.pack(fill=BOTH, expand=True, padx=15, pady=5)

        columns = (
            "Date & Time",
            "User",
            "Details"
        )

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Treeview",
            rowheight=30,
            font=("Segoe UI", 10)
        )

        style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 10, "bold")
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        self.table.heading("Date & Time", text="Date & Time")
        self.table.heading("User", text="User")
        self.table.heading("Details", text="Details")

        self.table.column("Date & Time", width=180, anchor=CENTER)

        self.table.column("User", width=120, anchor=CENTER)

        self.table.column("Details", width=550, anchor=W)

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient=VERTICAL,
            command=self.table.yview
        )

        self.table.configure(
            yscrollcommand=scrollbar.set
        )

        self.table.pack(side=LEFT, fill=BOTH, expand=True)
        scrollbar.pack(side=RIGHT, fill=Y)

        # ---------------- Footer ----------------

        self.lbl_total = Label(
            self,
            text="",
            bg="#242424",
            fg="white",
            font=("Segoe UI", 10)
        )

        self.lbl_total.pack(pady=8)

    # ======================================
    # LOAD HISTORY
    # ======================================

    def load_history(self):

        self.table.delete(*self.table.get_children())

        rows = DatabaseFunctions.get_recent_activities(100)

        for i, row in enumerate(rows):

            tag = "even" if i % 2 == 0 else "odd"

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

        self.lbl_total.config(
            text=f"Showing Last {len(rows)} Activities"
        )



    def search_history(self, *args):

        keyword = self.search_var.get().strip().lower()

        self.table.delete(*self.table.get_children())

        rows = DatabaseFunctions.get_recent_activities(100)

        count = 0

        for row in rows:

            text = " ".join(map(str, row)).lower()

            if keyword in text:

                self.table.insert("", END, values=row)

                count += 1

        self.lbl_total.config(
            text=f"Showing {count} Result(s)"
        )


if __name__ == "__main__":

    root = Tk()
    root.withdraw()

    HistoryDialog(root)

    root.mainloop()