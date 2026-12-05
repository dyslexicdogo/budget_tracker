# Budget Tracker

A personal monthly budget tracking web app built with FastAPI, SQLite, and vanilla JavaScript. Designed for a single-user workflow with JWT authentication, monthly budget entry, autofill from previous months, rollover balance tracking, and a read-only historical dashboard.

## Features

* Monthly budget allocation and spending tracking
* Autofill previous month allocations
* Read-only history view with rollover balances
* JWT authentication with credentials stored in `.env`
* FastAPI + Jinja2 monolith architecture
* SQLite database with derived SQL views
* Lightweight frontend using Tailwind CDN and vanilla JS
* Ready for deployment on Render

## Tech Stack

* Backend: Python + FastAPI
* Frontend: HTML, Tailwind CSS, Vanilla JavaScript
* Database: SQLite
* Auth: JWT + bcrypt
* Deployment: Render.com + persistent disk storage

## Local setup

1. Create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Create your local env file:

```bash
cp .env.example .env
```

3. Set the username in `.env`:

```env
APP_USERNAME=yourname
```

4. Generate a password hash (this prompts without showing the password):

```bash
.venv/bin/python - <<'PY'
import bcrypt, getpass
password = getpass.getpass("New password: ")
print(bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode())
PY
```

Paste the printed hash into `APP_PASSWORD_HASH` in `.env`.

5. Generate a JWT secret and paste it into `JWT_SECRET` in `.env`:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

6. Run the app:

```bash
.venv/bin/uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/login` and sign in with the username and password you configured.

Notes:
- `.env` is gitignored. Do not commit it.
- This is a single-user app. There is no registration page; credentials come from environment variables.
- For Render, set the same variables in the service environment settings (`APP_USERNAME`, `APP_PASSWORD_HASH`, `JWT_SECRET`, `DATABASE_URL`).
