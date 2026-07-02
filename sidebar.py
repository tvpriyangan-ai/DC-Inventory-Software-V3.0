from tkinter import *

import style


class Sidebar(Frame):

    def __init__(self, master):

        super().__init__(

            master,

            bg=style.SIDEBAR,

            width=260

        )

        self.pack_propagate(False)

        self.create_widgets()


    def menu_button(self, text):

        return Button(

            self,

            text=text,

            bg=style.SIDEBAR,

            fg="white",

            activebackground=style.GREEN,

            activeforeground="black",

            relief=FLAT,

            anchor="w",

            padx=20,

            font=style.SUB_FONT,

            cursor="hand2"

        )


    def create_widgets(self):

        Label(

            self,

            text="📦 INVENTORY",

            bg=style.SIDEBAR,

            fg=style.GREEN,

            font=style.HEADER_FONT

        ).pack(

            pady=(20,25),

            anchor="w",

            padx=20

        )


        menus=[

            "📹 CCTV",

            "🔌 Cables",

            "⚡ Power Supply",

            "💽 Hard Disk",

            "💾 SD Cards",

            "🛠 Accessories",

            "🌐 Networking",

            "🖥 Monitor"

        ]


        for m in menus:

            self.menu_button(m).pack(

                fill="x",

                pady=3

            )


        Frame(

            self,

            bg=style.BORDER,

            height=2

        ).pack(

            fill="x",

            pady=20

        )


        Label(

            self,

            text="DC ELECTRICALS",

            bg=style.SIDEBAR,

            fg=style.GRAY,

            font=("Arial",10)

        ).pack(

            side=BOTTOM,

            pady=15

        )