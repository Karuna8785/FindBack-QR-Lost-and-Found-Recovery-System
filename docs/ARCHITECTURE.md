# FindBack Architecture

FindBack separates public QR scanning from private owner contact details using a three-tier architecture:

1. **React 18 Frontend**: High-contrast Gold/Black/Orange/Green/Silver UI for Owners, Finders, and Admins.
2. **FastAPI Backend**: Stateless JWT authentication, QR PNG/SVG/HTML label generation, PII-redacting anonymous relay, and ownership verification scoring.
3. **MySQL 8.0 Database**: Normalized schema for `users`, `items`, `lost_found_reports`, `anonymous_messages`, `ownership_claims`, and `recovery_audit_logs`.
