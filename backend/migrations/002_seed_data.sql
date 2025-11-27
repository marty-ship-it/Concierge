-- Seed data for development/testing

-- Demo venue
INSERT INTO venues (id, name, type, address, slack_webhook_url) VALUES
    ('550e8400-e29b-41d4-a716-446655440000', 'Hilton Downtown', 'hotel', '123 Main St, New York, NY 10001', NULL);

-- Demo locations
INSERT INTO locations (venue_id, name, sub_location, location_type, qr_code_id, quick_options) VALUES
    ('550e8400-e29b-41d4-a716-446655440000', 'Men''s Bathroom', 'Floor 1', 'bathroom', 'HTN-MB-F1', NULL),
    ('550e8400-e29b-41d4-a716-446655440000', 'Men''s Bathroom - Cubicle 1', 'Floor 1', 'bathroom', 'HTN-MB-F1-C1', NULL),
    ('550e8400-e29b-41d4-a716-446655440000', 'Men''s Bathroom - Cubicle 2', 'Floor 1', 'bathroom', 'HTN-MB-F1-C2', NULL),
    ('550e8400-e29b-41d4-a716-446655440000', 'Men''s Bathroom - Cubicle 3', 'Floor 1', 'bathroom', 'HTN-MB-F1-C3', NULL),
    ('550e8400-e29b-41d4-a716-446655440000', 'Women''s Bathroom', 'Floor 1', 'bathroom', 'HTN-WB-F1', NULL),
    ('550e8400-e29b-41d4-a716-446655440000', 'Gym', 'Main Floor', 'gym_equipment', 'HTN-GYM', ARRAY['Equipment broken', 'Cleaning required', 'Safety concern', 'Something else']),
    ('550e8400-e29b-41d4-a716-446655440000', 'Gym - Treadmill #1', 'Main Floor', 'gym_equipment', 'HTN-GYM-T1', ARRAY['Equipment broken', 'Cleaning required', 'Safety concern', 'Something else']),
    ('550e8400-e29b-41d4-a716-446655440000', 'Gym - Treadmill #2', 'Main Floor', 'gym_equipment', 'HTN-GYM-T2', ARRAY['Equipment broken', 'Cleaning required', 'Safety concern', 'Something else']),
    ('550e8400-e29b-41d4-a716-446655440000', 'Gym - Treadmill #3', 'Main Floor', 'gym_equipment', 'HTN-GYM-T3', ARRAY['Equipment broken', 'Cleaning required', 'Safety concern', 'Something else']),
    ('550e8400-e29b-41d4-a716-446655440000', 'Gym - Treadmill #4', 'Main Floor', 'gym_equipment', 'HTN-GYM-T4', ARRAY['Equipment broken', 'Cleaning required', 'Safety concern', 'Something else']),
    ('550e8400-e29b-41d4-a716-446655440000', 'Lobby', NULL, 'lobby', 'HTN-LOBBY', ARRAY['Cleaning required', 'Something broken', 'Temperature issue', 'Something else']),
    ('550e8400-e29b-41d4-a716-446655440000', 'Room 101', 'Floor 1', 'hotel_room', 'HTN-RM-101', ARRAY['Something broken', 'Cleaning required', 'Missing amenity', 'Something else']),
    ('550e8400-e29b-41d4-a716-446655440000', 'Room 102', 'Floor 1', 'hotel_room', 'HTN-RM-102', ARRAY['Something broken', 'Cleaning required', 'Missing amenity', 'Something else']);

-- Demo users (password is 'password123' hashed with bcrypt)
INSERT INTO users (venue_id, email, password_hash, name, role) VALUES
    ('550e8400-e29b-41d4-a716-446655440000', 'admin@demo.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X.G6E3Ej5i6v5Xiy', 'Admin User', 'admin'),
    ('550e8400-e29b-41d4-a716-446655440000', 'staff@demo.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X.G6E3Ej5i6v5Xiy', 'John Smith', 'staff');
