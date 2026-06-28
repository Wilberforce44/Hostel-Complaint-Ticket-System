"""
utils.py – Display helpers, input validation, and ID generation.
"""

import os

# ── Layout constants ────────────────────────────────────────────────────────
WIDE = 90    # table width
NARROW = 52  # detail panel width


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def print_header(title="HOSTEL COMPLAINT TICKET SYSTEM"):
    print("=" * NARROW)
    print(title.center(NARROW))
    print("=" * NARROW)


def divider(char="-", width=NARROW):
    print(char * width)


# ── ID generation ───────────────────────────────────────────────────────────

def get_next_complaint_id(complaints):
    """Return the next sequential complaint ID (e.g. CMP004)."""
    nums = []
    for c in complaints:
        cid = c.get("complaint_id", "")
        if cid.startswith("CMP") and cid[3:].isdigit():
            nums.append(int(cid[3:]))
    return f"CMP{(max(nums) + 1 if nums else 1):03d}"


# ── Input validation ────────────────────────────────────────────────────────

def validate_non_empty(value, field_name="Field"):
    if not value.strip():
        print(f"  [ERROR] {field_name} cannot be empty.")
        return False
    return True


def validate_student_id(student_id):
    sid = student_id.strip()
    if not sid:
        print("  [ERROR] Student ID cannot be empty.")
        return False
    if len(sid) < 4:
        print("  [ERROR] Student ID must be at least 4 characters.")
        return False
    return True


def validate_room_number(room):
    room = room.strip()
    if not room:
        print("  [ERROR] Room number cannot be empty.")
        return False
    if not room.isalnum():
        print("  [ERROR] Room number must be alphanumeric (e.g. 101, A12, 205B).")
        return False
    return True


def get_valid_choice(prompt, min_val, max_val):
    """Prompt until the user enters an integer in [min_val, max_val]."""
    while True:
        raw = input(prompt).strip()
        if not raw:
            print(f"  [ERROR] Please enter a number between {min_val} and {max_val}.")
            continue
        try:
            choice = int(raw)
        except ValueError:
            print(f"  [ERROR] '{raw}' is not a valid number.")
            continue
        if min_val <= choice <= max_val:
            return choice
        print(f"  [ERROR] Please enter a number between {min_val} and {max_val}.")


# ── Selection menus ─────────────────────────────────────────────────────────

def display_numbered_list(title, items):
    print(f"\n  {title}:")
    divider()
    for i, item in enumerate(items, 1):
        print(f"    {i:>2}. {item}")
    divider()


# ── Table display ───────────────────────────────────────────────────────────

_COL = {
    "id":     10,
    "name":   22,
    "block":  9,
    "room":   7,
    "cat":    28,
    "status": 10,
    "date":   10,
}


def _table_header():
    return (
        f"  {'ID':<{_COL['id']}}"
        f"  {'Student Name':<{_COL['name']}}"
        f"  {'Block':<{_COL['block']}}"
        f"  {'Room':<{_COL['room']}}"
        f"  {'Category':<{_COL['cat']}}"
        f"  {'Status':<{_COL['status']}}"
        f"  {'Date':<{_COL['date']}}"
    )


def _table_row(c):
    return (
        f"  {c['complaint_id']:<{_COL['id']}}"
        f"  {c['student_name'][:_COL['name']]:<{_COL['name']}}"
        f"  {c['hostel_block']:<{_COL['block']}}"
        f"  {c['room_number']:<{_COL['room']}}"
        f"  {c['category'][:_COL['cat']]:<{_COL['cat']}}"
        f"  {c['status']:<{_COL['status']}}"
        f"  {c['date_submitted'][:10]}"
    )


def print_complaints_table(complaints):
    if not complaints:
        print("\n  No complaints to display.")
        return
    header = _table_header()
    w = len(header)
    print("-" * w)
    print(header)
    print("-" * w)
    for c in complaints:
        print(_table_row(c))
    print("-" * w)
    print(f"  Total: {len(complaints)} complaint(s)")


# ── Detail view ─────────────────────────────────────────────────────────────

def print_complaint_details(c):
    divider("=", NARROW)
    print(f"  Complaint ID    : {c['complaint_id']}")
    print(f"  Student Name    : {c['student_name']}")
    print(f"  Student ID      : {c['student_id']}")
    print(f"  Hostel Block    : {c['hostel_block']}")
    print(f"  Room Number     : {c['room_number']}")
    print(f"  Category        : {c['category']}")
    print(f"  Date Submitted  : {c['date_submitted']}")
    print(f"  Status          : {c['status']}")
    if c.get("resolution_date"):
        print(f"  Resolution Date : {c['resolution_date']}")
    if c.get("resolved_by"):
        print(f"  Resolved By     : {c['resolved_by']}")
    divider("-", NARROW)
    print(f"  Description     :")
    # Word-wrap description at 46 chars for readability
    desc = c.get("description", "")
    words = desc.split()
    line = "    "
    for word in words:
        if len(line) + len(word) + 1 > 50:
            print(line)
            line = "    " + word + " "
        else:
            line += word + " "
    if line.strip():
        print(line)
    divider("=", NARROW)
