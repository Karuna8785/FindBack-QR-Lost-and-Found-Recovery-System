-- FindBack – QR-Based Lost & Found Recovery System
-- MySQL 8.0 Database Schema

CREATE DATABASE IF NOT EXISTS findback_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE findback_db;

CREATE TABLE IF NOT EXISTS users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  full_name VARCHAR(120) NOT NULL,
  email VARCHAR(180) NOT NULL UNIQUE,
  phone_encrypted VARCHAR(255) NULL,
  phone_masked VARCHAR(32) NULL,
  password_hash VARCHAR(255) NOT NULL,
  role ENUM('owner', 'finder', 'admin') NOT NULL DEFAULT 'owner',
  campus_or_city VARCHAR(120) NULL,
  is_active BOOLEAN NOT NULL DEFAULT TRUE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  INDEX idx_users_role (role),
  INDEX idx_users_email (email)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS items (
  id INT AUTO_INCREMENT PRIMARY KEY,
  owner_id INT NOT NULL,
  qr_token VARCHAR(64) NOT NULL UNIQUE,
  name VARCHAR(140) NOT NULL,
  category ENUM('keys', 'bag', 'id_card', 'electronics', 'umbrella', 'luggage', 'wallet', 'other') NOT NULL DEFAULT 'other',
  brand_or_model VARCHAR(120) NULL,
  color VARCHAR(60) NULL,
  description TEXT NULL,
  secret_identifier VARCHAR(255) NOT NULL,
  last_known_location VARCHAR(180) NULL,
  status ENUM('protected', 'lost', 'found', 'verified', 'recovered') NOT NULL DEFAULT 'protected',
  qr_scan_count INT NOT NULL DEFAULT 0,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  CONSTRAINT fk_items_owner FOREIGN KEY (owner_id) REFERENCES users(id) ON DELETE CASCADE,
  INDEX idx_items_qr_token (qr_token),
  INDEX idx_items_category (category),
  INDEX idx_items_status (status)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS lost_found_reports (
  id INT AUTO_INCREMENT PRIMARY KEY,
  item_id INT NULL,
  reporter_id INT NOT NULL,
  report_type ENUM('lost', 'found') NOT NULL,
  title VARCHAR(160) NOT NULL,
  category ENUM('keys', 'bag', 'id_card', 'electronics', 'umbrella', 'luggage', 'wallet', 'other') NOT NULL DEFAULT 'other',
  location VARCHAR(180) NOT NULL,
  zone VARCHAR(100) NULL,
  incident_date DATE NOT NULL,
  description TEXT NULL,
  reward_note VARCHAR(120) NULL,
  status ENUM('open', 'matched', 'verified', 'resolved', 'closed') NOT NULL DEFAULT 'open',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  CONSTRAINT fk_reports_item FOREIGN KEY (item_id) REFERENCES items(id) ON DELETE SET NULL,
  CONSTRAINT fk_reports_reporter FOREIGN KEY (reporter_id) REFERENCES users(id) ON DELETE CASCADE,
  INDEX idx_reports_type_status (report_type, status),
  INDEX idx_reports_category (category),
  INDEX idx_reports_location (location)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS anonymous_messages (
  id INT AUTO_INCREMENT PRIMARY KEY,
  item_id INT NOT NULL,
  report_id INT NULL,
  sender_role ENUM('owner', 'finder', 'admin') NOT NULL,
  sender_alias VARCHAR(64) NOT NULL,
  recipient_alias VARCHAR(64) NOT NULL,
  message_text TEXT NOT NULL,
  location_hint VARCHAR(180) NULL,
  is_redacted BOOLEAN NOT NULL DEFAULT FALSE,
  is_read BOOLEAN NOT NULL DEFAULT FALSE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_messages_item FOREIGN KEY (item_id) REFERENCES items(id) ON DELETE CASCADE,
  CONSTRAINT fk_messages_report FOREIGN KEY (report_id) REFERENCES lost_found_reports(id) ON DELETE SET NULL,
  INDEX idx_messages_item (item_id),
  INDEX idx_messages_created (created_at)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS ownership_claims (
  id INT AUTO_INCREMENT PRIMARY KEY,
  item_id INT NOT NULL,
  claimant_id INT NOT NULL,
  challenge_question VARCHAR(255) NOT NULL,
  submitted_answer VARCHAR(255) NOT NULL,
  proof_notes TEXT NULL,
  match_score DECIMAL(5,2) NOT NULL DEFAULT 0.00,
  status ENUM('pending', 'approved', 'rejected') NOT NULL DEFAULT 'pending',
  reviewed_by INT NULL,
  reviewed_at TIMESTAMP NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_claims_item FOREIGN KEY (item_id) REFERENCES items(id) ON DELETE CASCADE,
  CONSTRAINT fk_claims_claimant FOREIGN KEY (claimant_id) REFERENCES users(id) ON DELETE CASCADE,
  CONSTRAINT fk_claims_reviewer FOREIGN KEY (reviewed_by) REFERENCES users(id) ON DELETE SET NULL,
  INDEX idx_claims_status (status)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS recovery_audit_logs (
  id INT AUTO_INCREMENT PRIMARY KEY,
  item_id INT NOT NULL,
  actor_role ENUM('owner', 'finder', 'admin', 'system') NOT NULL,
  event_type VARCHAR(64) NOT NULL,
  previous_status VARCHAR(32) NULL,
  new_status VARCHAR(32) NULL,
  details VARCHAR(255) NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_audit_item FOREIGN KEY (item_id) REFERENCES items(id) ON DELETE CASCADE,
  INDEX idx_audit_item (item_id),
  INDEX idx_audit_event (event_type)
) ENGINE=InnoDB;
