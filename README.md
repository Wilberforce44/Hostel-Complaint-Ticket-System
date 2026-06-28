# Hostel Complaint Ticket System

A console-based Python application that lets university hostel students report
maintenance issues and allows staff to track and resolve them.

---

## Features

| # | Feature | Description |
|---|---------|-------------|
| 1 | **Submit Complaint** | Students fill in their details, choose a category, and describe the issue. A unique Complaint ID (e.g. `CMP001`) is assigned automatically. |
| 2 | **View All Complaints** | Displays every complaint in a formatted table. |
| 3 | **Search Complaint** | Find complaints by Complaint ID or Student ID. |
| 4 | **View Pending** | Shows only unresolved complaints. |
| 5 | **View Resolved** | Shows only resolved complaints. |
| 6 | **Resolve Complaint** | Staff can mark a complaint as Resolved and record the resolution date and their name. |
| 7 | **Delete Complaint** | Permanently remove a complaint after confirmation. |
| 8 | **Filter / Sort** | Filter by hostel block or category; sort by date (newest or oldest first). |
| 9 | **Dashboard** | Summary counts and bar-chart breakdowns by category and hostel block. |

---

## Folder Structure

```
Hostel-Complaint-Ticket-System/
├── main.py          # Entry point – menu loop and all feature functions
├── complaint.py     # Complaint factory, category/block lists, status constants
├── storage.py       # JSON read/write helpers
├── utils.py         # Display, validation, and ID-generation utilities
├── complaints.json  # Persistent data store (auto-created on first run)
└── README.md
```

---

## Requirements

- **Python 3.8+** (uses f-strings and `dict[str, int]` type hints)
- No third-party packages — the standard library is sufficient.

---

## Installation

```bash
# 1. Clone or download the project
git clone https://github.com/wilberforce44/hostel-complaint-ticket-system.git
cd hostel-complaint-ticket-system

# 2. (Optional) create a virtual environment
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

---

## How to Run

```bash
python main.py
```

The program will read `complaints.json` on start-up (creating it if absent) and
write to it after every change.

---

## Example Workflow

```
===================================
 HOSTEL COMPLAINT TICKET SYSTEM
===================================

   1. Submit Complaint
   2. View All Complaints
   ...
  10. Exit

  Choose an option (1-10): 1

  Full name          : Jane Doe
  Student / Matric ID: STU2024999

  Hostel Blocks:
  --------------------------------------------------
     1. Block A
     2. Block B
     ...
  Select block (1-6): 2

  Room number (e.g. 101, A12): 302

  Complaint Categories:
     1. Electrical Issues
     2. Plumbing Issues
     ...
  Select category (1-10): 3

  Describe the issue:
  > Water is leaking from the ceiling above my bed.
  >

  [SUCCESS] Complaint submitted!
  Complaint ID : CMP009  — keep this for future reference.
```

---

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3 | Core language |
| `json` module | Persistent data storage |
| `os` module | Cross-platform screen clearing |
| `datetime` module | Automatic timestamp generation |
| Modular design | Separation of concerns across `complaint.py`, `storage.py`, `utils.py`, `main.py` |

---

## Data Fields per Complaint

| Field | Description |
|-------|-------------|
| `complaint_id` | Auto-generated (CMP001, CMP002 …) |
| `student_name` | Full name of the student |
| `student_id` | Matriculation / student number |
| `hostel_block` | Block A – F |
| `room_number` | Alphanumeric (e.g. 101, A12) |
| `category` | One of 10 predefined categories |
| `description` | Free-text description of the problem |
| `date_submitted` | Set automatically at submission time |
| `status` | `Pending` (default) or `Resolved` |
| `resolution_date` | Set when a staff member resolves the complaint |
| `resolved_by` | Name of the staff member who resolved it |

---

## Input Validation

- Student name and description cannot be blank.
- Student ID must be at least 4 characters.
- Room number must be alphanumeric.
- Menu choices must be within the valid range.
- Complaint ID must exist before resolving or deleting.
- All unexpected inputs are caught gracefully — the application never crashes on bad input.
