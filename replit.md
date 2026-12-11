# OPERIX

A professional business management web app — manage employees, clients, and sales with a modern admin dashboard.

## Run & Operate

- OPERIX (Flask): runs automatically via the `artifacts/operix: OPERIX` workflow on port 8000
- `pip install Flask Werkzeug` — install Python dependencies manually if needed

## Stack

- **Backend**: Python Flask 3.0, SQLite (via `artifacts/operix/database.db`)
- **Auth**: Werkzeug password hashing, Flask sessions
- **Frontend**: Jinja2 templates, Chart.js, vanilla JS, custom CSS
- **Design**: Navy (#0d1b2a) / White / Red (#e63946) theme

## Where things live

- `artifacts/operix/app.py` — all Flask routes and DB logic
- `artifacts/operix/templates/` — Jinja2 HTML templates
- `artifacts/operix/static/css/style.css` — all styles
- `artifacts/operix/static/js/main.js` — Chart.js, sidebar toggle, confirm dialogs
- `artifacts/operix/database.db` — SQLite database (auto-created on first run)

## Architecture decisions

- Single-file Flask app (`app.py`) for simplicity — all routes in one place
- SQLite with WAL mode and foreign keys enabled
- Per-user data isolation: every table has a `user_id` FK so users only see their own records
- DB initialized via `init_db()` on startup (idempotent `CREATE TABLE IF NOT EXISTS`)
- Chart.js loaded from CDN; chart data served via `/api/chart-data` JSON endpoint

## Product

- **Auth**: Sign up, log in, log out with hashed passwords and session management
- **Dashboard**: Stats cards (employees, clients, sales, revenue) + revenue bar chart + top-clients doughnut + recent sales table
- **Employees**: CRUD with search/filter by name, position, department
- **Clients**: CRUD with search by name, email, phone
- **Sales**: CRUD with monthly filter chips, search, and a monthly summary report table

## User preferences

_Populate as you build — explicit user instructions worth remembering across sessions._

## Gotchas

- Workflows run from `/home/runner/workspace`; the artifact.toml uses absolute paths for the run command
- `database.db` lives next to `app.py` — path resolved with `os.path.dirname(__file__)`
- Flask dependencies must be installed before the workflow starts; they're installed at workflow boot

## Pointers

- See the `pnpm-workspace` skill for the Node.js workspace structure (api-server, canvas sandbox)
