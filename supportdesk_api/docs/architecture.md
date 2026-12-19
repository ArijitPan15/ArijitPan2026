# Architecture

The project separates HTTP endpoints, request validation, serialization, business services, and Django models.

Request → Django middleware (session + CSRF) → endpoint validation → service transaction → ORM / SQLite → explicit JSON serializer.

## Data model

- User: Django's built-in account entity.
- Ticket: one reporter; optional staff assignee; status, priority, detail and timestamps.
- Comment: belongs to one ticket and one author.
- AuditEvent: belongs to one ticket and optional actor; stores action and minimal structured detail.

Ticket mutations and audit-event creation are wrapped in one transaction. This lets a failed audit write roll back the associated ticket change. Comments use the same approach. The development database is SQLite; its locking behavior does not establish distributed or row-level concurrency guarantees.

## Authorization

A reporter sees their own tickets only. Staff see all tickets. All related resources are scoped through their parent ticket. Reporters can edit open tickets; staff may edit non-closed tickets. Assignment is staff-only. Audit endpoints are read-only.

## Status transitions

| Current | Staff may move to | Reporter may move to |
|---|---|---|
| open | in_progress, closed | closed |
| in_progress | open, resolved | none |
| resolved | in_progress, closed | closed |
| closed | none | none |

Transitions are explicit service operations, not arbitrary PATCH fields. Closed tickets cannot be modified or commented on. Updates keep field names in audit events instead of storing copies of descriptions.

## Design tradeoffs

The project uses Django's built-in session authentication instead of a custom token scheme. The API is same-origin by default and retains CSRF protection. This learning implementation does not provide service-level role hierarchies, multi-tenant separation, rate limiting, or production deployment automation.
