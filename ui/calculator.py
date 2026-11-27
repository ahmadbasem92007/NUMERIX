import customtkinter as ctk
from tkinter import messagebox

from services.accuracy import calculate_residual

from core.doolittle import doolittle
from core.jacobi import jacobi
from core.gauss_seidel import gauss_seidel
from core.bisection import bisection
from core.false_position import false_position

from services.history_manager import save_history

from services.validation import (
    validate_matrix,
    validate_initial_guess,
    validate_iterations,
    validate_interval,
    validate_diagonal,
    check_diagonal_dominance,
    validate_function_values
)

from config import COLORS, FONT_FAMILY


METHOD_NAMES = {
    "doolittle": "Doolittle Method",
    "jacobi": "Jacobi Method",
    "gauss_seidel": "Gauss-Seidel Method",
    "bisection": "Bisection Method",
    "false_position": "False Position Method"
}

METHOD_INFO = {
    "doolittle": {
        "category": "LINEAR SYSTEMS",
        "icon": "◈",
        "color": "#38BDF8",
        "description": "Solve linear systems using LU decomposition.",
        "guide": "Enter the coefficient matrix A and constants vector b."
    },
    "jacobi": {
        "category": "ITERATIVE METHODS",
        "icon": "⟳",
        "color": "#A78BFA",
        "description": "Find approximate solutions through iterative calculations.",
        "guide": "Enter matrix A, vector b, initial guess and convergence parameters."
    },
    "gauss_seidel": {
        "category": "ITERATIVE METHODS",
        "icon": "∑",
        "color": "#34D399",
        "description": "Calculate improved solutions using updated values in each iteration.",
        "guide": "Enter matrix A, vector b, initial guess and convergence parameters."
    },
    "bisection": {
        "category": "ROOT FINDING",
        "icon": "÷",
        "color": "#FBBF24",
        "description": "Approximate equation roots by repeatedly dividing an interval.",
        "guide": "Enter the function and the lower and upper interval bounds."
    },
    "false_position": {
        "category": "ROOT FINDING",
        "icon": "ƒ",
        "color": "#FB7185",
        "description": "Estimate equation roots using linear interpolation.",
        "guide": "Enter the function and the lower and upper interval bounds."
    }
}


class Calculator(ctk.CTkFrame):

    def __init__(self, parent, method, go_back, show_results):

        super().__init__(
            parent,
            fg_color="#0B1120",
            corner_radius=0
        )

        self.method = method
        self.go_back = go_back
        self.show_results = show_results

        self.info = METHOD_INFO[self.method]
        self.accent = self.info["color"]

        self.build_interface()

    # ==========================================
    # MAIN INTERFACE
    # ==========================================

    def build_interface(self):

        self.container = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            scrollbar_button_color="#334155",
            scrollbar_button_hover_color="#64748B"
        )

        self.container.pack(
            fill="both",
            expand=True
        )

        self.create_header()
        self.create_method_banner()
        self.create_input_section()
        self.create_calculate_button()
        self.create_footer()

    # ==========================================
    # HEADER
    # ==========================================

    def create_header(self):

        header = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )

        header.pack(
            fill="x",
            padx=35,
            pady=(25, 10)
        )

        ctk.CTkButton(
            header,
            text="←  Dashboard",
            width=125,
            height=34,
            corner_radius=9,
            fg_color="#172338",
            hover_color="#26364F",
            text_color="#CBD5E1",
            font=(FONT_FAMILY, 11, "bold"),
            command=self.go_back
        ).pack(anchor="w")

        title_row = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )

        title_row.pack(
            fill="x",
            pady=(20, 0)
        )

        ctk.CTkLabel(
            title_row,
            text="COMPUTATION WORKSPACE",
            font=(FONT_FAMILY, 10, "bold"),
            text_color="#64748B"
        ).pack(anchor="w")

        ctk.CTkLabel(
            title_row,
            text="Configure Your Calculation",
            font=(FONT_FAMILY, 27, "bold"),
            text_color="#F8FAFC"
        ).pack(anchor="w", pady=(5, 0))

        ctk.CTkLabel(
            title_row,
            text="Provide your mathematical inputs and configure the solver.",
            font=(FONT_FAMILY, 12),
            text_color="#94A3B8"
        ).pack(anchor="w", pady=(5, 0))

    # ==========================================
    # METHOD BANNER
    # ==========================================

    def create_method_banner(self):

        banner = ctk.CTkFrame(
            self.container,
            fg_color="#14213A",
            corner_radius=17,
            border_width=1,
            border_color="#263B5C"
        )

        banner.pack(
            fill="x",
            padx=35,
            pady=(12, 20)
        )

        left = ctk.CTkFrame(
            banner,
            fg_color="transparent"
        )

        left.pack(
            side="left",
            fill="both",
            expand=True,
            padx=20,
            pady=18
        )

        ctk.CTkLabel(
            left,
            text=self.info["category"],
            font=(FONT_FAMILY, 9, "bold"),
            text_color=self.accent
        ).pack(anchor="w")

        ctk.CTkLabel(
            left,
            text=METHOD_NAMES[self.method],
            font=(FONT_FAMILY, 22, "bold"),
            text_color="#FFFFFF"
        ).pack(anchor="w", pady=(5, 3))

        ctk.CTkLabel(
            left,
            text=self.info["description"],
            font=(FONT_FAMILY, 11),
            text_color="#B6C6DF",
            wraplength=650,
            justify="left"
        ).pack(anchor="w")

        icon_box = ctk.CTkFrame(
            banner,
            fg_color="#203451",
            corner_radius=14,
            width=75,
            height=75
        )

        icon_box.pack(
            side="right",
            padx=22,
            pady=15
        )

        icon_box.pack_propagate(False)

        ctk.CTkLabel(
            icon_box,
            text=self.info["icon"],
            font=(FONT_FAMILY, 35, "bold"),
            text_color=self.accent
        ).pack(expand=True)

    # ==========================================
    # INPUT SECTION
    # ==========================================

    def create_input_section(self):

        section_header = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )

        section_header.pack(
            fill="x",
            padx=35,
            pady=(0, 10)
        )

        ctk.CTkLabel(
            section_header,
            text="Input Configuration",
            font=(FONT_FAMILY, 19, "bold"),
            text_color="#F8FAFC"
        ).pack(anchor="w")

        ctk.CTkLabel(
            section_header,
            text=self.info["guide"],
            font=(FONT_FAMILY, 11),
            text_color="#94A3B8"
        ).pack(anchor="w", pady=(4, 0))

        self.form = ctk.CTkFrame(
            self.container,
            fg_color="#151F32",
            corner_radius=17,
            border_width=1,
            border_color="#293951"
        )

        self.form.pack(
            fill="x",
            padx=35,
            pady=(5, 15)
        )

        if self.method == "doolittle":

            self.create_matrix_inputs()

        elif self.method in ("jacobi", "gauss_seidel"):

            self.create_matrix_inputs()
            self.create_iteration_inputs()

        else:

            self.create_root_inputs()

    # ==========================================
    # SECTION LABEL
    # ==========================================

    def add_label(self, text, number=None):

        label_frame = ctk.CTkFrame(
            self.form,
            fg_color="transparent"
        )

        label_frame.pack(
            fill="x",
            padx=20,
            pady=(17, 5)
        )

        if number:

            ctk.CTkLabel(
                label_frame,
                text=number,
                width=25,
                height=25,
                corner_radius=7,
                fg_color="#263B5A",
                text_color=self.accent,
                font=(FONT_FAMILY, 10, "bold")
            ).pack(side="left", padx=(0, 9))

        ctk.CTkLabel(
            label_frame,
            text=text,
            font=(FONT_FAMILY, 12, "bold"),
            text_color="#E2E8F0"
        ).pack(side="left")

    # ==========================================
    # TEXTBOX COMPONENT
    # ==========================================

    def add_textbox(self, height=100, placeholder=""):

        textbox = ctk.CTkTextbox(
            self.form,
            height=height,
            corner_radius=10,
            font=("Consolas", 13),
            fg_color="#0C1424",
            text_color="#E2E8F0",
            border_width=1,
            border_color="#334155",
            wrap="none"
        )

        textbox.pack(
            fill="x",
            padx=20,
            pady=(3, 5)
        )

        if placeholder:
            textbox.insert("1.0", placeholder)

        return textbox

    # ==========================================
    # ENTRY COMPONENT
    # ==========================================

    def add_entry(self, placeholder="", default=""):

        entry = ctk.CTkEntry(
            self.form,
            height=42,
            corner_radius=9,
            font=(FONT_FAMILY, 12),
            fg_color="#0C1424",
            text_color="#F8FAFC",
            border_width=1,
            border_color="#334155",
            placeholder_text=placeholder
        )

        entry.pack(
            fill="x",
            padx=20,
            pady=(3, 5)
        )

        if default:
            entry.insert(0, default)

        return entry

    # ==========================================
    # MATRIX INPUTS
    # ==========================================

    def create_matrix_inputs(self):

        self.add_label(
            "Coefficient Matrix A",
            "01"
        )

        self.matrix_input = self.add_textbox(
            115,
            "4 1\n2 3"
        )

        ctk.CTkLabel(
            self.form,
            text="Enter each matrix row on a separate line.",
            font=(FONT_FAMILY, 9),
            text_color="#64748B"
        ).pack(anchor="w", padx=22, pady=(0, 7))

        self.add_label(
            "Constants Vector b",
            "02"
        )

        self.vector_input = self.add_textbox(
            65,
            "9 8"
        )

        ctk.CTkLabel(
            self.form,
            text="Separate values using spaces or commas.",
            font=(FONT_FAMILY, 9),
            text_color="#64748B"
        ).pack(anchor="w", padx=22, pady=(0, 5))

        if self.method in ("jacobi", "gauss_seidel"):

            self.add_label(
                "Initial Guess x0",
                "03"
            )

            self.initial_input = self.add_textbox(
                65,
                "0 0"
            )

            ctk.CTkLabel(
                self.form,
                text="Provide one initial value for each unknown.",
                font=(FONT_FAMILY, 9),
                text_color="#64748B"
            ).pack(anchor="w", padx=22, pady=(0, 7))

    # ==========================================
    # ITERATION PARAMETERS
    # ==========================================

    def create_iteration_inputs(self):

        separator = ctk.CTkFrame(
            self.form,
            height=1,
            fg_color="#293951"
        )

        separator.pack(
            fill="x",
            padx=20,
            pady=(17, 5)
        )

        self.add_label(
            "Solver Parameters",
            "04"
        )

        parameters = ctk.CTkFrame(
            self.form,
            fg_color="transparent"
        )

        parameters.pack(
            fill="x",
            padx=15,
            pady=(3, 12)
        )

        parameters.grid_columnconfigure(
            (0, 1),
            weight=1
        )

        tolerance_card = ctk.CTkFrame(
            parameters,
            fg_color="#1B2940",
            corner_radius=11
        )

        tolerance_card.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=5,
            pady=5
        )

        ctk.CTkLabel(
            tolerance_card,
            text="TOLERANCE",
            font=(FONT_FAMILY, 9, "bold"),
            text_color="#94A3B8"
        ).pack(anchor="w", padx=12, pady=(11, 3))

        self.tolerance_input = ctk.CTkEntry(
            tolerance_card,
            height=37,
            fg_color="#0C1424",
            border_color="#334155",
            corner_radius=8,
            font=("Consolas", 12)
        )

        self.tolerance_input.pack(
            fill="x",
            padx=10,
            pady=(0, 11)
        )

        self.tolerance_input.insert(0, "0.0001")

        iterations_card = ctk.CTkFrame(
            parameters,
            fg_color="#1B2940",
            corner_radius=11
        )

        iterations_card.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=5,
            pady=5
        )

        ctk.CTkLabel(
            iterations_card,
            text="MAX ITERATIONS",
            font=(FONT_FAMILY, 9, "bold"),
            text_color="#94A3B8"
        ).pack(anchor="w", padx=12, pady=(11, 3))

        self.iterations_input = ctk.CTkEntry(
            iterations_card,
            height=37,
            fg_color="#0C1424",
            border_color="#334155",
            corner_radius=8,
            font=("Consolas", 12)
        )

        self.iterations_input.pack(
            fill="x",
            padx=10,
            pady=(0, 11)
        )

        self.iterations_input.insert(0, "100")

    # ==========================================
    # ROOT FINDING INPUTS
    # ==========================================

    def create_root_inputs(self):

        self.add_label(
            "Mathematical Function f(x)",
            "01"
        )

        self.function_input = self.add_entry(
            "Example: x**3 - x - 2",
            "x**3 - x - 2"
        )

        ctk.CTkLabel(
            self.form,
            text="Use Python-style mathematical notation. Example: x**2 - 4",
            font=(FONT_FAMILY, 9),
            text_color="#64748B"
        ).pack(anchor="w", padx=22, pady=(0, 7))

        self.add_label(
            "Search Interval",
            "02"
        )

        interval = ctk.CTkFrame(
            self.form,
            fg_color="transparent"
        )

        interval.pack(
            fill="x",
            padx=15,
            pady=5
        )

        interval.grid_columnconfigure(
            (0, 1),
            weight=1
        )

        lower_card = ctk.CTkFrame(
            interval,
            fg_color="#1B2940",
            corner_radius=10
        )

        lower_card.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=5
        )

        ctk.CTkLabel(
            lower_card,
            text="LOWER BOUND (a)",
            font=(FONT_FAMILY, 9, "bold"),
            text_color="#94A3B8"
        ).pack(anchor="w", padx=11, pady=(10, 3))

        self.a_input = ctk.CTkEntry(
            lower_card,
            height=37,
            fg_color="#0C1424",
            border_color="#334155",
            corner_radius=8
        )

        self.a_input.pack(
            fill="x",
            padx=9,
            pady=(0, 10)
        )

        self.a_input.insert(0, "1")

        upper_card = ctk.CTkFrame(
            interval,
            fg_color="#1B2940",
            corner_radius=10
        )

        upper_card.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=5
        )

        ctk.CTkLabel(
            upper_card,
            text="UPPER BOUND (b)",
            font=(FONT_FAMILY, 9, "bold"),
            text_color="#94A3B8"
        ).pack(anchor="w", padx=11, pady=(10, 3))

        self.b_input = ctk.CTkEntry(
            upper_card,
            height=37,
            fg_color="#0C1424",
            border_color="#334155",
            corner_radius=8
        )

        self.b_input.pack(
            fill="x",
            padx=9,
            pady=(0, 10)
        )

        self.b_input.insert(0, "2")

        self.add_label(
            "Solver Parameters",
            "03"
        )

        parameters = ctk.CTkFrame(
            self.form,
            fg_color="transparent"
        )

        parameters.pack(
            fill="x",
            padx=15,
            pady=(3, 12)
        )

        parameters.grid_columnconfigure(
            (0, 1),
            weight=1
        )

        tolerance_card = ctk.CTkFrame(
            parameters,
            fg_color="#1B2940",
            corner_radius=10
        )

        tolerance_card.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=5
        )

        ctk.CTkLabel(
            tolerance_card,
            text="TOLERANCE",
            font=(FONT_FAMILY, 9, "bold"),
            text_color="#94A3B8"
        ).pack(anchor="w", padx=11, pady=(10, 3))

        self.tolerance_input = ctk.CTkEntry(
            tolerance_card,
            height=37,
            fg_color="#0C1424",
            border_color="#334155",
            corner_radius=8
        )

        self.tolerance_input.pack(
            fill="x",
            padx=9,
            pady=(0, 10)
        )

        self.tolerance_input.insert(0, "0.0001")

        iterations_card = ctk.CTkFrame(
            parameters,
            fg_color="#1B2940",
            corner_radius=10
        )

        iterations_card.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=5
        )

        ctk.CTkLabel(
            iterations_card,
            text="MAX ITERATIONS",
            font=(FONT_FAMILY, 9, "bold"),
            text_color="#94A3B8"
        ).pack(anchor="w", padx=11, pady=(10, 3))

        self.iterations_input = ctk.CTkEntry(
            iterations_card,
            height=37,
            fg_color="#0C1424",
            border_color="#334155",
            corner_radius=8
        )

        self.iterations_input.pack(
            fill="x",
            padx=9,
            pady=(0, 10)
        )

        self.iterations_input.insert(0, "100")

    # ==========================================
    # CALCULATE BUTTON
    # ==========================================

    def create_calculate_button(self):

        button_area = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )

        button_area.pack(
            fill="x",
            padx=35,
            pady=(5, 15)
        )

        self.calculate_button = ctk.CTkButton(
            button_area,
            text="▶     COMPUTE SOLUTION",
            height=52,
            corner_radius=12,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            text_color="#FFFFFF",
            font=(FONT_FAMILY, 14, "bold"),
            command=self.calculate
        )

        self.calculate_button.pack(
            fill="x"
        )

        ctk.CTkLabel(
            button_area,
            text="NUMERIX ENGINE  •  NUMERICAL COMPUTATION",
            font=(FONT_FAMILY, 9, "bold"),
            text_color="#64748B"
        ).pack(pady=(11, 0))

    # ==========================================
    # FOOTER
    # ==========================================

    def create_footer(self):

        footer = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )

        footer.pack(
            fill="x",
            padx=35,
            pady=(0, 22)
        )

        ctk.CTkLabel(
            footer,
            text="NUMERIX 2.0",
            font=(FONT_FAMILY, 9, "bold"),
            text_color="#64748B"
        ).pack(side="left")

        ctk.CTkLabel(
            footer,
            text="ACCURACY  •  ANALYSIS  •  PERFORMANCE",
            font=(FONT_FAMILY, 9, "bold"),
            text_color="#64748B"
        ).pack(side="right")

    # ==========================================
    # NUMBER PARSER
    # ==========================================

    @staticmethod
    def parse_numbers(text):

        return [
            float(value)
            for value in text.replace(",", " ").split()
        ]

    # ==========================================
    # RESIDUAL ANALYSIS DISPLAY
    # ==========================================

    @staticmethod
    def format_accuracy_details(accuracy):

        residual = accuracy["residual_vector"]
        absolute = accuracy["absolute_residual"]
        relative = accuracy["relative_residual"]
        quality = accuracy["quality"]

        return (
            "\n\nResidual Error Analysis:\n"
            f"Residual Vector: {residual}\n"
            f"Absolute Residual: {absolute:.10e}\n"
            f"Relative Residual: {relative:.10e}\n"
            f"Solution Quality: {quality}"
        )

    # ==========================================
    # MAIN CALCULATION
    # ==========================================

    def calculate(self):

        self.calculate_button.configure(
            text="CALCULATING...",
            state="disabled"
        )

        try:

            # ==================================
            # DOOLITTLE
            # ==================================

            if self.method == "doolittle":

                A = [
                    self.parse_numbers(row)
                    for row in self.matrix_input.get(
                        "1.0",
                        "end"
                    ).strip().splitlines()
                    if row.strip()
                ]

                b = self.parse_numbers(
                    self.vector_input.get(
                        "1.0",
                        "end"
                    ).strip()
                )

                A, b = validate_matrix(A, b)

                L, U, x = doolittle(A, b)

                accuracy = calculate_residual(A, b, x)

                data = {

                    "method": METHOD_NAMES[self.method],

                    "summary": f"Solution: {x}",

                    "columns": [
                        "Variable",
                        "Value"
                    ],

                    "rows": [
                        [f"x{i + 1}", value]
                        for i, value in enumerate(x)
                    ],

                    "details": (
                        f"L Matrix:\n{L}\n\n"
                        f"U Matrix:\n{U}"
                        + self.format_accuracy_details(accuracy)
                    ),

                    "inputs": {
                        "A": A.tolist(),
                        "b": b.tolist()
                    },

                    "L": L.tolist(),
                    "U": U.tolist(),

                    "matrices": {
                        "L": L.tolist(),
                        "U": U.tolist()
                    },

                    "accuracy": accuracy
                }

            # ==================================
            # JACOBI / GAUSS-SEIDEL
            # ==================================

            elif self.method in ("jacobi", "gauss_seidel"):

                A = [
                    self.parse_numbers(row)
                    for row in self.matrix_input.get(
                        "1.0",
                        "end"
                    ).strip().splitlines()
                    if row.strip()
                ]

                b = self.parse_numbers(
                    self.vector_input.get(
                        "1.0",
                        "end"
                    ).strip()
                )

                x0 = self.parse_numbers(
                    self.initial_input.get(
                        "1.0",
                        "end"
                    ).strip()
                )

                A, b = validate_matrix(A, b)

                x0 = validate_initial_guess(
                    x0,
                    len(b)
                )

                tolerance, max_iterations = validate_iterations(
                    self.tolerance_input.get(),
                    self.iterations_input.get()
                )

                validate_diagonal(A)

                convergence = check_diagonal_dominance(A)

                solver = (
                    jacobi
                    if self.method == "jacobi"
                    else gauss_seidel
                )

                x, count, error, converged, history = solver(
                    A,
                    b,
                    x0,
                    tolerance,
                    max_iterations
                )

                accuracy = calculate_residual(A, b, x)

                convergence_details = (
                    f"Convergence Analysis:\n"
                    f"{convergence['status']}\n"
                    f"{convergence['message']}"
                )

                data = {

                    "method": METHOD_NAMES[self.method],

                    "summary": (
                        f"Solution: {x} | "
                        f"Converged: {converged}"
                    ),

                    "columns": [
                        "Iteration",
                        "Solution",
                        "Error"
                    ],

                    "rows": [
                        [
                            item["iteration"],
                            str(item["solution"]),
                            item["error"]
                        ]
                        for item in history
                    ],

                    "details": (
                        f"Iterations: {count}\n"
                        f"Final Error: {error}\n"
                        f"Converged: {converged}\n\n"
                        f"{convergence_details}"
                        + self.format_accuracy_details(accuracy)
                    ),

                    "inputs": {
                        "A": A.tolist(),
                        "b": b.tolist(),
                        "x0": x0.tolist(),
                        "tolerance": tolerance,
                        "max_iterations": max_iterations
                    },

                    "convergence": convergence,

                    "converged": converged,

                    "accuracy": accuracy
                }

            # ==================================
            # BISECTION / FALSE POSITION
            # ==================================

            else:

                function_text = self.function_input.get().strip()

                a = float(self.a_input.get())
                b = float(self.b_input.get())

                tolerance, max_iterations = validate_iterations(
                    self.tolerance_input.get(),
                    self.iterations_input.get()
                )

                a, b = validate_interval(a, b)

                fa, fb = validate_function_values(
                    function_text,
                    a,
                    b
                )

                solver = (
                    bisection
                    if self.method == "bisection"
                    else false_position
                )

                history = solver(
                    function_text,
                    a,
                    b,
                    tolerance,
                    max_iterations
                )

                if not history:
                    raise ValueError(
                        "The solver did not return any calculation steps."
                    )

                last = history[-1]

                data = {

                    "method": METHOD_NAMES[self.method],

                    "summary": (
                        f"Approximate Root: "
                        f"{last['c']:.8f}"
                    ),

                    "columns": [
                        "Iteration",
                        "a",
                        "b",
                        "c",
                        "f(c)",
                        "Error"
                    ],

                    "rows": [
                        [
                            item["iteration"],
                            item["a"],
                            item["b"],
                            item["c"],
                            item["f(c)"],
                            item["error"]
                        ]
                        for item in history
                    ],

                    "details": (
                        f"Function: {function_text}\n"
                        f"f(a): {fa}\n"
                        f"f(b): {fb}\n"
                        f"Approximate Root: {last['c']}\n"
                        f"Function Value: {last['f(c)']}\n"
                        f"Iterations: {len(history)}"
                    ),

                    "inputs": {
                        "function": function_text,
                        "a": a,
                        "b": b,
                        "tolerance": tolerance,
                        "max_iterations": max_iterations
                    }
                }

            # ==================================
            # SAVE HISTORY
            # ==================================

            save_history(
                method=data["method"],
                inputs=data["details"],
                result=data["summary"]
            )

            # ==================================
            # SHOW RESULTS
            # ==================================

            self.show_results(data)

        except Exception as error:

            messagebox.showerror(
                "Calculation Error",
                str(error),
                parent=self
            )

        finally:

            self.calculate_button.configure(
                text="▶     COMPUTE SOLUTION",
                state="normal"
            )