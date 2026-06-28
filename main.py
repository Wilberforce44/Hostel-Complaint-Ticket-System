"""
main.py – Entry point for the Hostel Complaint Ticket System.

Run with:  python main.py
"""

from datetime import datetime

from complaint import (
    COMPLAINT_CATEGORIES,
    HOSTEL_BLOCKS,
    STATUS_PENDING,
    STATUS_RESOLVED,
    create_complaint,
)
from storage import load_complaints, save_complaints
from utils import (
    clear_screen,
    divider,
    display_numbered_list,
    get_next_complaint_id,
    get_valid_choice,
    print_complaint_details,
    print_complaints_table,
    print_header,
    validate_non_empty,
    validate_room_number,
    validate_student_id,
)


# ── Menu ─────────────────────────────────────────────────────────────────────

def _show_menu():
    print_header()
    print()
    print("   1. Submit Complaint")
    print("   2. View All Complaints")
    print("   3. Search Complaint")
    print("   4. View Pending Complaints")
    print("   5. View Resolved Complaints")
    print("   6. Resolve Complaint  [Staff]")
    print("   7. Delete Complaint")
    print("   8. Filter / Sort Complaints")
    print("   9. Dashboard")
    print("  10. Exit")
    print()
    divider()


# ── Feature 1: Submit complaint ───────────────────────────────────────────────

def submit_complaint(complaints):
    clear_screen()
    print_header("SUBMIT A COMPLAINT")
    print()

    # Student name
    while True:
        name = input("  Full name          : ").strip()
        if validate_non_empty(name, "Student name"):
            break

    # Student ID
    while True:
        sid = input("  Student / Matric ID: ").strip()
        if validate_student_id(sid):
            break

    # Hostel block
    display_numbered_list("Hostel Blocks", HOSTEL_BLOCKS)
    block_idx = get_valid_choice(
        f"  Select block (1-{len(HOSTEL_BLOCKS)}): ", 1, len(HOSTEL_BLOCKS)
    )
    hostel_block = HOSTEL_BLOCKS[block_idx - 1]

    # Room number
    while True:
        room = input("  Room number (e.g. 101, A12): ").strip()
        if validate_room_number(room):
            break

    # Category
    display_numbered_list("Complaint Categories", COMPLAINT_CATEGORIES)
    cat_idx = get_valid_choice(
        f"  Select category (1-{len(COMPLAINT_CATEGORIES)}): ",
        1,
        len(COMPLAINT_CATEGORIES),
    )
    category = COMPLAINT_CATEGORIES[cat_idx - 1]

    # Description
    while True:
        print("  Describe the issue (press Enter on a blank line to finish):")
        lines = []
        while True:
            line = input("  > ")
            if line == "" and lines:
                break
            if line:
                lines.append(line)
        description = " ".join(lines)
        if validate_non_empty(description, "Description"):
            break

    complaint_id = get_next_complaint_id(complaints)
    new_complaint = create_complaint(
        complaint_id, name, sid, hostel_block, room, category, description
    )
    complaints.append(new_complaint)

    if save_complaints(complaints):
        print(f"\n  [SUCCESS] Complaint submitted!")
        print(f"  Complaint ID : {complaint_id}  — keep this for future reference.")
    else:
        print("\n  [ERROR] Complaint created in memory but could not be saved to disk.")

    input("\n  Press Enter to return to the menu...")


# ── Feature 2: View all ───────────────────────────────────────────────────────

def view_all_complaints(complaints):
    clear_screen()
    print_header("ALL COMPLAINTS")
    print()
    print_complaints_table(complaints)
    input("\n  Press Enter to return to the menu...")


# ── Feature 3: Search ─────────────────────────────────────────────────────────

def search_complaint(complaints):
    clear_screen()
    print_header("SEARCH COMPLAINT")
    print()
    print("  1. Search by Complaint ID")
    print("  2. Search by Student ID")
    print()
    choice = get_valid_choice("  Choose search type (1-2): ", 1, 2)

    if choice == 1:
        term = input("  Enter Complaint ID (e.g. CMP001): ").strip().upper()
        results = [c for c in complaints if c["complaint_id"] == term]
    else:
        term = input("  Enter Student ID: ").strip()
        results = [
            c for c in complaints if c["student_id"].lower() == term.lower()
        ]

    print()
    if not results:
        print(f"  [INFO] No complaints found for '{term}'.")
    else:
        print(f"  Found {len(results)} complaint(s):\n")
        for c in results:
            print_complaint_details(c)

    input("\n  Press Enter to return to the menu...")


# ── Feature 4 & 5: Pending / Resolved views ───────────────────────────────────

def view_by_status(complaints, status):
    clear_screen()
    print_header(f"{status.upper()} COMPLAINTS")
    print()
    filtered = [c for c in complaints if c["status"] == status]
    print_complaints_table(filtered)
    input("\n  Press Enter to return to the menu...")


# ── Feature 6: Resolve complaint ──────────────────────────────────────────────

def resolve_complaint(complaints):
    clear_screen()
    print_header("RESOLVE COMPLAINT  [STAFF]")
    print()

    cid = input("  Enter Complaint ID to resolve (e.g. CMP001): ").strip().upper()

    target = next((c for c in complaints if c["complaint_id"] == cid), None)

    if target is None:
        print(f"\n  [ERROR] Complaint '{cid}' not found.")
        input("\n  Press Enter to return to the menu...")
        return

    if target["status"] == STATUS_RESOLVED:
        print(f"\n  [INFO] Complaint '{cid}' is already resolved.")
        print_complaint_details(target)
        input("\n  Press Enter to return to the menu...")
        return

    print("\n  Complaint details:")
    print_complaint_details(target)

    confirm = input("  Mark as Resolved? (yes / no): ").strip().lower()
    if confirm not in ("yes", "y"):
        print("\n  [INFO] Action cancelled.")
        input("\n  Press Enter to return to the menu...")
        return

    staff_name = input("  Your name (optional, press Enter to skip): ").strip()

    target["status"] = STATUS_RESOLVED
    target["resolution_date"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    target["resolved_by"] = staff_name if staff_name else "Staff"

    if save_complaints(complaints):
        print(f"\n  [SUCCESS] Complaint '{cid}' marked as Resolved.")
    else:
        print("\n  [ERROR] Status updated in memory but could not be saved to disk.")

    input("\n  Press Enter to return to the menu...")


# ── Feature 7: Delete complaint ───────────────────────────────────────────────

def delete_complaint(complaints):
    clear_screen()
    print_header("DELETE COMPLAINT")
    print()

    cid = input("  Enter Complaint ID to delete (e.g. CMP001): ").strip().upper()
    idx = next(
        (i for i, c in enumerate(complaints) if c["complaint_id"] == cid), None
    )

    if idx is None:
        print(f"\n  [ERROR] Complaint '{cid}' not found.")
        input("\n  Press Enter to return to the menu...")
        return

    print("\n  Complaint to be deleted:")
    print_complaint_details(complaints[idx])

    confirm = input("  Permanently delete this complaint? (yes / no): ").strip().lower()
    if confirm not in ("yes", "y"):
        print("\n  [INFO] Deletion cancelled.")
        input("\n  Press Enter to return to the menu...")
        return

    removed = complaints.pop(idx)
    if save_complaints(complaints):
        print(f"\n  [SUCCESS] Complaint '{removed['complaint_id']}' deleted.")
    else:
        print("\n  [ERROR] Deleted from memory but could not save changes to disk.")

    input("\n  Press Enter to return to the menu...")


# ── Feature 8: Filter / Sort ──────────────────────────────────────────────────

def filter_complaints(complaints):
    clear_screen()
    print_header("FILTER / SORT COMPLAINTS")
    print()
    print("  1. By Hostel Block")
    print("  2. By Complaint Category")
    print("  3. Sort by Date – Newest First")
    print("  4. Sort by Date – Oldest First")
    print()
    choice = get_valid_choice("  Choose option (1-4): ", 1, 4)

    if choice == 1:
        display_numbered_list("Hostel Blocks", HOSTEL_BLOCKS)
        idx = get_valid_choice(
            f"  Select block (1-{len(HOSTEL_BLOCKS)}): ", 1, len(HOSTEL_BLOCKS)
        )
        block = HOSTEL_BLOCKS[idx - 1]
        results = [c for c in complaints if c["hostel_block"] == block]
        print(f"\n  Complaints in {block}:")

    elif choice == 2:
        display_numbered_list("Categories", COMPLAINT_CATEGORIES)
        idx = get_valid_choice(
            f"  Select category (1-{len(COMPLAINT_CATEGORIES)}): ",
            1,
            len(COMPLAINT_CATEGORIES),
        )
        cat = COMPLAINT_CATEGORIES[idx - 1]
        results = [c for c in complaints if c["category"] == cat]
        print(f"\n  Complaints — {cat}:")

    elif choice == 3:
        results = sorted(
            complaints, key=lambda c: c["date_submitted"], reverse=True
        )
        print("\n  Complaints – Newest First:")

    else:
        results = sorted(complaints, key=lambda c: c["date_submitted"])
        print("\n  Complaints – Oldest First:")

    print()
    print_complaints_table(results)
    input("\n  Press Enter to return to the menu...")


# ── Feature 9: Dashboard ──────────────────────────────────────────────────────

def show_dashboard(complaints):
    clear_screen()
    print_header("DASHBOARD")
    print()

    total = len(complaints)
    pending = sum(1 for c in complaints if c["status"] == STATUS_PENDING)
    resolved = total - pending

    print(f"  {'Total Complaints':<28}: {total}")
    print(f"  {'Pending':<28}: {pending}")
    print(f"  {'Resolved':<28}: {resolved}")

    if complaints:
        # By category
        cat_counts: dict[str, int] = {}
        for c in complaints:
            cat_counts[c["category"]] = cat_counts.get(c["category"], 0) + 1

        print()
        divider()
        print("  Breakdown by Category:")
        divider()
        for cat, count in sorted(cat_counts.items(), key=lambda x: -x[1]):
            bar = "#" * count
            print(f"    {cat:<35} {count:>3}  {bar}")

        # By block
        block_counts: dict[str, int] = {}
        for c in complaints:
            block_counts[c["hostel_block"]] = (
                block_counts.get(c["hostel_block"], 0) + 1
            )

        print()
        divider()
        print("  Breakdown by Hostel Block:")
        divider()
        for block, count in sorted(block_counts.items()):
            bar = "#" * count
            print(f"    {block:<35} {count:>3}  {bar}")

    divider()
    input("\n  Press Enter to return to the menu...")


# ── Main loop ─────────────────────────────────────────────────────────────────

def main():
    complaints = load_complaints()

    while True:
        clear_screen()
        _show_menu()

        try:
            choice = input("  Choose an option (1-10): ").strip()
        except (EOFError, KeyboardInterrupt):
            choice = "10"

        try:
            if choice == "1":
                submit_complaint(complaints)
            elif choice == "2":
                view_all_complaints(complaints)
            elif choice == "3":
                search_complaint(complaints)
            elif choice == "4":
                view_by_status(complaints, STATUS_PENDING)
            elif choice == "5":
                view_by_status(complaints, STATUS_RESOLVED)
            elif choice == "6":
                resolve_complaint(complaints)
            elif choice == "7":
                delete_complaint(complaints)
            elif choice == "8":
                filter_complaints(complaints)
            elif choice == "9":
                show_dashboard(complaints)
            elif choice == "10":
                clear_screen()
                print_header()
                print()
                print("  Saving data … ", end="", flush=True)
                save_complaints(complaints)
                print("done.")
                print()
                print("  Thank you for using the Hostel Complaint Ticket System.")
                print("  Goodbye!")
                print()
                divider()
                break
            else:
                print("\n  [ERROR] Invalid option. Please choose a number between 1 and 10.")
                input("  Press Enter to continue...")

        except KeyboardInterrupt:
            print("\n\n  [INFO] Interrupted. Saving data …")
            save_complaints(complaints)
            print("  Goodbye!")
            break
        except Exception as exc:  # safety net – should not normally trigger
            print(f"\n  [ERROR] Unexpected error: {exc}")
            input("  Press Enter to continue...")


if __name__ == "__main__":
    main()
