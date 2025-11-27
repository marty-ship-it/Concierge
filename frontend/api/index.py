"""
Vercel Serverless Function - FastAPI Backend
All API routes are handled by this single file.
"""
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from datetime import datetime, timedelta
from typing import Optional, Dict
from uuid import uuid4

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============== In-Memory Database ==============
# Note: This resets on each cold start. For production, use a real database.

_venues: Dict[str, dict] = {}
_locations: Dict[str, dict] = {}
_locations_by_qr: Dict[str, dict] = {}
_issues: Dict[str, dict] = {}

def _init_seed_data():
    """Initialize seed data."""
    global _venues, _locations, _locations_by_qr

    venue_id = "550e8400-e29b-41d4-a716-446655440000"
    _venues[venue_id] = {
        "id": venue_id,
        "name": "Hilton Downtown",
        "type": "hotel",
    }

    locations_data = [
        ("Men's Bathroom", "Floor 1", "bathroom", "HTN-MB-F1", None),
        ("Men's Bathroom - Cubicle 1", "Floor 1", "bathroom", "HTN-MB-F1-C1", None),
        ("Men's Bathroom - Cubicle 2", "Floor 1", "bathroom", "HTN-MB-F1-C2", None),
        ("Men's Bathroom - Cubicle 3", "Floor 1", "bathroom", "HTN-MB-F1-C3", None),
        ("Women's Bathroom", "Floor 1", "bathroom", "HTN-WB-F1", None),
        ("Gym", "Main Floor", "gym_equipment", "HTN-GYM",
         ["Equipment broken", "Cleaning required", "Safety concern", "Something else"]),
        ("Gym - Treadmill #1", "Main Floor", "gym_equipment", "HTN-GYM-T1",
         ["Equipment broken", "Cleaning required", "Safety concern", "Something else"]),
        ("Gym - Treadmill #2", "Main Floor", "gym_equipment", "HTN-GYM-T2",
         ["Equipment broken", "Cleaning required", "Safety concern", "Something else"]),
        ("Gym - Treadmill #3", "Main Floor", "gym_equipment", "HTN-GYM-T3",
         ["Equipment broken", "Cleaning required", "Safety concern", "Something else"]),
        ("Gym - Treadmill #4", "Main Floor", "gym_equipment", "HTN-GYM-T4",
         ["Equipment broken", "Cleaning required", "Safety concern", "Something else"]),
        ("Lobby", None, "lobby", "HTN-LOBBY",
         ["Cleaning required", "Something broken", "Temperature issue", "Something else"]),
        ("Room 101", "Floor 1", "hotel_room", "HTN-RM-101",
         ["Something broken", "Cleaning required", "Missing amenity", "Something else"]),
        ("Room 102", "Floor 1", "hotel_room", "HTN-RM-102",
         ["Something broken", "Cleaning required", "Missing amenity", "Something else"]),
    ]

    for name, sub_loc, loc_type, qr_code, quick_opts in locations_data:
        loc_id = str(uuid4())
        location = {
            "id": loc_id,
            "venue_id": venue_id,
            "name": name,
            "sub_location": sub_loc,
            "location_type": loc_type,
            "qr_code_id": qr_code,
            "quick_options": quick_opts,
            "is_active": True,
        }
        _locations[loc_id] = location
        _locations_by_qr[qr_code] = location

_init_seed_data()

# ============== Models ==============

class IssueCreate(BaseModel):
    location_id: str
    issue_type: str
    description: Optional[str] = None
    session_id: str

# ============== Helper Functions ==============

DEFAULT_OPTIONS = {
    "bathroom": ["Toilet paper out", "Cleaning required", "Something broken", "Something else"],
    "gym_equipment": ["Equipment broken", "Cleaning required", "Safety concern", "Something else"],
    "hotel_room": ["Something broken", "Cleaning required", "Missing amenity", "Something else"],
    "lobby": ["Cleaning required", "Something broken", "Temperature issue", "Something else"],
    "other": ["Something broken", "Cleaning required", "Something else"],
}

ICONS = {
    "Toilet paper out": "\U0001f9fb",
    "Cleaning required": "\U0001f9f9",
    "Something broken": "\U0001f527",
    "Something else": "\U0001f4ac",
    "Equipment broken": "\u2699\ufe0f",
    "Safety concern": "\u26a0\ufe0f",
    "Missing amenity": "\U0001f4e6",
    "Temperature issue": "\U0001f321\ufe0f",
}

def format_quick_options(options: list) -> list:
    return [
        {
            "id": opt.lower().replace(" ", "_"),
            "label": opt,
            "icon": ICONS.get(opt, "\U0001f4dd")
        }
        for opt in options
    ]

def format_time_ago(dt: datetime) -> str:
    now = datetime.utcnow()
    diff = now - dt
    if diff < timedelta(minutes=1):
        return "just now"
    if diff < timedelta(hours=1):
        mins = int(diff.total_seconds() / 60)
        return f"{mins} min{'s' if mins != 1 else ''} ago"
    if diff < timedelta(days=1):
        hours = int(diff.total_seconds() / 3600)
        return f"{hours} hour{'s' if hours != 1 else ''} ago"
    return f"{diff.days} day{'s' if diff.days != 1 else ''} ago"

def find_existing_issue(location_id: str, issue_type: str):
    cutoff = datetime.utcnow() - timedelta(hours=4)
    for issue in _issues.values():
        if (issue["location_id"] == location_id and
            issue["issue_type"] == issue_type and
            issue["status"] == "open" and
            issue["first_reported_at"] > cutoff):
            return issue
    return None

# ============== Routes ==============

@app.get("/api")
@app.get("/api/")
async def root():
    return {"service": "concierge-api", "status": "healthy"}

@app.get("/api/health")
async def health():
    return {"status": "healthy", "database": "in-memory"}

@app.get("/api/v1/locations/{qr_code_id}")
async def get_location(qr_code_id: str):
    location = _locations_by_qr.get(qr_code_id)

    if not location or not location.get("is_active"):
        raise HTTPException(status_code=404, detail={
            "code": "LOCATION_NOT_FOUND",
            "message": "The scanned QR code is not recognized."
        })

    venue = _venues.get(location["venue_id"])
    quick_options = location.get("quick_options") or DEFAULT_OPTIONS.get(
        location["location_type"], DEFAULT_OPTIONS["other"]
    )

    return {
        "id": location["id"],
        "venue": {
            "id": location["venue_id"],
            "name": venue["name"] if venue else "Unknown",
            "type": venue["type"] if venue else "other"
        },
        "name": location["name"],
        "sub_location": location.get("sub_location"),
        "location_type": location["location_type"],
        "quick_options": format_quick_options(quick_options)
    }

@app.get("/api/v1/issues/check-duplicate")
async def check_duplicate(location_id: str, issue_type: str):
    existing = find_existing_issue(location_id, issue_type)

    if existing:
        return {
            "exists": True,
            "issue": {
                "id": existing["id"],
                "issue_type": existing["issue_type"],
                "first_reported_at": existing["first_reported_at"].isoformat(),
                "report_count": existing["report_count"],
                "status": existing["status"]
            }
        }
    return {"exists": False, "issue": None}

@app.post("/api/v1/issues")
async def create_issue(issue: IssueCreate):
    location = _locations.get(issue.location_id)

    if not location:
        raise HTTPException(status_code=400, detail={
            "code": "INVALID_LOCATION",
            "message": "The specified location does not exist."
        })

    existing = find_existing_issue(issue.location_id, issue.issue_type)

    if existing:
        existing["report_count"] += 1
        existing["last_reported_at"] = datetime.utcnow()
        if existing["report_count"] >= 3:
            existing["priority"] = "high"

        time_ago = format_time_ago(existing["first_reported_at"])

        return {
            "id": existing["id"],
            "status": existing["status"],
            "was_duplicate": True,
            "existing_issue": {
                "id": existing["id"],
                "first_reported_at": existing["first_reported_at"].isoformat(),
                "report_count": existing["report_count"]
            },
            "message": f"Thanks! This issue was reported {time_ago}. Staff are aware."
        }

    issue_id = str(uuid4())
    new_issue = {
        "id": issue_id,
        "location_id": issue.location_id,
        "venue_id": location["venue_id"],
        "issue_type": issue.issue_type,
        "description": issue.description,
        "status": "open",
        "priority": "normal",
        "report_count": 1,
        "first_reported_at": datetime.utcnow(),
        "last_reported_at": datetime.utcnow(),
    }
    _issues[issue_id] = new_issue

    return {
        "id": issue_id,
        "status": "open",
        "was_duplicate": False,
        "existing_issue": None,
        "message": "Staff have been notified. Thanks for letting us know!"
    }

@app.get("/api/v1/venues/{venue_id}/issues")
async def list_issues(venue_id: str, status: Optional[str] = None):
    results = []
    for issue in _issues.values():
        if issue["venue_id"] == venue_id:
            if status is None or issue["status"] == status:
                location = _locations.get(issue["location_id"], {})
                results.append({
                    "id": issue["id"],
                    "location": {
                        "id": issue["location_id"],
                        "name": location.get("name", "Unknown"),
                        "sub_location": location.get("sub_location")
                    },
                    "issue_type": issue["issue_type"],
                    "description": issue.get("description"),
                    "status": issue["status"],
                    "priority": issue["priority"],
                    "report_count": issue["report_count"],
                    "first_reported_at": issue["first_reported_at"].isoformat(),
                    "last_reported_at": issue["last_reported_at"].isoformat(),
                })

    results.sort(key=lambda x: x["first_reported_at"], reverse=True)

    return {
        "issues": results,
        "total": len(results),
        "has_more": False
    }

# Vercel natively supports ASGI apps - export the app directly
# The app variable is automatically detected by Vercel
