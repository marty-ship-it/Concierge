"""Location endpoints for QR code scanning."""
from fastapi import APIRouter, HTTPException, Depends
from app.db import get_db
from app.models.schemas import LocationResponse, QuickOption, VenueInfo

router = APIRouter(prefix="/v1/locations", tags=["locations"])

# Default quick options by location type
DEFAULT_OPTIONS = {
    "bathroom": ["Toilet paper out", "Cleaning required", "Something broken", "Something else"],
    "gym_equipment": ["Equipment broken", "Cleaning required", "Safety concern", "Something else"],
    "hotel_room": ["Something broken", "Cleaning required", "Missing amenity", "Something else"],
    "restaurant": ["Table dirty", "Something broken", "Service issue", "Something else"],
    "lobby": ["Cleaning required", "Something broken", "Temperature issue", "Something else"],
    "conference": ["Equipment issue", "Cleaning required", "Temperature issue", "Something else"],
    "other": ["Something broken", "Cleaning required", "Something else"],
}

# Icon mapping
ICONS = {
    "Toilet paper out": "\U0001f9fb",  # toilet paper
    "Cleaning required": "\U0001f9f9",  # broom
    "Something broken": "\U0001f527",  # wrench
    "Something else": "\U0001f4ac",  # speech bubble
    "Equipment broken": "\u2699\ufe0f",  # gear
    "Safety concern": "\u26a0\ufe0f",  # warning
    "Missing amenity": "\U0001f4e6",  # package
    "Table dirty": "\U0001f37d\ufe0f",  # plate
    "Service issue": "\U0001f514",  # bell
    "Temperature issue": "\U0001f321\ufe0f",  # thermometer
    "Equipment issue": "\U0001f5a5\ufe0f",  # computer
}


def format_quick_options(options: list) -> list[QuickOption]:
    """Format options list into QuickOption objects with icons."""
    return [
        QuickOption(
            id=opt.lower().replace(" ", "_"),
            label=opt,
            icon=ICONS.get(opt, "\U0001f4dd")  # default: memo
        )
        for opt in options
    ]


@router.get("/{qr_code_id}", response_model=LocationResponse)
async def get_location(qr_code_id: str, db=Depends(get_db)):
    """
    Get location details by QR code ID.

    This is the primary endpoint called when a guest scans a QR code.
    Returns venue info, location details, and quick-select options.
    """
    # Query location with venue join
    location = await db.fetchrow(
        """
        SELECT l.*, v.name as venue_name, v.type as venue_type, v.id as venue_id
        FROM locations l
        JOIN venues v ON l.venue_id = v.id
        WHERE l.qr_code_id = $1 AND l.is_active = TRUE
        """,
        qr_code_id
    )

    if not location:
        raise HTTPException(
            status_code=404,
            detail={
                "code": "LOCATION_NOT_FOUND",
                "message": "The scanned QR code is not recognized.",
                "details": {"qr_code_id": qr_code_id}
            }
        )

    # Get quick options (use location override or defaults for type)
    quick_options = location.get("quick_options") or DEFAULT_OPTIONS.get(
        location["location_type"],
        DEFAULT_OPTIONS["other"]
    )

    return LocationResponse(
        id=str(location["id"]),
        venue=VenueInfo(
            id=str(location["venue_id"]),
            name=location["venue_name"],
            type=location["venue_type"]
        ),
        name=location["name"],
        sub_location=location.get("sub_location"),
        location_type=location["location_type"],
        quick_options=format_quick_options(quick_options)
    )
