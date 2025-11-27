"""Issue reporting and management endpoints."""
from fastapi import APIRouter, HTTPException, Depends, Query, BackgroundTasks
from datetime import datetime, timedelta
from uuid import uuid4
from typing import Optional

from app.db import get_db
from app.db.mock_db import get_issues_for_venue
from app.config import settings
from app.services import notify_staff
from app.models.schemas import (
    IssueCreate,
    IssueResponse,
    IssueUpdate,
    DuplicateCheckResponse,
    IssueListResponse,
    IssueListItem,
    ExistingIssue,
)

router = APIRouter(prefix="/v1", tags=["issues"])


def format_time_ago(dt: datetime) -> str:
    """Format datetime as human-readable time ago string."""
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

    days = diff.days
    return f"{days} day{'s' if days != 1 else ''} ago"


@router.get("/issues/check-duplicate", response_model=DuplicateCheckResponse)
async def check_duplicate(
    location_id: str,
    issue_type: str,
    db=Depends(get_db)
):
    """
    Check if there's an existing open issue for this location/type.

    Used by the frontend to show "we already know" message before submitting.
    """
    existing = await db.fetchrow(
        """
        SELECT id, issue_type, first_reported_at, report_count, status
        FROM issues
        WHERE location_id = $1
          AND issue_type = $2
          AND status = 'open'
          AND first_reported_at > NOW() - INTERVAL '4 hours'
        ORDER BY first_reported_at DESC
        LIMIT 1
        """,
        location_id,
        issue_type
    )

    if existing:
        return DuplicateCheckResponse(
            exists=True,
            issue={
                "id": str(existing["id"]),
                "issue_type": existing["issue_type"],
                "first_reported_at": existing["first_reported_at"].isoformat(),
                "report_count": existing["report_count"],
                "status": existing["status"]
            }
        )

    return DuplicateCheckResponse(exists=False, issue=None)


@router.post("/issues", response_model=IssueResponse)
async def create_issue(
    issue: IssueCreate,
    background_tasks: BackgroundTasks,
    db=Depends(get_db)
):
    """
    Create a new issue or add to existing duplicate.

    If an open issue of the same type exists at this location (within 4 hours),
    we increment the report count instead of creating a new issue.
    """
    # Get location to validate and get venue_id
    location = await db.fetchrow(
        "SELECT id, venue_id, name, sub_location FROM locations WHERE id = $1",
        issue.location_id
    )

    if not location:
        raise HTTPException(
            status_code=400,
            detail={
                "code": "INVALID_LOCATION",
                "message": "The specified location does not exist."
            }
        )

    # Check for existing open issue (duplicate detection)
    existing = await db.fetchrow(
        """
        SELECT id, issue_type, first_reported_at, report_count, status
        FROM issues
        WHERE location_id = $1
          AND issue_type = $2
          AND status = 'open'
          AND first_reported_at > NOW() - INTERVAL '4 hours'
        ORDER BY first_reported_at DESC
        LIMIT 1
        """,
        issue.location_id,
        issue.issue_type
    )

    if existing:
        # Increment report count on existing issue
        await db.execute(
            """
            UPDATE issues
            SET report_count = report_count + 1,
                last_reported_at = NOW(),
                priority = CASE WHEN report_count >= 2 THEN 'high' ELSE priority END
            WHERE id = $1
            """,
            existing["id"]
        )

        # Log history
        await db.execute(
            """
            INSERT INTO issue_history (issue_id, action, actor_type, metadata)
            VALUES ($1, 'report_added', 'guest', $2)
            """,
            existing["id"],
            {"session_id": issue.session_id}
        )

        time_ago = format_time_ago(existing["first_reported_at"])
        new_count = existing["report_count"] + 1

        # Send escalation notification if this is the 3rd+ report
        if new_count >= 3:
            background_tasks.add_task(
                notify_staff,
                issue_type=issue.issue_type,
                location_name=location["name"],
                sub_location=location.get("sub_location"),
                description=issue.description,
                report_count=new_count,
            )

        return IssueResponse(
            id=str(existing["id"]),
            status=existing["status"],
            was_duplicate=True,
            existing_issue=ExistingIssue(
                id=str(existing["id"]),
                first_reported_at=existing["first_reported_at"].isoformat(),
                report_count=new_count
            ),
            message=f"Thanks! This issue was reported {time_ago}. Staff are aware."
        )

    # Create new issue
    issue_id = uuid4()
    await db.execute(
        """
        INSERT INTO issues (id, location_id, venue_id, issue_type, description, guest_session_id)
        VALUES ($1, $2, $3, $4, $5, $6)
        """,
        issue_id,
        issue.location_id,
        location["venue_id"],
        issue.issue_type,
        issue.description,
        issue.session_id
    )

    # Log history
    await db.execute(
        """
        INSERT INTO issue_history (issue_id, action, actor_type, metadata)
        VALUES ($1, 'created', 'guest', $2)
        """,
        issue_id,
        {"session_id": issue.session_id}
    )

    # Send notification to staff (in background)
    background_tasks.add_task(
        notify_staff,
        issue_type=issue.issue_type,
        location_name=location["name"],
        sub_location=location.get("sub_location"),
        description=issue.description,
    )

    return IssueResponse(
        id=str(issue_id),
        status="open",
        was_duplicate=False,
        message="Staff have been notified. Thanks for letting us know!"
    )


@router.get("/venues/{venue_id}/issues", response_model=IssueListResponse)
async def list_issues(
    venue_id: str,
    status: Optional[str] = Query(None, description="Filter by status"),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db=Depends(get_db)
):
    """
    List issues for a venue.

    Used by the staff dashboard to see all open/recent issues.
    """
    # For MVP, use the mock helper directly
    # In production, this would be a proper SQL query
    from app.db.mock_db import get_issues_for_venue

    all_issues = get_issues_for_venue(venue_id, status)
    total = len(all_issues)

    # Apply pagination
    paginated = all_issues[offset:offset + limit]

    items = [
        IssueListItem(
            id=issue["id"],
            location=issue["location"],
            issue_type=issue["issue_type"],
            description=issue.get("description"),
            status=issue["status"],
            priority=issue["priority"],
            report_count=issue["report_count"],
            first_reported_at=issue["first_reported_at"].isoformat(),
            last_reported_at=issue["last_reported_at"].isoformat(),
        )
        for issue in paginated
    ]

    return IssueListResponse(
        issues=items,
        total=total,
        has_more=(offset + limit) < total
    )


@router.patch("/issues/{issue_id}")
async def update_issue(
    issue_id: str,
    update: IssueUpdate,
    db=Depends(get_db)
):
    """
    Update an issue (e.g., mark as resolved).

    Used by staff to manage issue lifecycle.
    """
    # For MVP, directly update mock db
    from app.db.mock_db import _issues

    if issue_id not in _issues:
        raise HTTPException(
            status_code=404,
            detail={
                "code": "ISSUE_NOT_FOUND",
                "message": "Issue not found."
            }
        )

    issue = _issues[issue_id]

    if update.status:
        issue["status"] = update.status.value
        if update.status.value == "resolved":
            issue["resolved_at"] = datetime.utcnow()

    if update.priority:
        issue["priority"] = update.priority.value

    return {
        "id": issue_id,
        "status": issue["status"],
        "priority": issue["priority"],
        "resolved_at": issue.get("resolved_at", None),
    }
