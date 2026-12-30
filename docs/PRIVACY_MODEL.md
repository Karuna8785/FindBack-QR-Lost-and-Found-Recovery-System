# Privacy-Protected QR Recovery Model

- **Zero Phone Exposure**: Owner phone numbers are masked (`XXXXXX4821`) on registration and never returned by `/api/qr/{token}/scan`.
- **Anonymous Relay Aliases**: Finders and owners communicate as `Finder-XXXX` and `Owner-XXXX`.
- **Automatic PII Redaction**: Any phone number or email typed into the relay chat is automatically replaced with `[PHONE REDACTED]` or `[EMAIL REDACTED]`.
