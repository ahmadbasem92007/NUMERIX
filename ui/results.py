import customtkinter as ctk
from tkinter import ttk, filedialog, messagebox

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from core.doolittle import doolittle

from services.export import export_excel, export_pdf
from services.explanation import generate_explanation

from config import COLORS, FONT_FAMILY


METHOD_IDS = {
    "Doolittle Method": "doolittle",
    "Jacobi Method": "jacobi",
    "Gauss-Seidel Method": "gauss_seidel",
    "Bisection Method": "bisection",
    "False Position Method": "false_position"
}


class Results(ctk.CTkFrame):

    def __init__(self, parent, data, go_back):

        super().__init__(
            parent,
            fg_color="#0B1120",
            corner_radius=0
        )

        self.data = data
        self.go_back = go_back

        self.explanation = {
            "title": "Mathematical Explanation",
            "steps": []
        }

        self.build_interface()

    # ==========================================
    # MAIN INTERFACE
    # ==========================================

    def build_interface(self):

        self.header = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.header.pack(
            fill="x",
            padx=35,
            pady=(22, 10)
        )

        ctk.CTkButton(
            self.header,
            text="←  Back to Calculator",
            width=155,
            height=35,
            corner_radius=9,
            fg_color="#172338",
            hover_color="#26364F",
            text_color="#CBD5E1",
            font=(FONT_FAMILY, 11, "bold"),
            command=self.go_back
        ).pack(anchor="w")

        ctk.CTkLabel(
            self.header,
            text="COMPUTATION REPORT",
            font=(FONT_FAMILY, 10, "bold"),
            text_color="#38BDF8"
        ).pack(anchor="w", pady=(18, 4))

        ctk.CTkLabel(
            self.header,
            text="Results & Analysis",
            font=(FONT_FAMILY, 28, "bold"),
            text_color="#F8FAFC"
        ).pack(anchor="w")

        ctk.CTkLabel(
            self.header,
            text="Explore your solution, numerical accuracy and calculation details.",
            font=(FONT_FAMILY, 12),
            text_color="#94A3B8"
        ).pack(anchor="w", pady=(4, 0))

        self.content = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            scrollbar_button_color="#334155",
            scrollbar_button_hover_color="#64748B"
        )

        self.content.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(5, 15)
        )

        self.create_summary()
        self.create_accuracy_section()
        self.create_graph_section()
        self.create_table()
        self.create_explanation()
        self.create_details()
        self.create_export_buttons()
        self.create_footer()

    # ==========================================
    # SUMMARY CARD
    # ==========================================

    def create_summary(self):

        card = ctk.CTkFrame(
            self.content,
            fg_color="#142747",
            corner_radius=17,
            border_width=1,
            border_color="#285080"
        )

        card.pack(
            fill="x",
            padx=10,
            pady=10
        )

        top = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        top.pack(
            fill="x",
            padx=20,
            pady=(17, 5)
        )

        ctk.CTkLabel(
            top,
            text="✓",
            width=30,
            height=30,
            corner_radius=9,
            fg_color="#14532D",
            text_color="#4ADE80",
            font=(FONT_FAMILY, 16, "bold")
        ).pack(side="left")

        ctk.CTkLabel(
            top,
            text="FINAL COMPUTATION RESULT",
            font=(FONT_FAMILY, 11, "bold"),
            text_color="#93C5FD"
        ).pack(side="left", padx=10)

        ctk.CTkLabel(
            card,
            text=self.data.get("method", "Numerical Method"),
            font=(FONT_FAMILY, 13, "bold"),
            text_color="#60A5FA"
        ).pack(
            anchor="w",
            padx=22,
            pady=(8, 2)
        )

        ctk.CTkLabel(
            card,
            text=str(self.data.get("summary", "No result available")),
            font=(FONT_FAMILY, 21, "bold"),
            text_color="#FFFFFF",
            wraplength=850,
            justify="left"
        ).pack(
            anchor="w",
            padx=22,
            pady=(4, 22)
        )

    # ==========================================
    # ACCURACY ANALYSIS
    # ==========================================

    def create_accuracy_section(self):

        accuracy = self.data.get("accuracy")

        if not accuracy:
            return

        card = self.create_section(
            "Numerical Accuracy Analysis",
            "RESIDUAL METRICS"
        )

        quality = accuracy.get(
            "quality",
            "Unknown"
        )

        quality_colors = {
            "Excellent": "#22C55E",
            "Very Good": "#38BDF8",
            "Acceptable": "#F59E0B"
        }

        quality_color = quality_colors.get(
            quality,
            "#EF4444"
        )

        metrics = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        metrics.pack(
            fill="x",
            padx=12,
            pady=12
        )

        for column in range(3):
            metrics.grid_columnconfigure(
                column,
                weight=1
            )

        absolute = accuracy.get(
            "absolute_residual",
            0
        )

        relative = accuracy.get(
            "relative_residual",
            0
        )

        self.create_metric(
            metrics,
            "ABSOLUTE RESIDUAL",
            f"{absolute:.4e}",
            0,
            "#38BDF8"
        )

        self.create_metric(
            metrics,
            "RELATIVE RESIDUAL",
            f"{relative:.4e}",
            1,
            "#A78BFA"
        )

        self.create_metric(
            metrics,
            "SOLUTION QUALITY",
            str(quality),
            2,
            quality_color
        )

        residual = accuracy.get(
            "residual_vector",
            []
        )

        residual_card = ctk.CTkFrame(
            card,
            fg_color="#0C1424",
            corner_radius=11,
            border_width=1,
            border_color="#26364F"
        )

        residual_card.pack(
            fill="x",
            padx=17,
            pady=(5, 15)
        )

        ctk.CTkLabel(
            residual_card,
            text="RESIDUAL VECTOR",
            font=(FONT_FAMILY, 10, "bold"),
            text_color="#38BDF8"
        ).pack(
            anchor="w",
            padx=15,
            pady=(12, 5)
        )

        ctk.CTkLabel(
            residual_card,
            text=str(residual),
            font=("Consolas", 13),
            text_color="#E2E8F0",
            wraplength=850,
            justify="left"
        ).pack(
            anchor="w",
            padx=15,
            pady=(4, 13)
        )

        ctk.CTkLabel(
            card,
            text="Residual-based quality estimate: " + str(quality),
            font=(FONT_FAMILY, 11, "bold"),
            text_color=quality_color
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 15)
        )

    # ==========================================
    # REUSABLE METRIC CARD
    # ==========================================

    def create_metric(
        self,
        parent,
        title,
        value,
        column,
        value_color="#38BDF8"
    ):

        metric_card = ctk.CTkFrame(
            parent,
            fg_color="#0C1424",
            corner_radius=12,
            border_width=1,
            border_color="#26364F"
        )

        metric_card.grid(
            row=0,
            column=column,
            padx=5,
            pady=5,
            sticky="nsew"
        )

        ctk.CTkLabel(
            metric_card,
            text=title,
            font=(FONT_FAMILY, 9, "bold"),
            text_color="#94A3B8"
        ).pack(
            pady=(13, 6)
        )

        ctk.CTkLabel(
            metric_card,
            text=str(value),
            font=(FONT_FAMILY, 15, "bold"),
            text_color=value_color,
            wraplength=180
        ).pack(
            padx=5,
            pady=(3, 14)
        )

    # ==========================================
    # GRAPH SECTION
    # ==========================================

    def create_graph_section(self):

        card = self.create_section(
            "Graph Visualization",
            "VISUAL ANALYTICS"
        )

        self.create_graph(card)

    # ==========================================
    # GRAPH
    # ==========================================

    def create_graph(self, parent):

        method = self.data.get("method", "")
        rows = self.data.get("rows", [])

        if "Doolittle" in method:

            self.create_doolittle_graph(parent)
            return

        figure = Figure(
            figsize=(8, 3.3),
            dpi=100,
            facecolor="#151F32"
        )

        axis = figure.add_subplot(111)

        axis.set_facecolor("#0C1424")

        try:

            if "Jacobi" in method or "Gauss-Seidel" in method:

                iterations = [
                    float(row[0])
                    for row in rows
                ]

                errors = [
                    float(row[2])
                    for row in rows
                ]

                axis.plot(
                    iterations,
                    errors,
                    marker="o",
                    markersize=5,
                    linewidth=2,
                    color="#38BDF8",
                    markerfacecolor="#A78BFA"
                )

                axis.set_title(
                    "Error vs Iteration",
                    color="#F8FAFC",
                    fontsize=12,
                    pad=14
                )

                axis.set_xlabel(
                    "Iteration",
                    color="#CBD5E1"
                )

                axis.set_ylabel(
                    "Error",
                    color="#CBD5E1"
                )

            elif "Bisection" in method or "False Position" in method:

                iterations = [
                    float(row[0])
                    for row in rows
                ]

                approximations = [
                    float(row[3])
                    for row in rows
                ]

                axis.plot(
                    iterations,
                    approximations,
                    marker="o",
                    markersize=5,
                    linewidth=2,
                    color="#34D399"
                )

                axis.set_title(
                    "Root Approximation vs Iteration",
                    color="#F8FAFC",
                    fontsize=12,
                    pad=14
                )

                axis.set_xlabel(
                    "Iteration",
                    color="#CBD5E1"
                )

                axis.set_ylabel(
                    "Approximation",
                    color="#CBD5E1"
                )

            else:

                axis.text(
                    0.5,
                    0.5,
                    "Graph is not available.",
                    ha="center",
                    va="center",
                    color="white",
                    transform=axis.transAxes
                )

                axis.set_axis_off()

            axis.tick_params(
                colors="#CBD5E1"
            )

            for spine in axis.spines.values():
                spine.set_color("#334155")

            axis.grid(
                True,
                color="#334155",
                alpha=0.5,
                linestyle="--"
            )

        except (ValueError, TypeError, IndexError):

            axis.text(
                0.5,
                0.5,
                "Unable to generate graph.",
                ha="center",
                va="center",
                color="white",
                transform=axis.transAxes
            )

            axis.set_axis_off()

        figure.tight_layout()

        canvas = FigureCanvasTkAgg(
            figure,
            master=parent
        )

        canvas.draw()

        canvas.get_tk_widget().pack(
            fill="x",
            padx=12,
            pady=12
        )

    # ==========================================
    # DOOLITTLE VISUALIZATION
    # ==========================================

    def create_doolittle_graph(self, parent):

        try:

            matrices = self.data.get(
                "matrices",
                {}
            )

            L = self.data.get(
                "L",
                matrices.get("L")
            )

            U = self.data.get(
                "U",
                matrices.get("U")
            )

            if L is None or U is None:

                inputs = self.data.get(
                    "inputs",
                    {}
                )

                L, U, _ = doolittle(
                    inputs["A"],
                    inputs["b"]
                )

                L = L.tolist()
                U = U.tolist()

            figure = Figure(
                figsize=(9, 3.8),
                dpi=100,
                facecolor="#151F32"
            )

            axis1 = figure.add_subplot(121)
            axis2 = figure.add_subplot(122)

            matrices_to_draw = [
                (axis1, L, "Lower Matrix (L)"),
                (axis2, U, "Upper Matrix (U)")
            ]

            for axis, matrix, title in matrices_to_draw:

                axis.set_facecolor("#151F32")

                image = axis.imshow(
                    matrix,
                    cmap="Blues",
                    aspect="auto"
                )

                axis.set_title(
                    title,
                    color="#F8FAFC",
                    fontsize=11,
                    pad=12
                )

                axis.set_xlabel(
                    "Column",
                    color="#CBD5E1"
                )

                axis.set_ylabel(
                    "Row",
                    color="#CBD5E1"
                )

                axis.tick_params(
                    colors="#CBD5E1"
                )

                for i, row in enumerate(matrix):

                    for j, value in enumerate(row):

                        axis.text(
                            j,
                            i,
                            f"{float(value):.3g}",
                            ha="center",
                            va="center",
                            color="black",
                            fontsize=9,
                            fontweight="bold"
                        )

                figure.colorbar(
                    image,
                    ax=axis,
                    fraction=0.046,
                    pad=0.04
                )

            figure.tight_layout()

            canvas = FigureCanvasTkAgg(
                figure,
                master=parent
            )

            canvas.draw()

            canvas.get_tk_widget().pack(
                fill="x",
                padx=12,
                pady=12
            )

        except Exception as error:

            ctk.CTkLabel(
                parent,
                text=f"Matrix visualization unavailable: {error}",
                text_color="#EF4444",
                wraplength=800
            ).pack(
                padx=15,
                pady=15
            )

    # ==========================================
    # CALCULATION TABLE
    # ==========================================

    def create_table(self):

        card = self.create_section(
            "Calculation Table",
            "ITERATION DATA"
        )

        columns = self.data.get(
            "columns",
            []
        )

        rows = self.data.get(
            "rows",
            []
        )

        if not columns:

            ctk.CTkLabel(
                card,
                text="No table data available.",
                text_color="#94A3B8"
            ).pack(
                padx=15,
                pady=15
            )

            return

        table_frame = ctk.CTkFrame(
            card,
            fg_color="#0C1424",
            corner_radius=10
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=12
        )

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Numerix.Treeview",
            background="#0C1424",
            foreground="#E2E8F0",
            fieldbackground="#0C1424",
            rowheight=34,
            font=(FONT_FAMILY, 10),
            borderwidth=0
        )

        style.configure(
            "Numerix.Treeview.Heading",
            background="#1E3A5F",
            foreground="#FFFFFF",
            font=(FONT_FAMILY, 10, "bold"),
            relief="flat"
        )

        style.map(
            "Numerix.Treeview",
            background=[
                ("selected", "#1D4ED8")
            ],
            foreground=[
                ("selected", "#FFFFFF")
            ]
        )

        tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=9,
            style="Numerix.Treeview"
        )

        for column in columns:

            tree.heading(
                column,
                text=column
            )

            tree.column(
                column,
                anchor="center",
                width=135,
                minwidth=90
            )

        for row in rows:

            tree.insert(
                "",
                "end",
                values=[
                    "N/A" if value is None else value
                    for value in row
                ]
            )

        vertical_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=tree.yview
        )

        horizontal_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=tree.xview
        )

        tree.configure(
            yscrollcommand=vertical_scrollbar.set,
            xscrollcommand=horizontal_scrollbar.set
        )

        tree.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        vertical_scrollbar.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        horizontal_scrollbar.grid(
            row=1,
            column=0,
            sticky="ew"
        )

        table_frame.grid_rowconfigure(
            0,
            weight=1
        )

        table_frame.grid_columnconfigure(
            0,
            weight=1
        )

    # ==========================================
    # MATHEMATICAL EXPLANATION
    # ==========================================

    def create_explanation(self):

        card = self.create_section(
            "Mathematical Explanation",
            "STEP-BY-STEP BREAKDOWN"
        )

        method_name = self.data.get(
            "method",
            ""
        )

        method_id = METHOD_IDS.get(
            method_name,
            method_name.lower().replace(" ", "_")
        )

        try:

            self.explanation = generate_explanation(
                method_id,
                self.data
            )

            explanation = self.explanation

            title = explanation.get(
                "title",
                "Mathematical Explanation"
            )

            steps = explanation.get(
                "steps",
                []
            )

            ctk.CTkLabel(
                card,
                text=title,
                font=(FONT_FAMILY, 16, "bold"),
                text_color="#38BDF8"
            ).pack(
                anchor="w",
                padx=18,
                pady=(13, 8)
            )

            if not steps:

                ctk.CTkLabel(
                    card,
                    text="No explanation steps available.",
                    text_color="#94A3B8"
                ).pack(
                    padx=18,
                    pady=12
                )

            for index, step in enumerate(steps, start=1):

                step_frame = ctk.CTkFrame(
                    card,
                    fg_color="#0C1424",
                    corner_radius=11,
                    border_width=1,
                    border_color="#26364F"
                )

                step_frame.pack(
                    fill="x",
                    padx=15,
                    pady=6
                )

                top = ctk.CTkFrame(
                    step_frame,
                    fg_color="transparent"
                )

                top.pack(
                    fill="x",
                    padx=12,
                    pady=(10, 3)
                )

                ctk.CTkLabel(
                    top,
                    text=f"{index:02d}",
                    width=30,
                    height=28,
                    corner_radius=8,
                    fg_color="#1E3A5F",
                    text_color="#38BDF8",
                    font=(FONT_FAMILY, 10, "bold")
                ).pack(side="left")

                ctk.CTkLabel(
                    top,
                    text=f"STEP {index}",
                    font=(FONT_FAMILY, 10, "bold"),
                    text_color="#60A5FA"
                ).pack(side="left", padx=10)

                ctk.CTkLabel(
                    step_frame,
                    text=str(step),
                    font=("Consolas", 12),
                    text_color="#E2E8F0",
                    justify="left",
                    anchor="w",
                    wraplength=850
                ).pack(
                    fill="x",
                    padx=15,
                    pady=(7, 13)
                )

        except Exception as error:

            self.explanation = {
                "title": "Explanation Error",
                "steps": [
                    f"Unable to generate explanation: {error}"
                ]
            }

            ctk.CTkLabel(
                card,
                text=f"Explanation Error: {error}",
                text_color="#EF4444",
                wraplength=850
            ).pack(
                padx=15,
                pady=15
            )

    # ==========================================
    # ADDITIONAL DETAILS
    # ==========================================

    def create_details(self):

        card = self.create_section(
            "Additional Information",
            "COMPUTATION DETAILS"
        )

        details = self.data.get(
            "details",
            "No additional information."
        )

        details_box = ctk.CTkTextbox(
            card,
            height=125,
            corner_radius=10,
            fg_color="#0C1424",
            text_color="#CBD5E1",
            font=("Consolas", 11),
            border_width=1,
            border_color="#26364F",
            wrap="word"
        )

        details_box.pack(
            fill="x",
            padx=15,
            pady=12
        )

        details_box.insert(
            "1.0",
            str(details)
        )

        details_box.configure(
            state="disabled"
        )

    # ==========================================
    # REUSABLE SECTION
    # ==========================================

    def create_section(self, title, subtitle=None):

        card = ctk.CTkFrame(
            self.content,
            fg_color="#151F32",
            corner_radius=16,
            border_width=1,
            border_color="#293951"
        )

        card.pack(
            fill="x",
            padx=10,
            pady=10
        )

        heading = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        heading.pack(
            fill="x",
            padx=18,
            pady=(15, 5)
        )

        ctk.CTkLabel(
            heading,
            text=title,
            font=(FONT_FAMILY, 18, "bold"),
            text_color="#F8FAFC"
        ).pack(anchor="w")

        if subtitle:

            ctk.CTkLabel(
                heading,
                text=subtitle,
                font=(FONT_FAMILY, 9, "bold"),
                text_color="#38BDF8"
            ).pack(
                anchor="w",
                pady=(4, 0)
            )

        return card

    # ==========================================
    # EXPORT BUTTONS
    # ==========================================

    def create_export_buttons(self):

        card = self.create_section(
            "Export Report",
            "SAVE YOUR COMPUTATION"
        )

        buttons = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        buttons.pack(
            fill="x",
            padx=15,
            pady=15
        )

        ctk.CTkButton(
            buttons,
            text="▦   Export to Excel",
            height=45,
            corner_radius=10,
            fg_color="#15803D",
            hover_color="#166534",
            font=(FONT_FAMILY, 12, "bold"),
            command=self.save_excel
        ).pack(
            side="left",
            expand=True,
            fill="x",
            padx=5
        )

        ctk.CTkButton(
            buttons,
            text="▤   Export to PDF",
            height=45,
            corner_radius=10,
            fg_color="#B91C1C",
            hover_color="#991B1B",
            font=(FONT_FAMILY, 12, "bold"),
            command=self.save_pdf
        ).pack(
            side="left",
            expand=True,
            fill="x",
            padx=5
        )

    # ==========================================
    # SAVE EXCEL
    # ==========================================

    def save_excel(self):

        filename = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[
                ("Excel Files", "*.xlsx")
            ],
            title="Save Excel Results"
        )

        if not filename:
            return

        try:

            export_excel(
                self.data["method"],
                self.data["summary"],
                self.data["columns"],
                self.data["rows"],
                filename,
                explanation=self.explanation
            )

            messagebox.showinfo(
                "Export Successful",
                "Excel file saved successfully with mathematical steps.",
                parent=self
            )

        except Exception as error:

            messagebox.showerror(
                "Export Error",
                str(error),
                parent=self
            )

    # ==========================================
    # SAVE PDF
    # ==========================================

    def save_pdf(self):

        filename = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[
                ("PDF Files", "*.pdf")
            ],
            title="Save PDF Results"
        )

        if not filename:
            return

        try:

            export_pdf(
                self.data["method"],
                self.data["summary"],
                self.data["columns"],
                self.data["rows"],
                filename,
                explanation=self.explanation
            )

            messagebox.showinfo(
                "Export Successful",
                "PDF file saved successfully with mathematical steps.",
                parent=self
            )

        except Exception as error:

            messagebox.showerror(
                "Export Error",
                str(error),
                parent=self
            )

    # ==========================================
    # FOOTER
    # ==========================================

    def create_footer(self):

        footer = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        footer.pack(
            fill="x",
            padx=15,
            pady=(10, 20)
        )

        ctk.CTkLabel(
            footer,
            text="NUMERIX 2.0",
            font=(FONT_FAMILY, 10, "bold"),
            text_color="#64748B"
        ).pack(side="left")

        ctk.CTkLabel(
            footer,
            text="NUMERICAL COMPUTING STUDIO",
            font=(FONT_FAMILY, 9, "bold"),
            text_color="#64748B"
        ).pack(side="right")