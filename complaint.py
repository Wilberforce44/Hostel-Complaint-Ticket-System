"""
complaint.py – Complaint data model and shared constants.
"""

from datetime import datetime

COMPLAINT_CATEGORIES = [
    "Electrical Issues",
    "Plumbing Issues",
    "Water Leaks",
    "Fan / Ventilation",
    "Broken Sockets",
    "Structural Damage (Doors/Windows)",
    "Pest Control",
    "Cleaning / Sanitation",
    "Network / Internet",
    "Other",
]

HOSTEL_BLOCKS = [
    "Block A",
    "Block B",
    "Block C",
    "Block D",
    "Block E",
    "Block F",
]

STATUS_PENDING = "Pending"
STATUS_RESOLVED = "Resolved"


def create_complaint(
    complaint_id,
    student_name,
    student_id,
    hostel_block,
    room_number,
    category,
    description,
):
    """Return a new complaint dictionary with all required fields."""
    return {
        "complaint_id": complaint_id,
        "student_name": student_name,
        "student_id": student_id,
        "hostel_block": hostel_block,
        "room_number": room_number,
        "category": category,
        "description": description,
        "date_submitted": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": STATUS_PENDING,
        "resolution_date": None,
        "resolved_by": None,
    }
