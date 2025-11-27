-- Concierge MVP - Initial Schema
-- Run against PostgreSQL 14+

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- Venues (hotels, gyms, restaurants)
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

-- Locations within a venue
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

-- Users (staff and admins only, guests are anonymous)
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

-- Issues reported by guests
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

-- Issue history for audit trail
CREATE TABLE issue_history (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    issue_id UUID NOT NULL REFERENCES issues(id) ON DELETE CASCADE,
    action VARCHAR(50) NOT NULL CHECK (action IN ('created', 'report_added', 'acknowledged', 'in_progress', 'resolved', 'reopened')),
    actor_type VARCHAR(20) CHECK (actor_type IN ('guest', 'staff', 'system')),
    actor_id UUID REFERENCES users(id),
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Notifications log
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

-- Indexes for performance
CREATE INDEX idx_locations_qr_code ON locations(qr_code_id) WHERE is_active = TRUE;
CREATE INDEX idx_locations_venue ON locations(venue_id);
CREATE INDEX idx_issues_venue_status ON issues(venue_id, status);
CREATE INDEX idx_issues_location_status_time ON issues(location_id, status, first_reported_at DESC);
CREATE INDEX idx_issues_open_recent ON issues(venue_id, first_reported_at DESC) WHERE status = 'open';
CREATE INDEX idx_issue_history_issue ON issue_history(issue_id);
CREATE INDEX idx_users_venue ON users(venue_id) WHERE is_active = TRUE;
CREATE INDEX idx_notifications_issue ON notifications(issue_id);

-- Updated_at trigger function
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
