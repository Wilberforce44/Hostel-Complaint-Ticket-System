"""
storage.py – Persistent JSON storage for complaints.
"""

import json
import os

DATA_FILE = "complaints.json"


def load_complaints():
    """Load complaints from the JSON file. Returns an empty list on any error."""
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as fh:
            data = json.load(fh)
            if not isinstance(data, list):
                print("[WARNING] Data file format is invalid. Starting with an empty list.")
                return []
            return data
    except json.JSONDecodeError:
        print("[WARNING] Data file is corrupted. Starting with an empty complaint list.")
        return []
    except OSError as exc:
        print(f"[ERROR] Could not read data file: {exc}")
        return []


def save_complaints(complaints):
    """Persist complaints to the JSON file. Returns True on success."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as fh:
            json.dump(complaints, fh, indent=4)
        return True
    except OSError as exc:
        print(f"[ERROR] Could not save complaints: {exc}")
        return False
