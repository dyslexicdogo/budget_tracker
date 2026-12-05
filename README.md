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

## Deploy/update on an Ubuntu VM (systemd)

Example setup (Oracle VM):

- App folder: `/home/ubuntu/budget_tracker`
- Virtualenv: `.venv`
- Service: `budget.service`
- Port: `127.0.0.1:8000`
- Cloudflare Tunnel service: `cloudflared` (forwards to `127.0.0.1:8000`)

### Update code

```bash
cd ~/budget_tracker
git status
git remote -v
# if the repo was renamed:
# git remote set-url origin git@github.com:dyslexicdogo/budget_tracker.git

git fetch origin
git checkout main
git pull --ff-only origin main
```

`budget.db` and `.env` are gitignored, so pulling will not overwrite them.

### Refresh the virtualenv after updates or folder rename

```bash
cd ~/budget_tracker
rm -rf .venv
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Check `.env`

Make sure `DATABASE_URL` points to the current folder. With `WorkingDirectory` set in systemd, this is fine:

```env
DATABASE_URL=./budget.db
```

Or use an absolute path:

```env
DATABASE_URL=/home/ubuntu/budget_tracker/budget.db
```

Also confirm `APP_USERNAME`, `APP_PASSWORD_HASH`, and `JWT_SECRET` are set.

### systemd service

Service file: `/etc/systemd/system/budget.service`

```ini
[Unit]
Description=Budget Tracker FastAPI
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/budget_tracker
ExecStart=/home/ubuntu/budget_tracker/.venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8000
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
```

If you rename the app folder or change the venv name, update `WorkingDirectory` and `ExecStart` to match, then reload systemd:

```bash
sudo systemctl daemon-reload
```

### Restart and verify

```bash
sudo systemctl stop budget.service
# if an old uvicorn process is still running from a previous folder:
# ps aux | grep uvicorn
# sudo kill <pid>

sudo systemctl restart budget.service
sudo systemctl status budget.service
curl -I http://127.0.0.1:8000/login
```

Logs:

```bash
sudo journalctl -u budget.service -n 100 --no-pager
```

Cloudflare Tunnel does not need a restart when you rename the app folder, because it forwards to `127.0.0.1:8000`. Restart it only if its own config changed:

```bash
sudo systemctl status cloudflared
sudo systemctl restart cloudflared
```
