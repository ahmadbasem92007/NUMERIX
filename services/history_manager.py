import json
from pathlib import Path
from datetime import datetime
import os


# =========================
# HISTORY STORAGE
# =========================

PROJECT_DIR = Path(__file__).resolve().parent.parent
HISTORY_FILE = PROJECT_DIR / "numerix_history.json"


# =========================
# JSON SERIALIZATION
# =========================

def json_serializer(value):

    # NumPy arrays
    if hasattr(value, "tolist"):
        return value.tolist()

    # NumPy scalar values
    if hasattr(value, "item"):
        return value.item()

    # SymPy and other unsupported objects
    return str(value)


# =========================
# LOAD HISTORY
# =========================

def load_history():

    if not HISTORY_FILE.exists():
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError) as error:
        print(f"History loading error: {error}")
        return []


# =========================
# SAVE HISTORY
# =========================

def save_history(method, inputs, result):

    history = load_history()

    record = {
        "method": str(method),
        "inputs": inputs,
        "result": str(result),
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    history.insert(0, record)

    # Save safely using a temporary file
    temp_file = HISTORY_FILE.with_suffix(".tmp")

    try:

        with open(temp_file, "w", encoding="utf-8") as file:
            json.dump(
                history,
                file,
                indent=4,
                ensure_ascii=False,
                default=json_serializer
            )

        os.replace(temp_file, HISTORY_FILE)

    except Exception:
        if temp_file.exists():
            temp_file.unlink()
        raise


# =========================
# CLEAR HISTORY
# =========================

def clear_history():

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump([], file, indent=4, ensure_ascii=False)