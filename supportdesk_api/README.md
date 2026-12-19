# SupportDesk API

An original **AI-assisted Django backend project** for learning ticket workflows, session-based authentication, relational modeling, authorization, JSON API design, transactional audit history, and regression testing.

## Features

- Reporter and staff accounts, backed by Django's built-in user and session system.
- Ticket creation, list/filter/search/pagination, detail and validated updates.
- Staff assignment and explicit status transition rules.
- Ticket comments and read-only audit history.
- Role-scoped dashboard, liveness and database readiness endpoints.
- SQLite schema migrations, read-only admin inspection, and a demo seed command.
- Automated tests covering access control, validation, state transitions and transactions.

## Getting started

From this project's directory:

```bash
python -m venv .venv
# PowerShell: .venv\Scripts\Activate.ps1
# Bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

The admin console is available at http://127.0.0.1:8000/admin/. Sign in as the superuser, create a non-staff reporter account, and optionally create a staff account. Use Django's password management rather than storing passwords in source code. To generate fictional examples, run `python manage.py seed_demo --username <existing-user>`.

## API overview

| Method | Route | Purpose |
|---|---|---|
| GET | /api/health/ | Liveness |
| GET | /api/ready/ | Database readiness |
| GET | /api/auth/csrf/ | Establish CSRF cookie and obtain token |
| POST | /api/auth/login/ | Authenticate and establish a session |
| POST | /api/auth/logout/ | End the session |
| GET | /api/auth/me/ | Current authenticated account |
| GET / POST | /api/tickets/ | List / create tickets |
| GET / PATCH | /api/tickets/{id}/ | Retrieve / edit a ticket |
| POST | /api/tickets/{id}/assignment/ | Staff-only assignment |
| POST | /api/tickets/{id}/transition/ | Apply an allowed state transition |
| GET / POST | /api/tickets/{id}/comments/ | List / create comments |
| GET | /api/tickets/{id}/audit/ | Read audit history |
| GET | /api/dashboard/ | Role-scoped counts |
| GET | /api/metadata/ | Allowed status and priority values |
| GET | /api/tickets/{id}/actions/ | Permitted actions for this ticket |
| GET | /api/staff/ | Staff-only assignee directory |

See [API details](docs/api.md), [architecture](docs/architecture.md), and [testing](docs/testing.md).

## Test locally

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
```

## Limitations

This is a local educational project, not a production-hardened helpdesk. It does not include external identity providers, production rate limiting, email delivery, file attachments, or a complete disaster-recovery strategy. Review access controls, deployment configuration, logging, HTTPS, database concurrency and operational controls before any real deployment.
