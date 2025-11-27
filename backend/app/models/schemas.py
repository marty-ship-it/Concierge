from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from enum import Enum


# Enums
class IssueStatus(str, Enum):
    OPEN = "open"
    ACKNOWLEDGED = "acknowledged"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"


class IssuePriority(str, Enum):
    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    URGENT = "urgent"


class LocationType(str, Enum):
    BATHROOM = "bathroom"
    GYM_EQUIPMENT = "gym_equipment"
    HOTEL_ROOM = "hotel_room"
    RESTAURANT = "restaurant"
    LOBBY = "lobby"
    CONFERENCE = "conference"
    OTHER = "other"


# Request Models
class IssueCreate(BaseModel):
    location_id: str
    issue_type: str
    description: Optional[str] = None
    session_id: str


class IssueUpdate(BaseModel):
    status: Optional[IssueStatus] = None
    priority: Optional[IssuePriority] = None


# Response Models
class QuickOption(BaseModel):
    id: str
    label: str
    icon: str


class VenueInfo(BaseModel):
    id: str
    name: str
    type: str


class LocationResponse(BaseModel):
    id: str
    venue: VenueInfo
    name: str
    sub_location: Optional[str]
    location_type: str
    quick_options: List[QuickOption]


class ExistingIssue(BaseModel):
    id: str
    first_reported_at: str
    report_count: int


class IssueResponse(BaseModel):
    id: str
    status: str
    was_duplicate: bool
    existing_issue: Optional[ExistingIssue] = None
    message: str


class DuplicateCheckResponse(BaseModel):
    exists: bool
    issue: Optional[dict] = None


class IssueListItem(BaseModel):
    id: str
    location: dict
    issue_type: str
    description: Optional[str]
    status: str
    priority: str
    report_count: int
    first_reported_at: str
    last_reported_at: str


class IssueListResponse(BaseModel):
    issues: List[IssueListItem]
    total: int
    has_more: bool


class ErrorDetail(BaseModel):
    code: str
    message: str
    details: Optional[dict] = None


class ErrorResponse(BaseModel):
    error: ErrorDetail
