"""
Mock database for local development without PostgreSQL.
Uses in-memory dictionaries to simulate database operations.
"""
from datetime import datetime, timedelta
from typing import Optional, List, Dict, Any
from uuid import uuid4
import json


# In-memory storage
_venues: Dict[str, dict] = {}
_locations: Dict[str, dict] = {}
_locations_by_qr: Dict[str, dict] = {}
_issues: Dict[str, dict] = {}
_issue_history: List[dict] = []
_users: Dict[str, dict] = {}


def _init_seed_data():
    """Initialize with seed data matching migrations/002_seed_data.sql"""
    global _venues, _locations, _locations_by_qr, _users

    # Demo venue
    venue_id = "550e8400-e29b-41d4-a716-446655440000"
    _venues[venue_id] = {
        "id": venue_id,
        "name": "Hilton Downtown",
        "type": "hotel",
        "address": "123 Main St, New York, NY 10001",
        "slack_webhook_url": None,
        "created_at": datetime.utcnow(),
    }

    # Demo locations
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
            "created_at": datetime.utcnow(),
        }
        _locations[loc_id] = location
        _locations_by_qr[qr_code] = location

    # Demo users
    admin_id = str(uuid4())
    staff_id = str(uuid4())
    _users[admin_id] = {
        "id": admin_id,
        "venue_id": venue_id,
        "email": "admin@demo.com",
        "password_hash": "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X.G6E3Ej5i6v5Xiy",
        "name": "Admin User",
        "role": "admin",
        "is_active": True,
    }
    _users[staff_id] = {
        "id": staff_id,
        "venue_id": venue_id,
        "email": "staff@demo.com",
        "password_hash": "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X.G6E3Ej5i6v5Xiy",
        "name": "John Smith",
        "role": "staff",
        "is_active": True,
    }


# Initialize seed data on module load
_init_seed_data()


class MockDatabase:
    """Mock database class that mimics asyncpg interface."""

    async def fetchrow(self, query: str, *args) -> Optional[dict]:
        """Fetch a single row."""
        # Parse query to determine what to fetch
        if "FROM locations" in query and "qr_code_id" in query:
            qr_code = args[0] if args else None
            location = _locations_by_qr.get(qr_code)
            if location and location.get("is_active"):
                venue = _venues.get(location["venue_id"])
                return {
                    **location,
                    "venue_name": venue["name"] if venue else None,
                    "venue_type": venue["type"] if venue else None,
                }
            return None

        if "FROM locations" in query and "id = " in query.lower():
            loc_id = args[0] if args else None
            return _locations.get(loc_id)

        if "FROM issues" in query and "location_id" in query:
            location_id = args[0] if args else None
            issue_type = args[1] if len(args) > 1 else None

            # Find matching open issue within dedup window
            cutoff = datetime.utcnow() - timedelta(hours=4)
            for issue in _issues.values():
                if (issue["location_id"] == location_id and
                    issue["issue_type"] == issue_type and
                    issue["status"] == "open" and
                    issue["first_reported_at"] > cutoff):
                    return issue
            return None

        return None

    async def fetch(self, query: str, *args) -> List[dict]:
        """Fetch multiple rows."""
        if "FROM issues" in query:
            venue_id = args[0] if args else None
            results = []
            for issue in _issues.values():
                if issue["venue_id"] == venue_id:
                    location = _locations.get(issue["location_id"], {})
                    results.append({
                        **issue,
                        "location_name": location.get("name"),
                        "location_sub": location.get("sub_location"),
                    })
            # Sort by first_reported_at desc
            results.sort(key=lambda x: x["first_reported_at"], reverse=True)
            return results
        return []

    async def execute(self, query: str, *args) -> str:
        """Execute a query (INSERT, UPDATE, DELETE)."""
        if "INSERT INTO issues" in query:
            # Extract values from args based on query
            issue_id = args[0]
            _issues[str(issue_id)] = {
                "id": str(issue_id),
                "location_id": args[1],
                "venue_id": args[2],
                "issue_type": args[3],
                "description": args[4] if len(args) > 4 else None,
                "guest_session_id": args[5] if len(args) > 5 else None,
                "status": "open",
                "priority": "normal",
                "report_count": 1,
                "first_reported_at": datetime.utcnow(),
                "last_reported_at": datetime.utcnow(),
            }
            return "INSERT 1"

        if "UPDATE issues" in query and "report_count" in query:
            issue_id = args[0] if args else None
            if issue_id and str(issue_id) in _issues:
                issue = _issues[str(issue_id)]
                issue["report_count"] += 1
                issue["last_reported_at"] = datetime.utcnow()
                if issue["report_count"] >= 3:
                    issue["priority"] = "high"
            return "UPDATE 1"

        if "UPDATE issues" in query and "status" in query:
            issue_id = args[1] if len(args) > 1 else args[0]
            status = args[0]
            if str(issue_id) in _issues:
                _issues[str(issue_id)]["status"] = status
                if status == "resolved":
                    _issues[str(issue_id)]["resolved_at"] = datetime.utcnow()
            return "UPDATE 1"

        if "INSERT INTO issue_history" in query:
            # Parse action and actor_type from query if they're literals
            # Query format: VALUES ($1, 'action_value', 'actor_type', $2)
            import re
            action_match = re.search(r"'(created|report_added|acknowledged|in_progress|resolved|reopened)'", query)
            actor_match = re.search(r"'(guest|staff|system)'", query)

            action = action_match.group(1) if action_match else args[1] if len(args) > 1 else "created"
            actor_type = actor_match.group(1) if actor_match else args[2] if len(args) > 2 else "guest"
            metadata = args[1] if len(args) > 1 and isinstance(args[1], dict) else {}

            _issue_history.append({
                "id": str(uuid4()),
                "issue_id": str(args[0]),
                "action": action,
                "actor_type": actor_type,
                "metadata": metadata,
                "created_at": datetime.utcnow(),
            })
            return "INSERT 1"

        return "OK"

    async def close(self):
        """Close connection (no-op for mock)."""
        pass


# Singleton instance
_mock_db: Optional[MockDatabase] = None


async def get_mock_db() -> MockDatabase:
    """Get or create mock database instance."""
    global _mock_db
    if _mock_db is None:
        _mock_db = MockDatabase()
    return _mock_db


def get_issues_for_venue(venue_id: str, status: Optional[str] = None) -> List[dict]:
    """Helper to get all issues for a venue."""
    results = []
    for issue in _issues.values():
        if issue["venue_id"] == venue_id:
            if status is None or issue["status"] == status:
                location = _locations.get(issue["location_id"], {})
                results.append({
                    **issue,
                    "location": {
                        "id": issue["location_id"],
                        "name": location.get("name", "Unknown"),
                        "sub_location": location.get("sub_location"),
                    }
                })
    results.sort(key=lambda x: x["first_reported_at"], reverse=True)
    return results


def get_venue_by_id(venue_id: str) -> Optional[dict]:
    """Get venue by ID."""
    return _venues.get(venue_id)
