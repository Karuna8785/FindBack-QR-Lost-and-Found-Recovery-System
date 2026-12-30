# FindBack – QR-Based Lost & Found Recovery System

> **Privacy-Protected QR Recovery Without Exposing Personal Contact Information**

FindBack is a full-stack lost-and-found recovery platform built with **React**, **FastAPI**, **MySQL**, and a **Cryptographic QR Code & Printable Label Engine**. Item owners register personal belongings, generate unique QR codes, and print custom labels. When a finder scans a QR code, they can immediately contact the owner through an anonymous relay chat and initiate ownership verification—without ever seeing the owner's phone number or email.

---

## Key Features

- **Personal Belonging Registration**: Register keys, bags, laptops, ID cards, luggage, umbrellas, and valuables with secret verification attributes.
- **Unique QR Code & Printable Labels**: Generate cryptographic QR tokens (`FB-XXXX`) with downloadable PNG/SVG codes and printable sticker sheets.
- **Privacy-Protected Anonymous Relay**: Finders scan a QR code and message the owner through a masked relay (`Finder-XXXX` ↔ `Owner-XXXX`)—zero phone/email exposure.
- **Lost & Found Reporting + Search**: Report lost or found items and search by category, location/zone, date, and recovery status.
- **Ownership Verification Workflow**: Challenge-response verification (secret marks, serial numbers, proof notes) before marking an item recovered.
- **Recovery Status Tracking**: End-to-end audit timeline (`Protected` → `Lost` → `Found` → `Verified` → `Recovered`).
- **Lost-Item Analytics**: Real-time metrics for recovery rate, category breakdown, campus/city hotspots, and response times.
- **Role-Based Access Control (RBAC)**: Dedicated workflows for **Item Owner**, **Finder**, and **Admin**.

---

## Theme & Design System

FindBack uses a high-contrast luxury-utility palette:
- **Black** (`#0A0A0C`) — Primary canvas & dark surfaces
- **Gold** (`#D4AF37`) — Primary brand accents, QR frames, verified badges
- **Orange** (`#FF6B1A`) — Lost alerts & urgent action CTAs
- **Green** (`#10B981`) — Found & recovered status indicators
- **Silver** (`#C0C5CE`) — Secondary typography, metallic borders, & metadata

---

## Tech Stack

| Layer | Technology |
| --- | --- |
| **Frontend** | React 18, Vite, React Router, Custom CSS Design Tokens |
| **Backend** | Python 3.11+, FastAPI, SQLAlchemy 2.0, Pydantic v2, PyJWT |
| **Database** | MySQL 8.0 (with SQLite fallback for local/CI testing) |
| **QR Engine** | `qrcode[pil]`, SVG/PNG renderer, Printable Sticker Sheet Generator |
| **Testing** | `pytest` (Backend), `vitest` (Frontend) |
| **CI/CD** | GitHub Actions (`ci.yml`, `pr-quality.yml`) |

---

## Project Structure

```text
FindBack-QR-Lost-and-Found-Recovery-System/
├── .github/workflows/       # CI/CD pipelines (pytest, vitest, lint, build)
├── backend/
│   ├── app/
│   │   ├── models/          # SQLAlchemy ORM models (User, Item, Report, Message, Claim, Audit)
│   │   ├── schemas/         # Pydantic v2 request/response schemas
│   │   ├── services/        # Business logic (QR, Privacy Relay, Verification, Analytics)
│   │   ├── routers/         # FastAPI REST endpoints
│   │   ├── config.py        # Environment & MySQL configuration
│   │   ├── database.py      # Database engine & session management
│   │   └── main.py          # FastAPI application entrypoint
│   ├── tests/               # Comprehensive pytest suite
│   └── requirements.txt
├── database/
│   ├── schema.sql           # MySQL 8.0 DDL schema
│   └── seed.sql             # Sample seed data
├── frontend/
│   ├── src/
│   │   ├── components/      # Reusable UI components & QR label printer
│   │   ├── context/         # Auth & role state management
│   │   ├── pages/           # Owner, Finder, Scan, Search, Analytics & Admin pages
│   │   ├── services/        # API client & offline demo adapter
│   │   ├── styles/          # Gold, Black, Orange, Green, Silver CSS system
│   │   └── tests/           # Frontend component & service tests
│   └── package.json
└── README.md
```

---

## Quick Start

### 1. Database (MySQL 8.0)
```bash
mysql -u root -p < database/schema.sql
mysql -u root -p findback_db < database/seed.sql
```

### 2. Backend (FastAPI)
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
API docs available at `http://localhost:8000/docs`.

### 3. Frontend (React + Vite)
```bash
cd frontend
npm install
npm run dev
```
Open `http://localhost:5173`.

### 4. Run Tests
```bash
# Backend tests
cd backend && pytest -v

# Frontend tests
cd frontend && npm test
```

---

## User Roles & Privacy Flow

1. **Item Owner** registers an item (e.g., *Black Backpack*) and generates a unique QR label (`FB-9A4C-2026`).
2. Owner prints and attaches the QR label to their bag.
3. **Finder** scans the QR code → opens `/scan/FB-9A4C-2026` → sees item name & category (never the owner's phone/email).
4. **Finder** sends an anonymous message and location note through FindBack's encrypted relay.
5. **Owner** verifies ownership via a secret challenge question and coordinates safe return; **Admin** oversees disputes and analytics.
