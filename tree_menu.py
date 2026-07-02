from tkinter import *
from tkinter import ttk

class InventoryTree(ttk.Treeview):

    def __init__(self, master):

        super().__init__(master)

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#F8FAFC",
            foreground="#202020",
            fieldbackground="#F8FAFC",
            rowheight=26,
            borderwidth=0,
            font=("Segoe UI", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#F2F7FC",
            foreground="#1565C0",
            font=("Segoe UI", 10, "bold")
        )

        style.map(
            "Treeview",
            background=[("selected", "#D9ECFF")],
            foreground=[("selected", "black")]
        )

        self["columns"]=()

        self["show"] = "tree"

        self.column(
            "#0",
            width=320,
            stretch=True
        )

        self.build_tree()
        self.manager = None

        self.bind(
            "<<TreeviewSelect>>",
            self.on_select
        )
    # =====================================
    # CONNECT PRODUCT MANAGER
    # =====================================

    def set_product_manager(self, manager):

        self.manager = manager

    
    # =====================================
    # TREE SELECT
    # =====================================

    def on_select(self, event):

        if self.manager is None:
            return

        item = self.focus()

        if not item:
            return

        # Child node என்றால் return
        if self.parent(item):
            return

        category = self.item(item, "text")
        category = category.replace("📦 ", "")
        category = category.replace("📹 ", "")
        category = category.replace("🔌 ", "")
        category = category.replace("⚡ ", "")
        category = category.replace("💽 ", "")
        category = category.replace("💾 ", "")
        category = category.replace("🛠 ", "")
        category = category.replace("🌐 ", "")
        category = category.replace("🖥 ", "")

        print("CATEGORY =", category)

        self.manager.filter_category(category)

        category = self.item(item, "text")
        category = category.replace("📦 ", "")

    def build_tree(self):
        all_products = self.insert(
            "",
            END,
            text="📦 All Products",
            open=True
        )
        
        # ===========================
        # CCTV
        # ===========================

        cctv=self.insert("",END,text="📹 CCTV",open=True)

        # self.insert(cctv,END,text="DVR")

        # self.insert(cctv,END,text="Solar Cameras")

        # self.insert(cctv,END,text="4G Rotations")

        # self.insert(cctv,END,text="WiFi Cameras")

        # self.insert(cctv,END,text="DVR Colour Cameras")

        # self.insert(cctv,END,text="DVR IR Cameras")


        # ===========================
        # CABLES
        # ===========================

        cable=self.insert("",END,text="🔌 Cables",open=False)

        # self.insert(cable,END,text="HDMI")

        # self.insert(cable,END,text="VGA")

        # self.insert(cable,END,text="USB")

        # self.insert(cable,END,text="CAT6")

        # self.insert(cable,END,text="3C2V")

        # self.insert(cable,END,text="Network Cable")



                # ===========================
        # POWER
        # ===========================

        power=self.insert("",END,text="⚡ Power Supply")

        # self.insert(power,END,text="CCTV")

        # self.insert(power,END,text="DVR")

        # self.insert(power,END,text="Center Pack")


        # ===========================
        # HARD DISK
        # ===========================

        hd=self.insert("",END,text="💽 Hard Disk")

        # self.insert(hd,END,text="500GB")

        # self.insert(hd,END,text="1TB")

        # self.insert(hd,END,text="2TB")

        # self.insert(hd,END,text="4TB")


        # ===========================
        # SD CARD
        # ===========================

        sd=self.insert("",END,text="💾 SD Cards")

        # king=self.insert(sd,END,text="Kingston")

        # self.insert(king,END,text="32GB")

        # self.insert(king,END,text="64GB")

        # self.insert(king,END,text="128GB")


        # hik=self.insert(sd,END,text="Hiksemi")

        # self.insert(hik,END,text="32GB")

        # self.insert(hik,END,text="64GB")

        # self.insert(hik,END,text="128GB")



        # ===========================
        # ACCESSORIES
        # ===========================

        acc=self.insert("",END,text="🛠 Accessories")

        # self.insert(acc,END,text="BNC Connector")

        # self.insert(acc,END,text="Video Balun")

        # self.insert(acc,END,text="DC Jack")

        # self.insert(acc,END,text="Cabin Box")

        # self.insert(acc,END,text="Sun Box")


        # ===========================
        # NETWORK
        # ===========================

        net=self.insert("",END,text="🌐 Networking")

        # self.insert(net,END,text="Dialog")

        # self.insert(net,END,text="SLT")

        # self.insert(net,END,text="Switch")

        # self.insert(net,END,text="Old Router")


        # ===========================
        # MONITOR
        # ===========================

        mon=self.insert("",END,text="🖥 Monitor")

        # self.insert(mon,END,text="19 Inch")

        # self.insert(mon,END,text="22 Inch")

        # self.insert(mon,END,text="24 Inch")

        # self.insert(mon,END,text="32 Inch")

print("InventoryTree exists:", InventoryTree)