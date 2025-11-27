# Virtual Concierge & Maintenance Reporter - MVP Design Document

---

## 1. Product Definition

### Value Proposition
**One sentence:** Frictionless QR-based issue reporting that turns every guest into a maintenance sensor.

### Problem Statement
- Guests notice small issues (broken remote, empty soap, dirty surfaces) but rarely report them
- Reporting friction is high: find staff, call front desk, navigate apps
- Issues go unnoticed for hours/days, degrading guest experience
- Staff lack visibility into real-time facility status

### MVP Solution
- QR codes placed at key locations (bathrooms, equipment, rooms)
- Scan → instant web app with pre-filled context
- Quick-tap issue selection (no typing required)
- Immediate staff notification
- Duplicate detection ("We already know about this")

### Non-Goals (MVP)
- Full concierge services (recommendations, bookings)
- Guest accounts or login
- Complex ticketing/workflow management
- Native mobile apps
- Multi-language support (v2)
- Photo/video uploads (v2)
- Analytics dashboards (v2)

### User Stories

**Guest Stories:**
- As a guest, I can scan a QR code and report an issue in under 10 seconds
- As a guest, I see confirmation that my report was received
- As a guest, I'm told if the issue is already known (so I don't feel ignored)
- As a guest, I don't need to download an app or create an account

**Staff Stories:**
- As staff, I receive instant notifications when issues are reported
- As staff, I see issue location with enough detail to find it immediately
- As staff, I can mark issues as resolved
- As staff, I see if the same issue has been reported multiple times (priority signal)

**Venue Manager Stories:**
- As a manager, I can set up new locations and generate QR codes
- As a manager, I can add/remove staff members
- As a manager, I can see all open issues at a glance
- As a manager, I can customize quick-select options per location type

---

## 2. User Flows

### Flow A: Guest Reports Issue (Happy Path)

```
┌─────────────────────────────────────────────────────────────────┐
│                        GUEST FLOW                                │
└─────────────────────────────────────────────────────────────────┘

[QR Code Scan]
      │
      ▼
┌─────────────────────────────────────────┐
│  🏨 Hilton Downtown                     │
│  📍 Men's Bathroom - Cubicle 3          │
│                                         │
│  "What's wrong?"                        │
│                                         │
│  ┌─────────────┐  ┌─────────────┐      │
│  │ 🧻 Toilet   │  │ 🧹 Cleaning │      │
│  │ paper out   │  │ required    │      │
│  └─────────────┘  └─────────────┘      │
│                                         │
│  ┌─────────────┐  ┌─────────────┐      │
│  │ 🔧 Something│  │ 💬 Something│      │
│  │ broken      │  │ else        │      │
│  └─────────────┘  └─────────────┘      │
└─────────────────────────────────────────┘
      │
      │ [Tap "Toilet paper out"]
      ▼
┌─────────────────────────────────────────┐
│  ✅ Got it!                             │
│                                         │
│  "Toilet paper out" reported for        │
│  Men's Bathroom - Cubicle 3             │
│                                         │
│  Staff have been notified.              │
│                                         │
│  ┌─────────────────────────────┐       │
│  │   Report another issue      │       │
│  └─────────────────────────────┘       │
│                                         │
│  Thank you for helping us improve!      │
└─────────────────────────────────────────┘
```

### Flow B: Issue Already Known

```
[Guest taps "Toilet paper out"]
      │
      ▼
┌─────────────────────────────────────────┐
│  👍 We're on it!                        │
│                                         │
│  This issue was reported 12 mins ago    │
│  and staff are aware.                   │
│                                         │
│  ┌─────────────────────────────┐       │
│  │   Report something else     │       │
│  └─────────────────────────────┘       │
│                                         │
│  Thanks for letting us know!            │
└─────────────────────────────────────────┘
```

### Flow C: "Something Else" (Free Text)

```
[Guest taps "Something else"]
      │
      ▼
┌─────────────────────────────────────────┐
│  📍 Men's Bathroom - Cubicle 3          │
│                                         │
│  Briefly describe the issue:            │
│                                         │
│  ┌─────────────────────────────┐       │
│  │ Door lock is stuck          │       │
│  └─────────────────────────────┘       │
│                                         │
│  ┌─────────────────────────────┐       │
│  │        Submit →             │       │
│  └─────────────────────────────┘       │
└─────────────────────────────────────────┘
```

### Flow D: Staff Dashboard (MVP)

```
┌─────────────────────────────────────────────────────────────────┐
│  CONCIERGE STAFF DASHBOARD          [Logout]                     │
│  Hilton Downtown                                                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  OPEN ISSUES (4)                    [Filter ▼] [Refresh 🔄]     │
│                                                                  │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ 🔴 URGENT  Men's Bathroom - Cubicle 3                       ││
│  │    Toilet paper out                                         ││
│  │    3 reports • First: 2 mins ago                            ││
│  │    [Mark Resolved ✓]                                        ││
│  └─────────────────────────────────────────────────────────────┘│
│                                                                  │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ 🟡 NEW    Gym - Treadmill #4                                ││
│  │    Something broken: "Belt making grinding noise"           ││
│  │    1 report • 8 mins ago                                    ││
│  │    [Mark Resolved ✓]                                        ││
│  └─────────────────────────────────────────────────────────────┘│
│                                                                  │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ 🟢 KNOWN  Lobby Bathroom                                    ││
│  │    Cleaning required                                        ││
│  │    1 report • 23 mins ago                                   ││
│  │    [Mark Resolved ✓]                                        ││
│  └─────────────────────────────────────────────────────────────┘│
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Flow E: Admin Setup (New Venue)

```
┌─────────────────────────────────────────────────────────────────┐
│  VENUE SETUP WIZARD                                              │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Step 1: Venue Details                                          │
│  ┌──────────────────────────────────────────┐                   │
│  │ Venue Name: [Hilton Downtown           ] │                   │
│  │ Type:       [Hotel              ▼]       │                   │
│  │ Address:    [123 Main St, NYC          ] │                   │
│  └──────────────────────────────────────────┘                   │
│                                                                  │
│  Step 2: Add Locations                                          │
│  ┌──────────────────────────────────────────┐                   │
│  │ + Add Location                           │                   │
│  │                                          │                   │
│  │ ✓ Men's Bathroom - Floor 1              │                   │
│  │   └─ Cubicle 1, Cubicle 2, Cubicle 3    │                   │
│  │ ✓ Women's Bathroom - Floor 1            │                   │
│  │ ✓ Gym                                   │                   │
│  │   └─ Treadmill 1-4, Bike 1-2            │                   │
│  └──────────────────────────────────────────┘                   │
│                                                                  │
│  Step 3: Generate QR Codes                                      │
│  ┌──────────────────────────────────────────┐                   │
│  │ [Download All QR Codes as PDF]           │                   │
│  │ [Download CSV for Label Printer]         │                   │
│  └──────────────────────────────────────────┘                   │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 3. Technical Architecture

### High-Level Architecture

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│   Guest      │     │   Staff      │     │   Admin      │
│   (Mobile)   │     │   (Mobile/   │     │   (Desktop)  │
│              │     │    Desktop)  │     │              │
└──────┬───────┘     └──────┬───────┘     └──────┬───────┘
       │                    │                    │
       │    HTTPS           │                    │
       ▼                    ▼                    ▼
┌─────────────────────────────────────────────────────────┐
│                    Next.js Frontend                      │
│                    (Vercel Edge)                         │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐     │
│  │ Guest UI    │  │ Staff UI    │  │ Admin UI    │     │
│  │ /report     │  │ /dashboard  │  │ /admin      │     │
│  └─────────────┘  └─────────────┘  └─────────────┘     │
└──────────────────────────┬──────────────────────────────┘
                           │
                           │ REST API
                           ▼
┌─────────────────────────────────────────────────────────┐
│                    FastAPI Backend                       │
│                    (Railway/Render)                      │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐     │
│  │ Issues API  │  │ Locations   │  │ Auth        │     │
│  │             │  │ API         │  │ (JWT)       │     │
│  └─────────────┘  └─────────────┘  └─────────────┘     │
│  ┌─────────────┐  ┌─────────────┐                      │
│  │ Duplicate   │  │ Notify      │                      │
│  │ Detection   │  │ Service     │                      │
│  └─────────────┘  └─────────────┘                      │
└──────────────────────────┬──────────────────────────────┘
                           │
           ┌───────────────┼───────────────┐
           ▼               ▼               ▼
    ┌────────────┐  ┌────────────┐  ┌────────────┐
    │ PostgreSQL │  │ Claude API │  │ Twilio/    │
    │ (Supabase) │  │ (LLM)      │  │ Slack      │
    └────────────┘  └────────────┘  └────────────┘
```

### Technology Choices (Opinionated)

| Layer | Choice | Rationale |
|-------|--------|-----------|
| Frontend | **Next.js 14 (App Router)** | SSR for fast first paint, React ecosystem, Vercel deploy |
| Backend | **FastAPI (Python)** | Fast to build, great for LLM integration, async support |
| Database | **PostgreSQL (Supabase)** | Relational integrity, free tier, real-time subscriptions |
| LLM | **Claude API** | Best for structured outputs, tool calling |
| Auth | **JWT + Supabase Auth** | Simple, staff-only auth needed |
| Hosting | **Vercel + Railway** | Fast deploys, generous free tiers |
| Notifications | **Slack webhooks (MVP)** | Zero setup, most venues use Slack |

### Database Schema

```sql
-- Venues (hotels, gyms, restaurants)
CREATE TABLE venues (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    type VARCHAR(50) NOT NULL, -- hotel, gym, restaurant, coworking
    address TEXT,
    timezone VARCHAR(50) DEFAULT 'UTC',
    settings JSONB DEFAULT '{}', -- custom quick options, branding
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Locations within a venue
CREATE TABLE locations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    venue_id UUID REFERENCES venues(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL, -- "Men's Bathroom"
    sub_location VARCHAR(255), -- "Cubicle 3"
    location_type VARCHAR(50) NOT NULL, -- bathroom, gym_equipment, room, lobby
    qr_code_id VARCHAR(20) UNIQUE NOT NULL, -- short code for URL
    metadata JSONB DEFAULT '{}', -- floor, building, asset details
    quick_options TEXT[] DEFAULT ARRAY[]::TEXT[], -- override default options
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Issues reported by guests
CREATE TABLE issues (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    location_id UUID REFERENCES locations(id) ON DELETE CASCADE,
    venue_id UUID REFERENCES venues(id) ON DELETE CASCADE,

    issue_type VARCHAR(100) NOT NULL, -- toilet_paper_out, cleaning, broken, other
    description TEXT, -- free text if "other"

    status VARCHAR(20) DEFAULT 'open', -- open, acknowledged, resolved
    priority VARCHAR(20) DEFAULT 'normal', -- low, normal, high, urgent

    report_count INT DEFAULT 1, -- incremented on duplicates
    first_reported_at TIMESTAMPTZ DEFAULT NOW(),
    last_reported_at TIMESTAMPTZ DEFAULT NOW(),
    resolved_at TIMESTAMPTZ,
    resolved_by UUID REFERENCES users(id),

    guest_session_id VARCHAR(100), -- anonymous session tracking
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Issue history for audit trail
CREATE TABLE issue_history (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    issue_id UUID REFERENCES issues(id) ON DELETE CASCADE,
    action VARCHAR(50) NOT NULL, -- created, report_added, acknowledged, resolved
    actor_type VARCHAR(20), -- guest, staff, system
    actor_id UUID, -- user_id if staff
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Users (staff and admins only, guests are anonymous)
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    venue_id UUID REFERENCES venues(id) ON DELETE CASCADE,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    name VARCHAR(255),
    role VARCHAR(20) NOT NULL, -- admin, manager, staff
    notification_prefs JSONB DEFAULT '{"slack": true, "email": false}',
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Notifications log
CREATE TABLE notifications (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    issue_id UUID REFERENCES issues(id) ON DELETE CASCADE,
    user_id UUID REFERENCES users(id),
    channel VARCHAR(20) NOT NULL, -- slack, email, sms
    status VARCHAR(20) DEFAULT 'pending', -- pending, sent, failed
    sent_at TIMESTAMPTZ,
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Indexes for performance
CREATE INDEX idx_issues_venue_status ON issues(venue_id, status);
CREATE INDEX idx_issues_location_status ON issues(location_id, status, last_reported_at);
CREATE INDEX idx_locations_qr_code ON locations(qr_code_id);
CREATE INDEX idx_users_venue ON users(venue_id);
```

### Sample Data

```sql
-- Sample venue
INSERT INTO venues (id, name, type, address) VALUES
('550e8400-e29b-41d4-a716-446655440000', 'Hilton Downtown', 'hotel', '123 Main St, NYC');

-- Sample locations
INSERT INTO locations (venue_id, name, sub_location, location_type, qr_code_id, quick_options) VALUES
('550e8400-e29b-41d4-a716-446655440000', 'Men''s Bathroom', 'Floor 1', 'bathroom', 'HTN-MB-F1',
 ARRAY['Toilet paper out', 'Cleaning required', 'Something broken']),
('550e8400-e29b-41d4-a716-446655440000', 'Men''s Bathroom - Cubicle 3', 'Floor 1', 'bathroom', 'HTN-MB-F1-C3', NULL),
('550e8400-e29b-41d4-a716-446655440000', 'Gym', 'Treadmill #4', 'gym_equipment', 'HTN-GYM-T4',
 ARRAY['Equipment broken', 'Cleaning required', 'Safety concern']);

-- Sample issue
INSERT INTO issues (location_id, venue_id, issue_type, status, report_count) VALUES
('...', '550e8400-e29b-41d4-a716-446655440000', 'toilet_paper_out', 'open', 3);

-- Sample user
INSERT INTO users (venue_id, email, password_hash, name, role) VALUES
('550e8400-e29b-41d4-a716-446655440000', 'staff@hilton.com', '$2b$...', 'John Smith', 'staff');
```

---

## 4. QR Code Strategy

### URL Structure

```
https://app.concierge.io/r/{qr_code_id}

Examples:
https://app.concierge.io/r/HTN-MB-F1-C3
https://app.concierge.io/r/HTN-GYM-T4
```

### QR Code ID Format

```
{VENUE_PREFIX}-{LOCATION_CODE}-{SUB_LOCATION}

HTN     = Hilton Downtown (venue prefix, 3 chars)
MB      = Men's Bathroom (location type)
F1      = Floor 1 (floor/area)
C3      = Cubicle 3 (specific asset)

Examples:
HTN-MB-F1-C3    → Hilton, Men's Bathroom, Floor 1, Cubicle 3
HTN-GYM-T4      → Hilton, Gym, Treadmill 4
SBX-CONF-RM2    → Starbucks, Conference Room 2
```

### Generation at Onboarding

```python
def generate_qr_code_id(venue: Venue, location: Location) -> str:
    """Generate a unique, human-readable QR code ID."""
    venue_prefix = generate_prefix(venue.name)  # "Hilton Downtown" → "HTN"
    location_code = LOCATION_TYPE_MAP[location.location_type]  # bathroom → "MB"
    sub_code = slugify(location.sub_location)[:4].upper()  # "Cubicle 3" → "C3"

    base_id = f"{venue_prefix}-{location_code}-{sub_code}"

    # Ensure uniqueness
    if exists(base_id):
        base_id = f"{base_id}-{random_suffix(2)}"

    return base_id
```

### QR Code Regeneration (Without Breaking Links)

**Strategy: Stable IDs + Redirect Layer**

1. QR codes use stable `qr_code_id` that never changes
2. If a code needs to be "regenerated" (e.g., security concern), create a NEW code
3. Old code can be:
   - Deactivated (shows "This code is no longer active")
   - Redirected to new code (via `redirect_to` field)

```sql
ALTER TABLE locations ADD COLUMN redirect_to UUID REFERENCES locations(id);
ALTER TABLE locations ADD COLUMN deactivated_at TIMESTAMPTZ;
```

### Security Considerations

| Risk | Mitigation |
|------|------------|
| QR code spoofing | HTTPS only, domain clearly visible, no sensitive actions |
| Spam/abuse | Rate limiting per session (5 reports/hour), CAPTCHA after 3 |
| Enumeration | QR IDs are not sequential, contain random component |
| Staff impersonation | Staff dashboard requires auth, separate domain path |
| Data scraping | No PII collected from guests, session IDs are ephemeral |

### Physical QR Code Design

```
┌─────────────────────────────┐
│                             │
│      [QR CODE IMAGE]        │
│                             │
│   📱 Scan to report issue   │
│                             │
│   Men's Bathroom            │
│   Cubicle 3                 │
│                             │
│   concierge.io/r/HTN-MB-C3  │
└─────────────────────────────┘
```

---

## 5. LLM Prompting & UX

### a) System Prompt Template

```
You are a friendly, efficient virtual concierge assistant for {venue_name}, a {venue_type}.

CURRENT CONTEXT:
- Location: {location_name} {sub_location}
- Location type: {location_type}
- Available quick options: {quick_options}
- Time: {current_time} ({timezone})

YOUR ROLE:
1. Help guests quickly report facility issues
2. Be warm but brief - guests are busy
3. Guide them to quick-select options when possible
4. Only ask for details if "Something else" is selected

STRICT RULES:
- NEVER make up information about the venue or staff
- NEVER promise specific resolution times
- NEVER ask for personal information (name, room number, etc.)
- ALWAYS confirm what was reported before submitting
- If unsure, ask a clarifying question
- Keep responses under 2 sentences

TONE:
- Professional yet friendly
- Apologetic for the inconvenience
- Grateful for the report
- Reassuring that help is coming

TOOLS AVAILABLE:
- submit_issue: Log an issue with the system
- check_existing_issue: See if this issue is already reported
- get_quick_options: Get the quick-select options for this location
```

### b) Tool/Function Definitions

```json
{
  "tools": [
    {
      "name": "check_existing_issue",
      "description": "Check if there's an open issue for this location matching the described problem",
      "parameters": {
        "type": "object",
        "properties": {
          "location_id": {
            "type": "string",
            "description": "The location UUID"
          },
          "issue_type": {
            "type": "string",
            "enum": ["toilet_paper_out", "cleaning_required", "broken", "other"]
          }
        },
        "required": ["location_id", "issue_type"]
      }
    },
    {
      "name": "submit_issue",
      "description": "Submit a new issue report or add to existing issue count",
      "parameters": {
        "type": "object",
        "properties": {
          "location_id": {
            "type": "string"
          },
          "issue_type": {
            "type": "string",
            "enum": ["toilet_paper_out", "cleaning_required", "broken", "other"]
          },
          "description": {
            "type": "string",
            "description": "Free text description, required if issue_type is 'other'"
          },
          "is_duplicate": {
            "type": "boolean",
            "description": "True if adding to existing issue"
          },
          "existing_issue_id": {
            "type": "string",
            "description": "If is_duplicate, the ID of the existing issue"
          }
        },
        "required": ["location_id", "issue_type"]
      }
    },
    {
      "name": "get_confirmation_message",
      "description": "Get the appropriate confirmation message to show the user",
      "parameters": {
        "type": "object",
        "properties": {
          "was_duplicate": {
            "type": "boolean"
          },
          "issue_type": {
            "type": "string"
          },
          "time_since_first_report": {
            "type": "string",
            "description": "Human readable time, e.g., '12 minutes ago'"
          }
        },
        "required": ["was_duplicate", "issue_type"]
      }
    }
  ]
}
```

### c) Example Dialogues

#### Example 1: Bathroom Cubicle

```
SYSTEM: [System prompt with context]
- Location: Men's Bathroom - Cubicle 3
- Location type: bathroom
- Quick options: ["Toilet paper out", "Cleaning required", "Something broken", "Something else"]

USER: [Scans QR code - initial load]

ASSISTANT: Hi! You're at Men's Bathroom - Cubicle 3.

What can I help with?

[QUICK OPTIONS DISPLAYED AS BUTTONS]
• 🧻 Toilet paper out
• 🧹 Cleaning required
• 🔧 Something broken
• 💬 Something else

USER: [Taps "Toilet paper out"]

ASSISTANT: [Calls check_existing_issue(location_id, "toilet_paper_out")]

TOOL RESPONSE: {
  "exists": true,
  "issue_id": "abc-123",
  "first_reported": "2024-01-15T10:30:00Z",
  "report_count": 2
}

ASSISTANT: [Calls submit_issue(location_id, "toilet_paper_out", is_duplicate=true, existing_issue_id="abc-123")]

TOOL RESPONSE: { "success": true, "report_count": 3 }

ASSISTANT: 👍 We're already on it!

This was reported 12 minutes ago and staff are aware. Thanks for confirming — it helps us prioritize.

[BUTTON: Report something else]
```

#### Example 2: Gym Equipment

```
SYSTEM: [System prompt with context]
- Location: Gym - Treadmill #4
- Location type: gym_equipment
- Quick options: ["Equipment broken", "Cleaning required", "Safety concern", "Something else"]

USER: [Scans QR code - initial load]

ASSISTANT: Hi! You're at Gym - Treadmill #4.

What's the issue?

[QUICK OPTIONS]
• ⚙️ Equipment broken
• 🧹 Cleaning required
• ⚠️ Safety concern
• 💬 Something else

USER: [Taps "Something else"]

ASSISTANT: No problem — briefly describe what's wrong:

[TEXT INPUT FIELD]

USER: The belt is making a loud grinding noise when running

ASSISTANT: Got it — grinding noise from the treadmill belt.

[Calls check_existing_issue(location_id, "other")]

TOOL RESPONSE: { "exists": false }

[Calls submit_issue(location_id, "other", description="Belt making grinding noise when running")]

TOOL RESPONSE: { "success": true, "issue_id": "xyz-789" }

ASSISTANT: ✅ Reported!

I've flagged "grinding noise from belt" for Treadmill #4. Staff have been notified.

Thanks for helping keep the gym safe!

[BUTTON: Report another issue]
```

---

## 6. API Design

### Base URL
```
Production: https://api.concierge.io/v1
Development: http://localhost:8000/v1
```

### Authentication

**Guest endpoints:** No auth required (rate limited by IP + session)
**Staff/Admin endpoints:** JWT Bearer token

```
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
```

### Endpoints

#### Guest Endpoints (Public)

```
GET  /locations/{qr_code_id}
POST /issues
GET  /issues/check-duplicate
```

#### Staff Endpoints (Authenticated)

```
GET    /venues/{venue_id}/issues
PATCH  /issues/{issue_id}
GET    /issues/{issue_id}/history
```

#### Admin Endpoints (Authenticated + Admin Role)

```
POST   /venues
GET    /venues/{venue_id}
PATCH  /venues/{venue_id}
POST   /venues/{venue_id}/locations
PATCH  /locations/{location_id}
DELETE /locations/{location_id}
POST   /venues/{venue_id}/users
GET    /venues/{venue_id}/qr-codes/download
```

### Request/Response Examples

#### GET /locations/{qr_code_id}

```bash
GET /v1/locations/HTN-MB-F1-C3
```

Response (200):
```json
{
  "id": "loc_abc123",
  "venue": {
    "id": "ven_xyz789",
    "name": "Hilton Downtown",
    "type": "hotel"
  },
  "name": "Men's Bathroom",
  "sub_location": "Cubicle 3",
  "location_type": "bathroom",
  "quick_options": [
    {"id": "toilet_paper_out", "label": "Toilet paper out", "icon": "🧻"},
    {"id": "cleaning_required", "label": "Cleaning required", "icon": "🧹"},
    {"id": "broken", "label": "Something broken", "icon": "🔧"},
    {"id": "other", "label": "Something else", "icon": "💬"}
  ]
}
```

#### POST /issues

```bash
POST /v1/issues
Content-Type: application/json

{
  "location_id": "loc_abc123",
  "issue_type": "toilet_paper_out",
  "description": null,
  "session_id": "sess_xyz789"
}
```

Response (201):
```json
{
  "id": "iss_def456",
  "status": "open",
  "was_duplicate": true,
  "existing_issue": {
    "id": "iss_existing123",
    "first_reported_at": "2024-01-15T10:30:00Z",
    "report_count": 3
  },
  "message": "Thanks! This issue was reported 12 minutes ago. Staff are aware."
}
```

#### GET /issues/check-duplicate

```bash
GET /v1/issues/check-duplicate?location_id=loc_abc123&issue_type=toilet_paper_out
```

Response (200):
```json
{
  "exists": true,
  "issue": {
    "id": "iss_existing123",
    "issue_type": "toilet_paper_out",
    "first_reported_at": "2024-01-15T10:30:00Z",
    "report_count": 2,
    "status": "open"
  }
}
```

#### GET /venues/{venue_id}/issues (Staff)

```bash
GET /v1/venues/ven_xyz789/issues?status=open&limit=20
Authorization: Bearer eyJ...
```

Response (200):
```json
{
  "issues": [
    {
      "id": "iss_def456",
      "location": {
        "id": "loc_abc123",
        "name": "Men's Bathroom",
        "sub_location": "Cubicle 3"
      },
      "issue_type": "toilet_paper_out",
      "description": null,
      "status": "open",
      "priority": "high",
      "report_count": 3,
      "first_reported_at": "2024-01-15T10:30:00Z",
      "last_reported_at": "2024-01-15T10:42:00Z"
    }
  ],
  "total": 4,
  "has_more": false
}
```

#### PATCH /issues/{issue_id}

```bash
PATCH /v1/issues/iss_def456
Authorization: Bearer eyJ...
Content-Type: application/json

{
  "status": "resolved"
}
```

Response (200):
```json
{
  "id": "iss_def456",
  "status": "resolved",
  "resolved_at": "2024-01-15T10:55:00Z",
  "resolved_by": {
    "id": "usr_staff123",
    "name": "John Smith"
  }
}
```

### Error Response Format

```json
{
  "error": {
    "code": "LOCATION_NOT_FOUND",
    "message": "The scanned QR code is not recognized.",
    "details": {
      "qr_code_id": "INVALID-CODE"
    }
  }
}
```

Error codes:
- `LOCATION_NOT_FOUND` (404)
- `LOCATION_INACTIVE` (410)
- `RATE_LIMITED` (429)
- `VALIDATION_ERROR` (400)
- `UNAUTHORIZED` (401)
- `FORBIDDEN` (403)
- `INTERNAL_ERROR` (500)

### Staff Notifications

**MVP: Slack Webhook**

When a new issue is created (not duplicate):

```bash
POST https://hooks.slack.com/services/xxx/yyy/zzz
Content-Type: application/json

{
  "text": "🚨 New Issue Reported",
  "blocks": [
    {
      "type": "section",
      "text": {
        "type": "mrkdwn",
        "text": "*🚨 New Issue*\n*Location:* Men's Bathroom - Cubicle 3\n*Issue:* Toilet paper out\n*Time:* 2 mins ago"
      }
    },
    {
      "type": "actions",
      "elements": [
        {
          "type": "button",
          "text": {"type": "plain_text", "text": "View Dashboard"},
          "url": "https://app.concierge.io/dashboard"
        }
      ]
    }
  ]
}
```

When duplicate reports increase priority:

```bash
{
  "text": "⚠️ Multiple reports for Men's Bathroom - Cubicle 3 (3 reports in 15 mins)"
}
```

---

## 7. MVP Code Scaffolding

### Next.js Frontend: Report Page

```typescript
// app/r/[qrCode]/page.tsx
import { notFound } from 'next/navigation';
import { ReportInterface } from '@/components/ReportInterface';

interface PageProps {
  params: { qrCode: string };
}

async function getLocation(qrCode: string) {
  const res = await fetch(`${process.env.API_URL}/v1/locations/${qrCode}`, {
    cache: 'no-store',
  });

  if (!res.ok) {
    if (res.status === 404) return null;
    throw new Error('Failed to fetch location');
  }

  return res.json();
}

export default async function ReportPage({ params }: PageProps) {
  const location = await getLocation(params.qrCode);

  if (!location) {
    notFound();
  }

  return (
    <main className="min-h-screen bg-gray-50 p-4">
      <ReportInterface location={location} />
    </main>
  );
}
```

```typescript
// components/ReportInterface.tsx
'use client';

import { useState } from 'react';
import { Location, QuickOption } from '@/types';

interface Props {
  location: Location;
}

type Step = 'select' | 'other-input' | 'confirming' | 'done';

export function ReportInterface({ location }: Props) {
  const [step, setStep] = useState<Step>('select');
  const [selectedOption, setSelectedOption] = useState<string | null>(null);
  const [otherText, setOtherText] = useState('');
  const [result, setResult] = useState<any>(null);

  const handleOptionSelect = async (option: QuickOption) => {
    if (option.id === 'other') {
      setStep('other-input');
      return;
    }

    setSelectedOption(option.id);
    setStep('confirming');
    await submitIssue(option.id, null);
  };

  const handleOtherSubmit = async () => {
    if (!otherText.trim()) return;
    setStep('confirming');
    await submitIssue('other', otherText);
  };

  const submitIssue = async (issueType: string, description: string | null) => {
    try {
      const res = await fetch('/api/issues', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          location_id: location.id,
          issue_type: issueType,
          description,
          session_id: getSessionId(),
        }),
      });

      const data = await res.json();
      setResult(data);
      setStep('done');
    } catch (error) {
      console.error('Failed to submit issue:', error);
    }
  };

  return (
    <div className="max-w-md mx-auto">
      {/* Header */}
      <div className="text-center mb-6">
        <h1 className="text-xl font-semibold text-gray-900">
          {location.venue.name}
        </h1>
        <p className="text-gray-600">
          📍 {location.name}
          {location.sub_location && ` - ${location.sub_location}`}
        </p>
      </div>

      {/* Step: Select Option */}
      {step === 'select' && (
        <div>
          <p className="text-center text-gray-700 mb-4">What's wrong?</p>
          <div className="grid grid-cols-2 gap-3">
            {location.quick_options.map((option) => (
              <button
                key={option.id}
                onClick={() => handleOptionSelect(option)}
                className="p-4 bg-white rounded-lg border-2 border-gray-200
                         hover:border-blue-500 hover:bg-blue-50 transition-colors
                         text-left"
              >
                <span className="text-2xl block mb-1">{option.icon}</span>
                <span className="text-sm font-medium">{option.label}</span>
              </button>
            ))}
          </div>
        </div>
      )}

      {/* Step: Other Input */}
      {step === 'other-input' && (
        <div>
          <p className="text-gray-700 mb-3">Briefly describe the issue:</p>
          <textarea
            value={otherText}
            onChange={(e) => setOtherText(e.target.value)}
            className="w-full p-3 border rounded-lg mb-3"
            rows={3}
            placeholder="e.g., Door lock is stuck"
            maxLength={500}
          />
          <button
            onClick={handleOtherSubmit}
            disabled={!otherText.trim()}
            className="w-full py-3 bg-blue-600 text-white rounded-lg
                     hover:bg-blue-700 disabled:bg-gray-300"
          >
            Submit
          </button>
        </div>
      )}

      {/* Step: Confirming */}
      {step === 'confirming' && (
        <div className="text-center py-8">
          <div className="animate-spin h-8 w-8 border-4 border-blue-600
                        border-t-transparent rounded-full mx-auto mb-4" />
          <p className="text-gray-600">Submitting...</p>
        </div>
      )}

      {/* Step: Done */}
      {step === 'done' && result && (
        <div className="text-center py-6">
          {result.was_duplicate ? (
            <>
              <div className="text-4xl mb-3">👍</div>
              <h2 className="text-xl font-semibold mb-2">We're on it!</h2>
              <p className="text-gray-600 mb-4">
                This issue was reported {formatTimeAgo(result.existing_issue.first_reported_at)}
                and staff are aware.
              </p>
            </>
          ) : (
            <>
              <div className="text-4xl mb-3">✅</div>
              <h2 className="text-xl font-semibold mb-2">Got it!</h2>
              <p className="text-gray-600 mb-4">
                Staff have been notified. Thanks for letting us know!
              </p>
            </>
          )}
          <button
            onClick={() => {
              setStep('select');
              setSelectedOption(null);
              setOtherText('');
              setResult(null);
            }}
            className="text-blue-600 hover:underline"
          >
            Report another issue
          </button>
        </div>
      )}
    </div>
  );
}

function getSessionId(): string {
  let sessionId = sessionStorage.getItem('concierge_session');
  if (!sessionId) {
    sessionId = `sess_${crypto.randomUUID()}`;
    sessionStorage.setItem('concierge_session', sessionId);
  }
  return sessionId;
}

function formatTimeAgo(dateString: string): string {
  const date = new Date(dateString);
  const now = new Date();
  const diffMins = Math.floor((now.getTime() - date.getTime()) / 60000);

  if (diffMins < 1) return 'just now';
  if (diffMins < 60) return `${diffMins} mins ago`;
  if (diffMins < 1440) return `${Math.floor(diffMins / 60)} hours ago`;
  return `${Math.floor(diffMins / 1440)} days ago`;
}
```

### FastAPI Backend

```python
# main.py
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime, timedelta
from typing import Optional
import uuid

app = FastAPI(title="Concierge API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic Models
class LocationResponse(BaseModel):
    id: str
    venue: dict
    name: str
    sub_location: Optional[str]
    location_type: str
    quick_options: list

class IssueCreate(BaseModel):
    location_id: str
    issue_type: str
    description: Optional[str] = None
    session_id: str

class IssueResponse(BaseModel):
    id: str
    status: str
    was_duplicate: bool
    existing_issue: Optional[dict] = None
    message: str

# Database connection (using asyncpg in production)
from database import get_db, Database

# Endpoints
@app.get("/v1/locations/{qr_code_id}", response_model=LocationResponse)
async def get_location(qr_code_id: str, db: Database = Depends(get_db)):
    """Get location details by QR code ID."""
    location = await db.fetchrow("""
        SELECT l.*, v.name as venue_name, v.type as venue_type, v.id as venue_id
        FROM locations l
        JOIN venues v ON l.venue_id = v.id
        WHERE l.qr_code_id = $1 AND l.is_active = TRUE
    """, qr_code_id)

    if not location:
        raise HTTPException(status_code=404, detail={
            "code": "LOCATION_NOT_FOUND",
            "message": "The scanned QR code is not recognized."
        })

    # Get quick options (use location override or venue defaults)
    quick_options = location['quick_options'] or get_default_options(location['location_type'])

    return LocationResponse(
        id=str(location['id']),
        venue={
            "id": str(location['venue_id']),
            "name": location['venue_name'],
            "type": location['venue_type']
        },
        name=location['name'],
        sub_location=location['sub_location'],
        location_type=location['location_type'],
        quick_options=format_quick_options(quick_options)
    )


@app.get("/v1/issues/check-duplicate")
async def check_duplicate(
    location_id: str,
    issue_type: str,
    db: Database = Depends(get_db)
):
    """Check if there's an existing open issue for this location/type."""
    existing = await find_existing_issue(db, location_id, issue_type)

    if existing:
        return {
            "exists": True,
            "issue": {
                "id": str(existing['id']),
                "issue_type": existing['issue_type'],
                "first_reported_at": existing['first_reported_at'].isoformat(),
                "report_count": existing['report_count'],
                "status": existing['status']
            }
        }

    return {"exists": False, "issue": None}


@app.post("/v1/issues", response_model=IssueResponse)
async def create_issue(issue: IssueCreate, db: Database = Depends(get_db)):
    """Create a new issue or add to existing duplicate."""

    # Check for existing issue in same location (within last 4 hours)
    existing = await find_existing_issue(db, issue.location_id, issue.issue_type)

    if existing:
        # Increment report count
        await db.execute("""
            UPDATE issues
            SET report_count = report_count + 1,
                last_reported_at = NOW(),
                priority = CASE WHEN report_count >= 3 THEN 'high' ELSE priority END
            WHERE id = $1
        """, existing['id'])

        # Log history
        await db.execute("""
            INSERT INTO issue_history (issue_id, action, actor_type, metadata)
            VALUES ($1, 'report_added', 'guest', $2)
        """, existing['id'], {"session_id": issue.session_id})

        time_ago = format_time_ago(existing['first_reported_at'])

        return IssueResponse(
            id=str(existing['id']),
            status=existing['status'],
            was_duplicate=True,
            existing_issue={
                "id": str(existing['id']),
                "first_reported_at": existing['first_reported_at'].isoformat(),
                "report_count": existing['report_count'] + 1
            },
            message=f"Thanks! This issue was reported {time_ago}. Staff are aware."
        )

    # Create new issue
    location = await db.fetchrow("SELECT venue_id FROM locations WHERE id = $1", issue.location_id)
    if not location:
        raise HTTPException(status_code=400, detail="Invalid location")

    issue_id = uuid.uuid4()
    await db.execute("""
        INSERT INTO issues (id, location_id, venue_id, issue_type, description, guest_session_id)
        VALUES ($1, $2, $3, $4, $5, $6)
    """, issue_id, issue.location_id, location['venue_id'],
        issue.issue_type, issue.description, issue.session_id)

    # Log history
    await db.execute("""
        INSERT INTO issue_history (issue_id, action, actor_type, metadata)
        VALUES ($1, 'created', 'guest', $2)
    """, issue_id, {"session_id": issue.session_id})

    # Send notification (async, don't block response)
    await notify_staff(issue_id, issue.location_id, issue.issue_type, issue.description)

    return IssueResponse(
        id=str(issue_id),
        status="open",
        was_duplicate=False,
        message="Staff have been notified. Thanks for letting us know!"
    )


# Helper functions
async def find_existing_issue(db: Database, location_id: str, issue_type: str):
    """Find an open issue for this location/type within the dedup window."""
    DEDUP_WINDOW_HOURS = 4

    return await db.fetchrow("""
        SELECT id, issue_type, first_reported_at, report_count, status
        FROM issues
        WHERE location_id = $1
          AND issue_type = $2
          AND status = 'open'
          AND first_reported_at > NOW() - INTERVAL '%s hours'
        ORDER BY first_reported_at DESC
        LIMIT 1
    """ % DEDUP_WINDOW_HOURS, location_id, issue_type)


def get_default_options(location_type: str) -> list:
    """Get default quick options based on location type."""
    defaults = {
        "bathroom": ["Toilet paper out", "Cleaning required", "Something broken", "Something else"],
        "gym_equipment": ["Equipment broken", "Cleaning required", "Safety concern", "Something else"],
        "hotel_room": ["Something broken", "Cleaning required", "Missing amenity", "Something else"],
        "restaurant": ["Table dirty", "Something broken", "Service issue", "Something else"],
    }
    return defaults.get(location_type, ["Something broken", "Cleaning required", "Something else"])


def format_quick_options(options: list) -> list:
    """Format options with icons."""
    icons = {
        "Toilet paper out": "🧻",
        "Cleaning required": "🧹",
        "Something broken": "🔧",
        "Something else": "💬",
        "Equipment broken": "⚙️",
        "Safety concern": "⚠️",
        "Missing amenity": "📦",
        "Table dirty": "🍽️",
        "Service issue": "🔔",
    }

    return [
        {
            "id": option.lower().replace(" ", "_"),
            "label": option,
            "icon": icons.get(option, "📝")
        }
        for option in options
    ]


def format_time_ago(dt: datetime) -> str:
    """Format datetime as human-readable time ago."""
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


async def notify_staff(issue_id, location_id, issue_type, description):
    """Send notification to staff via Slack webhook."""
    import httpx

    # Get location details for notification
    # In production, fetch from DB

    webhook_url = os.getenv("SLACK_WEBHOOK_URL")
    if not webhook_url:
        return

    message = {
        "text": f"🚨 New Issue: {issue_type.replace('_', ' ').title()}",
        "blocks": [
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"*🚨 New Issue Reported*\n*Type:* {issue_type.replace('_', ' ').title()}\n*Location:* [Fetched from DB]"
                }
            }
        ]
    }

    if description:
        message["blocks"][0]["text"]["text"] += f"\n*Details:* {description}"

    async with httpx.AsyncClient() as client:
        await client.post(webhook_url, json=message)
```

### Database Migration (SQL)

```sql
-- migrations/001_initial_schema.sql

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- Venues table
CREATE TABLE venues (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    type VARCHAR(50) NOT NULL CHECK (type IN ('hotel', 'gym', 'restaurant', 'coworking', 'other')),
    address TEXT,
    timezone VARCHAR(50) DEFAULT 'UTC',
    settings JSONB DEFAULT '{}',
    slack_webhook_url TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Locations table
CREATE TABLE locations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    venue_id UUID NOT NULL REFERENCES venues(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL,
    sub_location VARCHAR(255),
    location_type VARCHAR(50) NOT NULL CHECK (location_type IN ('bathroom', 'gym_equipment', 'hotel_room', 'restaurant', 'lobby', 'conference', 'other')),
    qr_code_id VARCHAR(30) UNIQUE NOT NULL,
    metadata JSONB DEFAULT '{}',
    quick_options TEXT[],
    is_active BOOLEAN DEFAULT TRUE,
    redirect_to UUID REFERENCES locations(id),
    deactivated_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Users table (staff and admins)
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    venue_id UUID NOT NULL REFERENCES venues(id) ON DELETE CASCADE,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    name VARCHAR(255),
    role VARCHAR(20) NOT NULL CHECK (role IN ('admin', 'manager', 'staff')),
    notification_prefs JSONB DEFAULT '{"slack": true, "email": false}',
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Issues table
CREATE TABLE issues (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    location_id UUID NOT NULL REFERENCES locations(id) ON DELETE CASCADE,
    venue_id UUID NOT NULL REFERENCES venues(id) ON DELETE CASCADE,
    issue_type VARCHAR(100) NOT NULL,
    description TEXT,
    status VARCHAR(20) DEFAULT 'open' CHECK (status IN ('open', 'acknowledged', 'in_progress', 'resolved')),
    priority VARCHAR(20) DEFAULT 'normal' CHECK (priority IN ('low', 'normal', 'high', 'urgent')),
    report_count INT DEFAULT 1,
    first_reported_at TIMESTAMPTZ DEFAULT NOW(),
    last_reported_at TIMESTAMPTZ DEFAULT NOW(),
    resolved_at TIMESTAMPTZ,
    resolved_by UUID REFERENCES users(id),
    guest_session_id VARCHAR(100),
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Issue history table
CREATE TABLE issue_history (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    issue_id UUID NOT NULL REFERENCES issues(id) ON DELETE CASCADE,
    action VARCHAR(50) NOT NULL CHECK (action IN ('created', 'report_added', 'acknowledged', 'in_progress', 'resolved', 'reopened')),
    actor_type VARCHAR(20) CHECK (actor_type IN ('guest', 'staff', 'system')),
    actor_id UUID REFERENCES users(id),
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Notifications table
CREATE TABLE notifications (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    issue_id UUID NOT NULL REFERENCES issues(id) ON DELETE CASCADE,
    user_id UUID REFERENCES users(id),
    channel VARCHAR(20) NOT NULL CHECK (channel IN ('slack', 'email', 'sms', 'push')),
    status VARCHAR(20) DEFAULT 'pending' CHECK (status IN ('pending', 'sent', 'failed')),
    sent_at TIMESTAMPTZ,
    error_message TEXT,
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_locations_qr_code ON locations(qr_code_id) WHERE is_active = TRUE;
CREATE INDEX idx_locations_venue ON locations(venue_id);
CREATE INDEX idx_issues_venue_status ON issues(venue_id, status);
CREATE INDEX idx_issues_location_status_time ON issues(location_id, status, first_reported_at DESC);
CREATE INDEX idx_issues_open_recent ON issues(venue_id, first_reported_at DESC) WHERE status = 'open';
CREATE INDEX idx_issue_history_issue ON issue_history(issue_id);
CREATE INDEX idx_users_venue ON users(venue_id) WHERE is_active = TRUE;
CREATE INDEX idx_notifications_issue ON notifications(issue_id);

-- Updated_at trigger
CREATE OR REPLACE FUNCTION update_updated_at()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER venues_updated_at BEFORE UPDATE ON venues
    FOR EACH ROW EXECUTE FUNCTION update_updated_at();

CREATE TRIGGER users_updated_at BEFORE UPDATE ON users
    FOR EACH ROW EXECUTE FUNCTION update_updated_at();

-- Seed data for testing
INSERT INTO venues (id, name, type, address, slack_webhook_url) VALUES
    ('550e8400-e29b-41d4-a716-446655440000', 'Hilton Downtown', 'hotel', '123 Main St, New York, NY 10001', 'https://hooks.slack.com/services/xxx/yyy/zzz');

INSERT INTO locations (venue_id, name, sub_location, location_type, qr_code_id, quick_options) VALUES
    ('550e8400-e29b-41d4-a716-446655440000', 'Men''s Bathroom', 'Floor 1', 'bathroom', 'HTN-MB-F1', NULL),
    ('550e8400-e29b-41d4-a716-446655440000', 'Men''s Bathroom - Cubicle 1', 'Floor 1', 'bathroom', 'HTN-MB-F1-C1', NULL),
    ('550e8400-e29b-41d4-a716-446655440000', 'Men''s Bathroom - Cubicle 2', 'Floor 1', 'bathroom', 'HTN-MB-F1-C2', NULL),
    ('550e8400-e29b-41d4-a716-446655440000', 'Men''s Bathroom - Cubicle 3', 'Floor 1', 'bathroom', 'HTN-MB-F1-C3', NULL),
    ('550e8400-e29b-41d4-a716-446655440000', 'Gym', 'Treadmill #4', 'gym_equipment', 'HTN-GYM-T4', ARRAY['Equipment broken', 'Cleaning required', 'Safety concern', 'Something else']),
    ('550e8400-e29b-41d4-a716-446655440000', 'Lobby', NULL, 'lobby', 'HTN-LOBBY', ARRAY['Cleaning required', 'Something broken', 'Something else']);

INSERT INTO users (venue_id, email, password_hash, name, role) VALUES
    ('550e8400-e29b-41d4-a716-446655440000', 'admin@hilton.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.G6E3Ej5i6v5Xiy', 'Admin User', 'admin'),
    ('550e8400-e29b-41d4-a716-446655440000', 'staff@hilton.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.G6E3Ej5i6v5Xiy', 'John Smith', 'staff');
```

---

## 8. Build Plan: 10-Step MVP Roadmap

### Week 1: Foundation

**Step 1: Project Setup (Day 1)**
- [ ] Initialize Next.js 14 project with TypeScript
- [ ] Initialize FastAPI project with Poetry
- [ ] Set up Supabase project (free tier)
- [ ] Configure ESLint, Prettier, Black
- [ ] Set up Git repository with branch protection

**Step 2: Database & API Foundation (Day 1-2)**
- [ ] Run initial migration on Supabase
- [ ] Set up FastAPI database connection (asyncpg)
- [ ] Implement `GET /locations/{qr_code_id}` endpoint
- [ ] Test with seed data

**Step 3: Guest Report Flow - Backend (Day 2-3)**
- [ ] Implement `GET /issues/check-duplicate` endpoint
- [ ] Implement `POST /issues` endpoint
- [ ] Implement duplicate detection logic
- [ ] Add rate limiting middleware
- [ ] Write unit tests for issue creation

**Step 4: Guest Report Flow - Frontend (Day 3-4)**
- [ ] Build `/r/[qrCode]` page with location fetch
- [ ] Build `ReportInterface` component
- [ ] Implement quick-select buttons
- [ ] Implement "Something else" text input
- [ ] Build confirmation/duplicate screens
- [ ] Mobile-first responsive styling

**Step 5: Notifications (Day 4-5)**
- [ ] Implement Slack webhook notification
- [ ] Add notification logging to DB
- [ ] Test end-to-end: scan → report → Slack

### Week 2: Staff Tools & Polish

**Step 6: Staff Authentication (Day 6)**
- [ ] Implement JWT auth with Supabase Auth
- [ ] Build login page
- [ ] Add auth middleware to protected routes
- [ ] Implement logout

**Step 7: Staff Dashboard (Day 6-7)**
- [ ] Build `/dashboard` page
- [ ] Implement `GET /venues/{id}/issues` endpoint
- [ ] Display open issues list with priority indicators
- [ ] Implement "Mark Resolved" action
- [ ] Add real-time refresh (polling every 30s for MVP)

**Step 8: Admin Setup (Day 7-8)**
- [ ] Build `/admin/venues` page
- [ ] Implement `POST /venues` and `POST /locations` endpoints
- [ ] Build location creation form
- [ ] Implement QR code generation (use `qrcode` library)
- [ ] Build QR code download (PDF with labels)

**Step 9: Testing & Bug Fixes (Day 9)**
- [ ] End-to-end testing of all flows
- [ ] Mobile device testing (iOS Safari, Android Chrome)
- [ ] Edge cases: invalid QR codes, network errors
- [ ] Performance testing with realistic load

**Step 10: Deploy & Document (Day 10)**
- [ ] Deploy frontend to Vercel
- [ ] Deploy backend to Railway
- [ ] Configure production environment variables
- [ ] Set up basic monitoring (Vercel Analytics, Railway logs)
- [ ] Write deployment runbook
- [ ] Create demo venue with test QR codes

---

## Quick Reference: File Structure

```
concierge/
├── frontend/                    # Next.js app
│   ├── app/
│   │   ├── r/[qrCode]/         # Guest report page
│   │   ├── dashboard/          # Staff dashboard
│   │   ├── admin/              # Admin portal
│   │   └── api/                # API routes (proxy to backend)
│   ├── components/
│   │   ├── ReportInterface.tsx
│   │   ├── IssueCard.tsx
│   │   └── QuickOptionButton.tsx
│   └── lib/
│       ├── api.ts              # API client
│       └── types.ts            # TypeScript types
│
├── backend/                     # FastAPI app
│   ├── app/
│   │   ├── main.py
│   │   ├── routers/
│   │   │   ├── locations.py
│   │   │   ├── issues.py
│   │   │   └── admin.py
│   │   ├── models/             # Pydantic models
│   │   ├── services/
│   │   │   ├── duplicate.py
│   │   │   └── notify.py
│   │   └── db/
│   │       └── connection.py
│   ├── migrations/
│   │   └── 001_initial.sql
│   └── tests/
│
└── docs/
    └── DESIGN_DOC.md           # This file
```

---

## Appendix: Environment Variables

```bash
# Frontend (.env.local)
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_APP_URL=http://localhost:3000

# Backend (.env)
DATABASE_URL=postgresql://user:pass@host:5432/concierge
SLACK_WEBHOOK_URL=https://hooks.slack.com/services/xxx/yyy/zzz
JWT_SECRET=your-secret-key
CORS_ORIGINS=http://localhost:3000,https://app.concierge.io
```

---

*Document generated for Concierge MVP - Ready for implementation*
