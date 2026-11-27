import customtkinter as ctk
from tkinter import messagebox

from services.history_manager import load_history, clear_history
from config import COLORS, FONT_FAMILY


class HistoryPage(ctk.CTkFrame):

    def __init__(self, parent, go_back):
        super().__init__(parent, fg_color=COLORS["background"])

        self.go_back = go_back
        self.records = []

        self.build_interface()
        self.load_records()

    # =========================
    # MAIN INTERFACE
    # =========================

    def build_interface(self):

        # Header
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=35, pady=(30, 15))

        title_area = ctk.CTkFrame(header, fg_color="transparent")
        title_area.pack(side="left", fill="x", expand=True)

        ctk.CTkLabel(
            title_area,
            text="COMPUTATION ARCHIVE",
            font=(FONT_FAMILY, 11, "bold"),
            text_color=COLORS["accent"]
        ).pack(anchor="w")

        ctk.CTkLabel(
            title_area,
            text="Calculation History",
            font=(FONT_FAMILY, 30, "bold"),
            text_color=COLORS["text"]
        ).pack(anchor="w", pady=(5, 2))

        ctk.CTkLabel(
            title_area,
            text="Review and manage your previous numerical computations.",
            font=(FONT_FAMILY, 13),
            text_color=COLORS["muted"]
        ).pack(anchor="w")

        ctk.CTkButton(
            header,
            text="← Dashboard",
            width=125,
            height=38,
            corner_radius=9,
            fg_color=COLORS["card"],
            hover_color=COLORS["border"],
            text_color=COLORS["text"],
            command=self.go_back
        ).pack(side="right", anchor="center")

        # Statistics Card
        stats = ctk.CTkFrame(
            self,
            fg_color=COLORS["card"],
            corner_radius=14,
            height=95
        )
        stats.pack(fill="x", padx=35, pady=15)
        stats.pack_propagate(False)

        stats_content = ctk.CTkFrame(
            stats,
            fg_color="transparent"
        )
        stats_content.pack(
            fill="both",
            expand=True,
            padx=22,
            pady=12
        )

        ctk.CTkLabel(
            stats_content,
            text="TOTAL CALCULATIONS",
            font=(FONT_FAMILY, 11, "bold"),
            text_color=COLORS["muted"]
        ).pack(anchor="w")

        self.total_label = ctk.CTkLabel(
            stats_content,
            text="0",
            font=(FONT_FAMILY, 27, "bold"),
            text_color=COLORS["accent"]
        )
        self.total_label.pack(anchor="w")

        # Search and Refresh
        toolbar = ctk.CTkFrame(self, fg_color="transparent")
        toolbar.pack(fill="x", padx=35, pady=(12, 8))

        self.search_var = ctk.StringVar()

        self.search_entry = ctk.CTkEntry(
            toolbar,
            textvariable=self.search_var,
            placeholder_text="Search by method, date, or result...",
            height=40,
            corner_radius=9,
            border_color=COLORS["border"],
            fg_color=COLORS["card"],
            text_color=COLORS["text"]
        )
        self.search_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        self.search_var.trace_add(
            "write",
            lambda *_: self.filter_records()
        )

        ctk.CTkButton(
            toolbar,
            text="↻ Refresh",
            width=105,
            height=40,
            corner_radius=9,
            fg_color=COLORS["primary"],
            hover_color="#1D4ED8",
            command=self.load_records
        ).pack(side="right")

        # Records Area
        self.records_frame = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            scrollbar_button_color=COLORS["border"],
            scrollbar_button_hover_color=COLORS["accent"]
        )

        self.records_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(5, 10)
        )

        # Bottom Actions
        footer = ctk.CTkFrame(self, fg_color="transparent")
        footer.pack(fill="x", padx=35, pady=(5, 20))

        ctk.CTkButton(
            footer,
            text="Clear All History",
            width=145,
            height=38,
            corner_radius=9,
            fg_color=COLORS["error"],
            hover_color="#B91C1C",
            command=self.clear_all
        ).pack(side="left")

        ctk.CTkLabel(
            footer,
            text="NUMERIX 2.0  |  COMPUTATION ARCHIVE",
            font=(FONT_FAMILY, 10),
            text_color=COLORS["muted"]
        ).pack(side="right")

    # =========================
    # LOAD RECORDS
    # =========================

    def load_records(self):

        for widget in self.records_frame.winfo_children():
            widget.destroy()

        try:
            records = load_history()
            self.records = records if isinstance(records, list) else []

        except Exception as error:
            self.records = []

            self.show_empty_state(
                "Unable to load calculation history.",
                "Check the history storage file and try again."
            )

            print(f"History loading error: {error}")
            self.total_label.configure(text="0")
            return

        self.total_label.configure(
            text=str(len(self.records))
        )

        self.filter_records()

    # =========================
    # SEARCH / FILTER
    # =========================

    def filter_records(self):

        for widget in self.records_frame.winfo_children():
            widget.destroy()

        search_text = self.search_var.get().strip().lower()

        filtered_records = []

        for record in self.records:

            if not isinstance(record, dict):
                continue

            searchable_text = " ".join([
                str(record.get("method", "")),
                str(record.get("date", "")),
                str(record.get("result", ""))
            ]).lower()

            if search_text in searchable_text:
                filtered_records.append(record)

        if not filtered_records:

            if search_text:
                self.show_empty_state(
                    "No matching calculations.",
                    "Try another search keyword."
                )
            else:
                self.show_empty_state(
                    "No calculations found yet.",
                    "Your previous computations will appear here."
                )

            return

        for index, record in enumerate(filtered_records, start=1):
            self.create_record_card(index, record)

    # =========================
    # RECORD CARD
    # =========================

    def create_record_card(self, index, record):

        card = ctk.CTkFrame(
            self.records_frame,
            fg_color=COLORS["card"],
            corner_radius=13,
            border_width=1,
            border_color=COLORS["border"]
        )

        card.pack(
            fill="x",
            padx=10,
            pady=7
        )

        # Top Section
        top = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )
        top.pack(fill="x", padx=18, pady=(15, 5))

        method = str(
            record.get("method", "Unknown Method")
        )

        ctk.CTkLabel(
            top,
            text=f"#{index:03d}",
            font=(FONT_FAMILY, 11, "bold"),
            text_color=COLORS["muted"]
        ).pack(side="left", padx=(0, 12))

        ctk.CTkLabel(
            top,
            text=method,
            font=(FONT_FAMILY, 16, "bold"),
            text_color=COLORS["accent"]
        ).pack(side="left")

        ctk.CTkLabel(
            top,
            text=str(record.get("date", "-")),
            font=(FONT_FAMILY, 11),
            text_color=COLORS["muted"]
        ).pack(side="right")

        # Divider
        divider = ctk.CTkFrame(
            card,
            height=1,
            fg_color=COLORS["border"]
        )
        divider.pack(fill="x", padx=18, pady=8)

        # Result Section
        ctk.CTkLabel(
            card,
            text="FINAL RESULT",
            font=(FONT_FAMILY, 10, "bold"),
            text_color=COLORS["muted"]
        ).pack(anchor="w", padx=18)

        result = str(record.get("result", "-"))

        ctk.CTkLabel(
            card,
            text=result,
            font=(FONT_FAMILY, 13),
            text_color=COLORS["text"],
            justify="left",
            anchor="w",
            wraplength=850
        ).pack(
            fill="x",
            padx=18,
            pady=(5, 16)
        )

    # =========================
    # EMPTY STATE
    # =========================

    def show_empty_state(self, title, subtitle):

        container = ctk.CTkFrame(
            self.records_frame,
            fg_color=COLORS["card"],
            corner_radius=15
        )

        container.pack(
            fill="x",
            padx=15,
            pady=35
        )

        ctk.CTkLabel(
            container,
            text="∅",
            font=(FONT_FAMILY, 42, "bold"),
            text_color=COLORS["accent"]
        ).pack(pady=(25, 5))

        ctk.CTkLabel(
            container,
            text=title,
            font=(FONT_FAMILY, 18, "bold"),
            text_color=COLORS["text"]
        ).pack(pady=5)

        ctk.CTkLabel(
            container,
            text=subtitle,
            font=(FONT_FAMILY, 12),
            text_color=COLORS["muted"]
        ).pack(pady=(0, 25))

    # =========================
    # CLEAR HISTORY
    # =========================

    def clear_all(self):

        if not self.records:
            messagebox.showinfo(
                "History",
                "There are no calculations to clear."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Clear History",
            "Are you sure you want to delete all calculation history?\n\nThis action cannot be undone."
        )

        if confirm:

            try:
                clear_history()
                self.search_var.set("")
                self.load_records()

                messagebox.showinfo(
                    "History Cleared",
                    "All calculation records have been cleared."
                )

            except Exception as error:
                messagebox.showerror(
                    "Error",
                    f"Could not clear history:\n{error}"
                )
