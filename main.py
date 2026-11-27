import customtkinter as ctk

from config import (
    APP_NAME,
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    MIN_WIDTH,
    MIN_HEIGHT,
    COLORS,
    FONT_FAMILY
)

from ui.dashboard import Dashboard
from ui.calculator import Calculator
from ui.results import Results
from ui.history import HistoryPage


class NumerixApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.title(f"{APP_NAME} | Numerical Computing Studio")
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.minsize(MIN_WIDTH, MIN_HEIGHT)

        self.configure(fg_color="#0B1120")

        self.current_method = None
        self.current_page = None
        self.active_nav = "dashboard"

        self.create_layout()
        self.show_dashboard()

    # =========================================
    # MAIN LAYOUT
    # =========================================

    def create_layout(self):

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()

        self.main_area = ctk.CTkFrame(
            self,
            fg_color="#0B1120",
            corner_radius=0
        )

        self.main_area.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

    # =========================================
    # SIDEBAR
    # =========================================

    def create_sidebar(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=235,
            corner_radius=0,
            fg_color="#111827",
            border_width=0
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.sidebar.grid_propagate(False)

        # Logo Section
        logo_section = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )
        logo_section.pack(
            fill="x",
            padx=20,
            pady=(32, 35)
        )

        ctk.CTkLabel(
            logo_section,
            text="N",
            font=(FONT_FAMILY, 27, "bold"),
            text_color="#FFFFFF",
            fg_color="#2563EB",
            corner_radius=10,
            width=45,
            height=45
        ).pack(side="left")

        brand = ctk.CTkFrame(
            logo_section,
            fg_color="transparent"
        )
        brand.pack(side="left", padx=10)

        ctk.CTkLabel(
            brand,
            text="NUMERIX",
            font=(FONT_FAMILY, 21, "bold"),
            text_color="#F8FAFC"
        ).pack(anchor="w")

        ctk.CTkLabel(
            brand,
            text="COMPUTING STUDIO",
            font=(FONT_FAMILY, 8, "bold"),
            text_color="#64748B"
        ).pack(anchor="w")

        # Navigation Title
        ctk.CTkLabel(
            self.sidebar,
            text="MAIN MENU",
            font=(FONT_FAMILY, 10, "bold"),
            text_color="#64748B"
        ).pack(anchor="w", padx=22, pady=(0, 12))

        # Navigation Buttons
        self.dashboard_button = self.create_nav_button(
            "⌂",
            "Dashboard",
            self.show_dashboard
        )

        self.history_button = self.create_nav_button(
            "◷",
            "History",
            self.show_history
        )

        # Workspace Card
        workspace = ctk.CTkFrame(
            self.sidebar,
            fg_color="#172338",
            corner_radius=14,
            border_width=1,
            border_color="#26364F"
        )

        workspace.pack(
            fill="x",
            padx=15,
            pady=(35, 10)
        )

        ctk.CTkLabel(
            workspace,
            text="YOUR WORKSPACE",
            font=(FONT_FAMILY, 9, "bold"),
            text_color="#64748B"
        ).pack(anchor="w", padx=13, pady=(14, 8))

        ctk.CTkLabel(
            workspace,
            text="05",
            font=(FONT_FAMILY, 29, "bold"),
            text_color="#38BDF8"
        ).pack(anchor="w", padx=13)

        ctk.CTkLabel(
            workspace,
            text="Numerical Methods",
            font=(FONT_FAMILY, 10),
            text_color="#CBD5E1"
        ).pack(anchor="w", padx=13, pady=(0, 14))

        # Bottom Section
        bottom = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )
        bottom.pack(
            side="bottom",
            fill="x",
            padx=18,
            pady=20
        )

        ctk.CTkFrame(
            bottom,
            height=1,
            fg_color="#263449"
        ).pack(fill="x", pady=(0, 15))

        ctk.CTkLabel(
            bottom,
            text="●  SYSTEM ONLINE",
            font=(FONT_FAMILY, 9, "bold"),
            text_color="#34D399"
        ).pack(anchor="w")

        ctk.CTkLabel(
            bottom,
            text="NUMERIX VERSION 2.0",
            font=(FONT_FAMILY, 9),
            text_color="#64748B"
        ).pack(anchor="w", pady=(8, 0))

    # =========================================
    # NAVIGATION BUTTON
    # =========================================

    def create_nav_button(self, icon, title, command):

        button = ctk.CTkButton(
            self.sidebar,
            text=f"   {icon}     {title}",
            height=46,
            corner_radius=10,
            anchor="w",
            font=(FONT_FAMILY, 12, "bold"),
            fg_color="transparent",
            hover_color="#1E293B",
            text_color="#94A3B8",
            command=command
        )

        button.pack(
            fill="x",
            padx=12,
            pady=4
        )

        return button

    # =========================================
    # ACTIVE NAVIGATION
    # =========================================

    def update_navigation(self, active):

        self.active_nav = active

        self.dashboard_button.configure(
            fg_color="#1D4ED8" if active == "dashboard" else "transparent",
            text_color="#FFFFFF" if active == "dashboard" else "#94A3B8"
        )

        self.history_button.configure(
            fg_color="#1D4ED8" if active == "history" else "transparent",
            text_color="#FFFFFF" if active == "history" else "#94A3B8"
        )

    # =========================================
    # PAGE MANAGEMENT
    # =========================================

    def clear_page(self):

        if self.current_page is not None:
            self.current_page.destroy()

        self.current_page = None

    # =========================================
    # DASHBOARD
    # =========================================

    def show_dashboard(self):

        self.clear_page()
        self.update_navigation("dashboard")

        self.current_page = Dashboard(
            self.main_area,
            self.open_method
        )

        self.current_page.pack(
            fill="both",
            expand=True
        )

    # =========================================
    # OPEN METHOD
    # =========================================

    def open_method(self, method):

        self.current_method = method
        self.show_calculator()

    # =========================================
    # CALCULATOR
    # =========================================

    def show_calculator(self):

        self.clear_page()

        self.current_page = Calculator(
            self.main_area,
            self.current_method,
            self.show_dashboard,
            self.show_results
        )

        self.current_page.pack(
            fill="both",
            expand=True
        )

    # =========================================
    # RESULTS
    # =========================================

    def show_results(self, data):

        self.clear_page()

        self.current_page = Results(
            self.main_area,
            data,
            self.show_calculator
        )

        self.current_page.pack(
            fill="both",
            expand=True
        )

    # =========================================
    # HISTORY
    # =========================================

    def show_history(self):

        self.clear_page()
        self.update_navigation("history")

        self.current_page = HistoryPage(
            self.main_area,
            self.show_dashboard
        )

        self.current_page.pack(
            fill="both",
            expand=True
        )


# =============================================
# APPLICATION ENTRY POINT
# =============================================

if __name__ == "__main__":

    app = NumerixApp()
    app.mainloop()