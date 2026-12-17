# SAP Training & Assessment Portal

Internal corporate training and assessment portal built around two official SAP learning paths:

1. **Track 1 — SAP Joule Learning Path** (6 modules, 22 topics)
2. **Track 2 — SAP BTP & Clean Core Learning Path** (6 modules, 44 topics from the official ENOC Track 2 CSV source of truth)

## Architecture

- **Frontend**: React 18 + Vite + Tailwind CSS (`frontend/`)
- **Backend**: Python FastAPI + SQLAlchemy 2.0 + Alembic (`backend/`)
- **Database**: PostgreSQL (Render managed PostgreSQL in production; SQLite fallback for zero-setup local development)
- **Authentication**: JWT (`python-jose`) + `bcrypt` password hashing with Role-Based Access Control (`admin`, `trainee`)

## Key Features

- **Automated CSV Curriculum Importer**: Idempotently imports Track 1 & Track 2 CSV files while preserving exact module order, topic codes, descriptions, business relevance, certifications, notes, and resource references without fabricating URLs. Supports future CSV uploads from the Admin Portal.
- **Role-Based Track Access**: Administrators assign Track 1, Track 2, or both tracks per trainee. Unassigned tracks return `403 Forbidden` at the API layer and are hidden in the trainee UI.
- **Reading-Time Estimation & Active Tracking**: Calculates estimated reading time (`word_count / 200 WPM`, or admin manual estimate when learning material is not yet published). Tracks active reading time via server-side sessions gated by page visibility and user interaction (excluding prolonged inactivity).
- **Scenario-Based Assessment Engine**: 12 scenario-based SAP questions per topic (792 total across all 66 topics) with 10 randomized questions per attempt, 10 marks each (100 total), 60% passing threshold (`PASS`/`FAIL`), server-authoritative countdown timer, auto-save, safe resume on refresh/disconnect, configurable retake policies, and permanent attempt history.
- **Activity Monitoring**: Logs confirmed browser events (`tab_switch`, `window_blur`, `copy_attempt`, `paste_attempt`, `right_click`, `print_attempt`, `fullscreen_exit`, `quiz_page_refresh`, `navigation_away`) separately from suspicious browser shortcut indicators (`screenshot_shortcut_detected`). Never auto-fails trainees and transparently notes browser OS capture limitations.
- **Admin Portal & CSV Reports**: Overview KPIs, User Management, Curriculum & Question Bank Editor, Individual Performance Profiles, Retake Approvals, Searchable Activity Logs, Admin Audit Logs, and one-click CSV exports.

## Local Development

### 1. Backend
```bash
cd backend
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
alembic upgrade head
uvicorn app.main:app --reload --port 8000
```
On first boot (`AUTO_SEED_ON_STARTUP=true`), the API creates roles, the initial admin account (`DEFAULT_ADMIN_EMAIL` / `DEFAULT_ADMIN_PASSWORD`), imports both curriculum CSVs, and seeds all 66 topic question banks.

### 2. Frontend
```bash
cd frontend
npm install
copy .env.example .env
npm run dev
```
Open `http://localhost:5173`.

### 3. Run Acceptance Tests
```bash
cd backend
.\.venv\Scripts\pytest.exe -v
```

## Deploying to Render

1. Push this repository to GitHub/GitLab.
2. In Render, choose **New + -> Blueprint** and select this repository (`render.yaml`).
3. Set the required secrets when prompted:
   - `DEFAULT_ADMIN_PASSWORD` on `sap-training-api` (strong admin password)
   - `CORS_ORIGINS` on `sap-training-api` (set to your deployed `sap-training-web` URL, e.g. `https://sap-training-web.onrender.com`)
4. Render provisions PostgreSQL (`sap-training-db`), runs `alembic upgrade head` + automatic idempotent seeding on `sap-training-api`, and deploys the SPA on `sap-training-web`.
