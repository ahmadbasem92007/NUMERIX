import customtkinter as ctk

from config import COLORS, FONT_FAMILY


class Dashboard(ctk.CTkFrame):

    def __init__(self, parent, open_method):
        super().__init__(
            parent,
            fg_color=COLORS["background"],
            corner_radius=0
        )

        self.open_method = open_method

        self.methods = [
            {
                "name": "Doolittle",
                "subtitle": "LU Decomposition",
                "description": "Solve linear systems using lower and upper triangular matrices.",
                "icon": "◈",
                "category": "LINEAR SYSTEMS",
                "method_id": "doolittle",
                "color": "#38BDF8"
            },
            {
                "name": "Jacobi",
                "subtitle": "Jacobi Iteration",
                "description": "Find approximate solutions through iterative calculations.",
                "icon": "⟳",
                "category": "ITERATIVE METHODS",
                "method_id": "jacobi",
                "color": "#A78BFA"
            },
            {
                "name": "Gauss-Seidel",
                "subtitle": "Gauss-Seidel Iteration",
                "description": "Improve numerical solutions using updated values in each iteration.",
                "icon": "∑",
                "category": "ITERATIVE METHODS",
                "method_id": "gauss_seidel",
                "color": "#34D399"
            },
            {
                "name": "Bisection",
                "subtitle": "Bisection Method",
                "description": "Approximate equation roots by repeatedly dividing an interval.",
                "icon": "÷",
                "category": "ROOT FINDING",
                "method_id": "bisection",
                "color": "#FBBF24"
            },
            {
                "name": "False Position",
                "subtitle": "Regula Falsi",
                "description": "Estimate equation roots using linear interpolation.",
                "icon": "ƒ",
                "category": "ROOT FINDING",
                "method_id": "false_position",
                "color": "#FB7185"
            }
        ]

        self.build_interface()

    def build_interface(self):

        # Main scrollable area
        self.container = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            scrollbar_button_color="#334155",
            scrollbar_button_hover_color="#64748B"
        )
        self.container.pack(fill="both", expand=True)

        # Header
        self.create_header()

        # Hero section
        self.create_hero()

        # Statistics
        self.create_statistics()

        # Methods
        self.create_methods_section()

        # Footer
        self.create_footer()

    # -----------------------------------------
    # HEADER
    # -----------------------------------------

    def create_header(self):

        header = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )
        header.pack(fill="x", padx=35, pady=(25, 15))

        left = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )
        left.pack(side="left")

        ctk.CTkLabel(
            left,
            text="NUMERIX",
            font=(FONT_FAMILY, 27, "bold"),
            text_color="#F8FAFC"
        ).pack(anchor="w")

        ctk.CTkLabel(
            left,
            text="NUMERICAL COMPUTING STUDIO",
            font=(FONT_FAMILY, 10, "bold"),
            text_color="#64748B"
        ).pack(anchor="w", pady=(2, 0))

        status = ctk.CTkFrame(
            header,
            fg_color="#102B2A",
            corner_radius=20
        )
        status.pack(side="right", pady=8)

        ctk.CTkLabel(
            status,
            text="●  SYSTEM READY",
            font=(FONT_FAMILY, 10, "bold"),
            text_color="#34D399"
        ).pack(padx=14, pady=8)

    # -----------------------------------------
    # HERO SECTION
    # -----------------------------------------

    def create_hero(self):

        hero = ctk.CTkFrame(
            self.container,
            fg_color="#111F3D",
            corner_radius=22,
            border_width=1,
            border_color="#233B65"
        )
        hero.pack(fill="x", padx=35, pady=(10, 20))

        content = ctk.CTkFrame(
            hero,
            fg_color="transparent"
        )
        content.pack(
            side="left",
            fill="both",
            expand=True,
            padx=28,
            pady=27
        )

        ctk.CTkLabel(
            content,
            text="WELCOME TO YOUR",
            font=(FONT_FAMILY, 11, "bold"),
            text_color="#60A5FA"
        ).pack(anchor="w")

        ctk.CTkLabel(
            content,
            text="Numerical Computing\nWorkspace.",
            font=(FONT_FAMILY, 29, "bold"),
            text_color="#FFFFFF",
            justify="left"
        ).pack(anchor="w", pady=(8, 8))

        ctk.CTkLabel(
            content,
            text="Explore numerical methods, solve complex equations,\nand analyze your results with precision.",
            font=(FONT_FAMILY, 12),
            text_color="#B6C6DF",
            justify="left"
        ).pack(anchor="w", pady=(0, 17))

        ctk.CTkLabel(
            content,
            text="PRECISION  •  ANALYSIS  •  PERFORMANCE",
            font=(FONT_FAMILY, 10, "bold"),
            text_color="#38BDF8"
        ).pack(anchor="w")

        # Decorative right panel
        visual = ctk.CTkFrame(
            hero,
            fg_color="#172B50",
            corner_radius=18,
            width=190,
            height=155
        )
        visual.pack(
            side="right",
            padx=25,
            pady=22
        )
        visual.pack_propagate(False)

        ctk.CTkLabel(
            visual,
            text="∫  ∑  √  π",
            font=(FONT_FAMILY, 25, "bold"),
            text_color="#60A5FA"
        ).pack(expand=True, pady=(15, 0))

        ctk.CTkLabel(
            visual,
            text="MATHEMATICAL ENGINE",
            font=(FONT_FAMILY, 9, "bold"),
            text_color="#94A3B8"
        ).pack(pady=(0, 15))

    # -----------------------------------------
    # STATISTICS
    # -----------------------------------------

    def create_statistics(self):

        stats_frame = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )
        stats_frame.pack(fill="x", padx=27, pady=(0, 25))

        stats = [
            ("05", "AVAILABLE METHODS", "#38BDF8"),
            ("03", "METHOD CATEGORIES", "#A78BFA"),
            ("100%", "COMPUTATION FOCUS", "#34D399")
        ]

        for value, label, color in stats:

            card = ctk.CTkFrame(
                stats_frame,
                fg_color="#151F32",
                corner_radius=15,
                border_width=1,
                border_color="#26364F"
            )
            card.pack(
                side="left",
                fill="x",
                expand=True,
                padx=8
            )

            ctk.CTkLabel(
                card,
                text=value,
                font=(FONT_FAMILY, 25, "bold"),
                text_color=color
            ).pack(anchor="w", padx=17, pady=(13, 0))

            ctk.CTkLabel(
                card,
                text=label,
                font=(FONT_FAMILY, 9, "bold"),
                text_color="#94A3B8"
            ).pack(anchor="w", padx=17, pady=(2, 13))

    # -----------------------------------------
    # METHODS SECTION
    # -----------------------------------------

    def create_methods_section(self):

        section_header = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )
        section_header.pack(
            fill="x",
            padx=35,
            pady=(5, 12)
        )

        ctk.CTkLabel(
            section_header,
            text="Numerical Methods",
            font=(FONT_FAMILY, 22, "bold"),
            text_color="#F8FAFC"
        ).pack(anchor="w")

        ctk.CTkLabel(
            section_header,
            text="Select a computational method to get started.",
            font=(FONT_FAMILY, 11),
            text_color="#94A3B8"
        ).pack(anchor="w", pady=(4, 0))

        grid = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )
        grid.pack(fill="x", padx=27, pady=(0, 15))

        for index, method in enumerate(self.methods):

            row = index // 2
            column = index % 2

            self.create_method_card(
                grid,
                method,
                row,
                column
            )

        grid.grid_columnconfigure(0, weight=1)
        grid.grid_columnconfigure(1, weight=1)

    # -----------------------------------------
    # METHOD CARD
    # -----------------------------------------

    def create_method_card(self, parent, method, row, column):

        card = ctk.CTkFrame(
            parent,
            fg_color="#151F32",
            corner_radius=17,
            border_width=1,
            border_color="#293951"
        )

        card.grid(
            row=row,
            column=column,
            padx=8,
            pady=8,
            sticky="nsew"
        )

        # Card top section
        top = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )
        top.pack(fill="x", padx=17, pady=(16, 5))

        icon_box = ctk.CTkFrame(
            top,
            fg_color="#202F49",
            corner_radius=11,
            width=43,
            height=43
        )
        icon_box.pack(side="left")
        icon_box.pack_propagate(False)

        ctk.CTkLabel(
            icon_box,
            text=method["icon"],
            font=(FONT_FAMILY, 23, "bold"),
            text_color=method["color"]
        ).pack(expand=True)

        category = ctk.CTkLabel(
            top,
            text=method["category"],
            font=(FONT_FAMILY, 8, "bold"),
            text_color=method["color"]
        )
        category.pack(side="right", anchor="center")

        # Method name
        ctk.CTkLabel(
            card,
            text=method["name"],
            font=(FONT_FAMILY, 18, "bold"),
            text_color="#F8FAFC"
        ).pack(anchor="w", padx=17, pady=(8, 1))

        ctk.CTkLabel(
            card,
            text=method["subtitle"],
            font=(FONT_FAMILY, 10, "bold"),
            text_color=method["color"]
        ).pack(anchor="w", padx=17)

        # Description
        ctk.CTkLabel(
            card,
            text=method["description"],
            font=(FONT_FAMILY, 10),
            text_color="#94A3B8",
            wraplength=380,
            justify="left"
        ).pack(anchor="w", padx=17, pady=(10, 14))

        # Button
        button = ctk.CTkButton(
            card,
            text="Launch Method     →",
            height=36,
            corner_radius=9,
            fg_color="#263B5A",
            hover_color=method["color"],
            text_color="#FFFFFF",
            font=(FONT_FAMILY, 11, "bold"),
            command=lambda m=method["method_id"]: self.open_method(m)
        )
        button.pack(
            fill="x",
            padx=17,
            pady=(0, 17)
        )

    # -----------------------------------------
    # FOOTER
    # -----------------------------------------

    def create_footer(self):

        footer = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )
        footer.pack(fill="x", padx=35, pady=(5, 25))

        ctk.CTkLabel(
            footer,
            text="NUMERIX 2.0  |  Numerical Methods Studio",
            font=(FONT_FAMILY, 9),
            text_color="#64748B"
        ).pack(side="left")

        ctk.CTkLabel(
            footer,
            text="ENGINEERED FOR ACCURACY",
            font=(FONT_FAMILY, 9, "bold"),
            text_color="#38BDF8"
        ).pack(side="right")