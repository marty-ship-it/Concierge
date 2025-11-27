# Concierge - Virtual Maintenance Reporter MVP

QR-based issue reporting for hotels, gyms, and venues.

## Quick Start

```bash
# Terminal 1: Start backend
cd backend
source venv/bin/activate
uvicorn app.main:app --reload

# Terminal 2: Start frontend
cd frontend
npm run dev
```

Open http://localhost:3000 and click a demo QR link to test.

## Demo QR Codes

| Code | Location |
|------|----------|
| HTN-MB-F1-C3 | Men's Bathroom - Cubicle 3 |
| HTN-GYM-T4 | Gym - Treadmill #4 |
| HTN-LOBBY | Lobby |
| HTN-RM-101 | Room 101 |

## API Endpoints

- `GET /v1/locations/{qr_code}` - Get location details
- `POST /v1/issues` - Create issue report
- `GET /v1/issues/check-duplicate` - Check for existing issues
- `GET /v1/venues/{venue_id}/issues` - List issues (staff)
- `PATCH /v1/issues/{issue_id}` - Update issue status

## Project Structure

```
├── frontend/          # Next.js 14 app
│   └── src/
│       ├── app/r/[qrCode]/  # QR report page
│       ├── components/      # React components
│       └── lib/            # API client
├── backend/           # FastAPI app
│   └── app/
│       ├── routers/   # API routes
│       ├── services/  # Business logic
│       └── db/        # Database (mock for dev)
└── DESIGN_DOC.md      # Full architecture doc
```

## Configuration

Backend `.env`:
```
USE_MOCK_DB=true
SLACK_WEBHOOK_URL=https://hooks.slack.com/...
```

Frontend `.env.local`:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```
