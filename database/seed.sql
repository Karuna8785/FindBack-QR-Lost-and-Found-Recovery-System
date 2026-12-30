-- FindBack Seed Data (Demo Owners, Finders, Admin, Items, Reports & Messages)
USE findback_db;

INSERT INTO users (full_name, email, phone_masked, password_hash, role, campus_or_city) VALUES
('Aarav Sharma', 'aarav.owner@findback.io', '+91-XXXXXX4821', 'pbkdf2_sha256$demo$hash1', 'owner', 'North Campus'),
('Maya Patel', 'maya.finder@findback.io', '+91-XXXXXX9104', 'pbkdf2_sha256$demo$hash2', 'finder', 'Central Library'),
('FindBack Admin', 'admin@findback.io', '+91-XXXXXX0001', 'pbkdf2_sha256$demo$hash3', 'admin', 'HQ Operations');

INSERT INTO items (owner_id, qr_token, name, category, brand_or_model, color, description, secret_identifier, last_known_location, status, qr_scan_count) VALUES
(1, 'FB-9A4C-2026', 'Student Laptop Backpack', 'bag', 'Wildcraft Terra 30L', 'Matte Black', 'Backpack with gold keychain zipper pull', 'Inside pocket has blue physics notebook', 'Engineering Block B', 'lost', 3),
(1, 'FB-3K7M-2026', 'Car & Hostel Keyring', 'keys', 'Honda Smart Key + Brass Tag', 'Silver & Gold', 'Set of 3 keys with engraved QR tag', 'Tag back engraved with 1998', 'Parking Lot C', 'protected', 0),
(1, 'FB-8P2X-2026', 'University Student ID Card', 'id_card', 'Smart RFID Badge', 'Silver', 'Lanyard with orange FindBack tag', 'Student ID ends in 4419', 'Central Cafeteria', 'found', 2);

INSERT INTO lost_found_reports (item_id, reporter_id, report_type, title, category, location, zone, incident_date, description, status) VALUES
(1, 1, 'lost', 'Lost Black Wildcraft Backpack near Engineering Block B', 'bag', 'Engineering Block B', 'North Campus', '2026-12-20', 'Left near 2nd floor seminar hall around 4 PM.', 'open'),
(3, 2, 'found', 'Found Student ID Card with Orange Lanyard', 'id_card', 'Central Cafeteria', 'Main Quad', '2026-12-22', 'Found on table 4, handed to cafeteria desk.', 'matched');

INSERT INTO anonymous_messages (item_id, report_id, sender_role, sender_alias, recipient_alias, message_text, location_hint, is_redacted) VALUES
(1, 1, 'finder', 'Finder-7X9A', 'Owner-A4C2', 'Hi! I scanned the QR tag on your black backpack near Block B. It is safe with the library security desk.', 'Central Library Security Desk', FALSE),
(1, 1, 'owner', 'Owner-A4C2', 'Finder-7X9A', 'Thank you so much! I will verify the secret notebook detail and pick it up shortly.', 'Central Library Security Desk', FALSE);
