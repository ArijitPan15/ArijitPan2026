# JSON API guide

Base URL: `http://127.0.0.1:8000/api/`. JSON mutation requests use `Content-Type: application/json`. A Django session cookie is required for protected endpoints. State-changing requests also require the CSRF cookie and matching `X-CSRFToken` header.

## Login

1. Call `GET /auth/csrf/`, retaining cookies. Copy the returned token.
2. Send `POST /auth/login/` with JSON `{"username":"your-user","password":"your-password"}` and the token header.
3. Retain the session cookie and updated CSRF token returned after successful login.
4. Use the session for requests. On logout, send `POST /auth/logout/` with the valid CSRF header.

No sample production credential is included.

## Create ticket

```json
{"title":"Report a broken workstation","description":"Display does not turn on","priority":"high"}
```

POST to `/tickets/`. Priority is optional; accepted values are `low`, `normal`, `high`, and `urgent`. Reporter identity comes from the current session and status begins as `open`.

## Listing

GET `/tickets/?status=open&priority=high&search=workstation&order=newest&limit=20&offset=0`.

Allowed order values: newest, oldest, updated. Optional assignee filter: me or unassigned. A paginated response has count, limit, offset, next_offset and results. Limit is 1–100 and offset is nonnegative.

## Update and workflow

Use PATCH `/tickets/{id}/` with any supported fields title, description, and priority. Closed tickets cannot be edited; non-staff reporters can edit only open tickets.

Staff assign a ticket via POST `/tickets/{id}/assignment/` with `{"assignee_id":42}`; a null ID unassigns it. The target user must be active staff.

POST to `/tickets/{id}/transition/` with `{"status":"in_progress"}`. See [workflow rules](architecture.md) for allowed transitions.

## Comments and audit

POST `/tickets/{id}/comments/` with `{"body":"Additional details"}` to add a comment. GET the same route to list them. GET `/tickets/{id}/audit/` for ticket history. Audit events cannot be created or edited via the API.

## Discovery and staff directory

GET `/metadata/` returns the supported priority and status labels. GET `/tickets/{id}/actions/` returns action availability and the possible next statuses for the current account, without granting authority to perform those actions. Staff can search eligible assignees with GET `/staff/?search=agent&limit=20`.

## Status codes

| Code | Meaning |
|---|---|
| 200 | Successful read or update |
| 201 | Resource created |
| 400 | Invalid input or filter |
| 401 | Authentication required or login failed |
| 403 | CSRF or permission failure |
| 404 | Resource missing or not visible |
| 405 | Method not allowed |
| 409 | Invalid transition or closed ticket |
| 413 | Request too large |
| 415 | Unsupported media type |
| 503 | Database readiness failure |

Errors use `{"error":{"code":"invalid_field","message":"Human-readable explanation"}}`. Unhandled framework errors may use Django's standard response.
