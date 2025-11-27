"""Notification service for alerting staff about issues."""
import httpx
from typing import Optional
from app.config import settings


async def send_slack_notification(
    issue_type: str,
    location_name: str,
    sub_location: Optional[str],
    description: Optional[str],
    report_count: int = 1,
    is_escalation: bool = False,
) -> bool:
    """Send notification to Slack webhook."""
    webhook_url = settings.slack_webhook_url
    if not webhook_url:
        print(f"[NOTIFY] No Slack webhook configured. Would notify: {issue_type} at {location_name}")
        return False

    # Format location
    location_str = location_name
    if sub_location:
        location_str = f"{location_name} - {sub_location}"

    # Format issue type for display
    issue_display = issue_type.replace("_", " ").title()

    # Build message
    if is_escalation:
        emoji = ":rotating_light:"
        title = f"Multiple Reports: {issue_display}"
        text = f"*{emoji} {report_count} reports* for {location_str}"
    else:
        emoji = ":warning:"
        title = f"New Issue: {issue_display}"
        text = f"*{emoji} {title}*\n*Location:* {location_str}"

    if description:
        text += f"\n*Details:* {description}"

    message = {
        "text": title,
        "blocks": [
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": text
                }
            },
            {
                "type": "actions",
                "elements": [
                    {
                        "type": "button",
                        "text": {"type": "plain_text", "text": "View Dashboard"},
                        "url": "http://localhost:3000/dashboard"
                    }
                ]
            }
        ]
    }

    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(webhook_url, json=message, timeout=10.0)
            return response.status_code == 200
    except Exception as e:
        print(f"[NOTIFY] Slack notification failed: {e}")
        return False


async def notify_staff(
    issue_type: str,
    location_name: str,
    sub_location: Optional[str] = None,
    description: Optional[str] = None,
    report_count: int = 1,
):
    """Send notification to staff about a new or escalated issue."""
    # Determine if this is an escalation (multiple reports)
    is_escalation = report_count >= 3

    # Send Slack notification
    await send_slack_notification(
        issue_type=issue_type,
        location_name=location_name,
        sub_location=sub_location,
        description=description,
        report_count=report_count,
        is_escalation=is_escalation,
    )

    # TODO: Add email notifications
    # TODO: Add push notifications
