import numpy as np


def format_number(value):
    return f"{float(value):.6f}".rstrip("0").rstrip(".")


def format_vector(vector):
    return "[" + ", ".join(
        format_number(value) for value in vector
    ) + "]"


def format_matrix(matrix):
    return "\n".join(
        "[" + ", ".join(
            format_number(value) for value in row
        ) + "]"
        for row in matrix
    )


def generate_explanation(method, data=None):

    data = data or {}

    inputs = data.get("inputs", {})
    rows = data.get("rows", [])

    steps = []

    # ==========================================
    # DOOLITTLE METHOD
    # ==========================================

    if method == "doolittle":

        A = np.array(inputs["A"], dtype=float)
        b = np.array(inputs["b"], dtype=float)

        n = len(b)

        L = np.eye(n)
        U = np.zeros((n, n))

        steps.append("STEP 1: Original System")

        steps.append(
            f"Coefficient Matrix A:\n{format_matrix(A)}"
        )

        steps.append(
            f"Constants Vector b:\n{format_vector(b)}"
        )

        steps.append("STEP 2: LU Decomposition")

        for i in range(n):

            for k in range(i, n):

                U[i, k] = A[i, k] - sum(
                    L[i, j] * U[j, k]
                    for j in range(i)
                )

            if abs(U[i, i]) < 1e-12:
                raise ValueError(
                    "Doolittle explanation cannot continue: zero pivot."
                )

            for k in range(i + 1, n):

                L[k, i] = (
                    A[k, i] - sum(
                        L[k, j] * U[j, i]
                        for j in range(i)
                    )
                ) / U[i, i]

        steps.append(
            f"Lower Triangular Matrix L:\n{format_matrix(L)}"
        )

        steps.append(
            f"Upper Triangular Matrix U:\n{format_matrix(U)}"
        )

        steps.append("STEP 3: Forward Substitution")

        y = np.zeros(n)

        for i in range(n):

            summation = sum(
                L[i, j] * y[j]
                for j in range(i)
            )

            y[i] = b[i] - summation

            steps.append(
                f"Calculate y{i + 1}:\n"
                f"y{i + 1} = {format_number(b[i])} "
                f"- {format_number(summation)}\n"
                f"y{i + 1} = {format_number(y[i])}"
            )

        steps.append("STEP 4: Backward Substitution")

        x = np.zeros(n)

        for i in range(n - 1, -1, -1):

            summation = sum(
                U[i, j] * x[j]
                for j in range(i + 1, n)
            )

            x[i] = (
                y[i] - summation
            ) / U[i, i]

            steps.append(
                f"Calculate x{i + 1}:\n"
                f"x{i + 1} = "
                f"({format_number(y[i])} "
                f"- {format_number(summation)}) "
                f"/ {format_number(U[i, i])}\n"
                f"x{i + 1} = {format_number(x[i])}"
            )

        steps.append(
            f"FINAL SOLUTION:\n{format_vector(x)}"
        )

    # ==========================================
    # JACOBI METHOD
    # ==========================================

    elif method == "jacobi":

        A = np.array(inputs["A"], dtype=float)
        b = np.array(inputs["b"], dtype=float)
        x = np.array(inputs["x0"], dtype=float)

        tolerance = inputs["tolerance"]

        steps.append("STEP 1: Initial Data")

        steps.append(
            f"Initial Guess:\n{format_vector(x)}"
        )

        steps.append(
            f"Tolerance = {tolerance}"
        )

        steps.append("STEP 2: Iteration Calculations")

        for row in rows:

            iteration = int(row[0])

            old_x = x.copy()
            new_x = np.zeros(len(b))

            details = [
                f"ITERATION {iteration}"
            ]

            for i in range(len(b)):

                summation = sum(
                    A[i, j] * old_x[j]
                    for j in range(len(b))
                    if j != i
                )

                new_x[i] = (
                    b[i] - summation
                ) / A[i, i]

                details.append(
                    f"x{i + 1} = "
                    f"({format_number(b[i])} - "
                    f"{format_number(summation)}) / "
                    f"{format_number(A[i, i])}"
                    f" = {format_number(new_x[i])}"
                )

            error = np.max(np.abs(new_x - old_x))

            details.append(
                f"New Solution: {format_vector(new_x)}"
            )

            details.append(
                f"Maximum Error = {format_number(error)}"
            )

            steps.append("\n".join(details))

            x = new_x.copy()

        steps.append(
            f"FINAL SOLUTION:\n{format_vector(x)}"
        )

        steps.append(
            f"Stopping Tolerance = {tolerance}"
        )

    # ==========================================
    # GAUSS-SEIDEL METHOD
    # ==========================================

    elif method == "gauss_seidel":

        A = np.array(inputs["A"], dtype=float)
        b = np.array(inputs["b"], dtype=float)
        x = np.array(inputs["x0"], dtype=float)

        tolerance = inputs["tolerance"]

        steps.append("STEP 1: Initial Data")

        steps.append(
            f"Initial Guess:\n{format_vector(x)}"
        )

        steps.append(
            f"Tolerance = {tolerance}"
        )

        steps.append("STEP 2: Sequential Iteration Calculations")

        for row in rows:

            iteration = int(row[0])

            old_x = x.copy()

            details = [
                f"ITERATION {iteration}"
            ]

            for i in range(len(b)):

                summation = sum(
                    A[i, j] * x[j]
                    for j in range(len(b))
                    if j != i
                )

                x[i] = (
                    b[i] - summation
                ) / A[i, i]

                details.append(
                    f"x{i + 1} = "
                    f"({format_number(b[i])} - "
                    f"{format_number(summation)}) / "
                    f"{format_number(A[i, i])}"
                    f" = {format_number(x[i])}"
                )

            error = np.max(np.abs(x - old_x))

            details.append(
                f"Updated Solution: {format_vector(x)}"
            )

            details.append(
                f"Maximum Error = {format_number(error)}"
            )

            steps.append("\n".join(details))

        steps.append(
            f"FINAL SOLUTION:\n{format_vector(x)}"
        )

        steps.append(
            f"Stopping Tolerance = {tolerance}"
        )

    # ==========================================
    # BISECTION METHOD
    # ==========================================

    elif method == "bisection":

        function = inputs["function"]

        steps.append("STEP 1: Define the Function")

        steps.append(
            f"f(x) = {function}"
        )

        steps.append("STEP 2: Initial Interval")

        steps.append(
            f"a = {inputs['a']}\n"
            f"b = {inputs['b']}"
        )

        steps.append(
            "STEP 3: Bisection Formula\n"
            "c = (a + b) / 2"
        )

        steps.append("STEP 4: Iteration Calculations")

        for row in rows:

            iteration, a, b, c, fc, error = row

            steps.append(
                f"ITERATION {iteration}\n"
                f"a = {format_number(a)}\n"
                f"b = {format_number(b)}\n"
                f"c = ({format_number(a)} + "
                f"{format_number(b)}) / 2\n"
                f"c = {format_number(c)}\n"
                f"f(c) = {format_number(fc)}\n"
                f"Error = {format_number(error)}"
            )

        if rows:

            last = rows[-1]

            steps.append(
                f"FINAL ROOT APPROXIMATION:\n"
                f"x = {format_number(last[3])}"
            )

        steps.append(
            f"Tolerance = {inputs['tolerance']}"
        )

    # ==========================================
    # FALSE POSITION METHOD
    # ==========================================

    elif method == "false_position":

        function = inputs["function"]

        steps.append("STEP 1: Define the Function")

        steps.append(
            f"f(x) = {function}"
        )

        steps.append("STEP 2: Initial Interval")

        steps.append(
            f"a = {inputs['a']}\n"
            f"b = {inputs['b']}"
        )

        steps.append(
            "STEP 3: False Position Formula\n"
            "c = (a*f(b) - b*f(a)) / (f(b) - f(a))"
        )

        steps.append("STEP 4: Iteration Calculations")

        for row in rows:

            iteration, a, b, c, fc, error = row

            steps.append(
                f"ITERATION {iteration}\n"
                f"a = {format_number(a)}\n"
                f"b = {format_number(b)}\n"
                f"c = {format_number(c)}\n"
                f"f(c) = {format_number(fc)}\n"
                f"Error = "
                f"{'Not calculated' if error is None else format_number(error)}"
            )

        if rows:

            last = rows[-1]

            steps.append(
                f"FINAL ROOT APPROXIMATION:\n"
                f"x = {format_number(last[3])}"
            )

        steps.append(
            f"Tolerance = {inputs['tolerance']}"
        )

    else:

        return {
            "title": "Method Explanation",
            "steps": ["No explanation available."]
        }

    return {
        "title": f"{method.replace('_', ' ').title()} — Mathematical Solution",
        "steps": steps
    }