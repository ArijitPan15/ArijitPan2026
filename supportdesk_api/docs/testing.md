# Verification guide

Run the complete suite with `python manage.py test` from the SupportDesk project directory.

The regression suite creates a temporary database and isolated test accounts. It has no external API or network dependency.

- Session authentication and CSRF behavior
- Reporter and staff ticket visibility
- Input validation and permitted fields
- Update and state transition rules
- Assignment eligibility
- Comments and audit events
- Search, filtering, ordering and pagination
- Dashboard counts
- Liveness and readiness behavior
- Database constraints
- Transaction rollback during audit write failures
- Repeatable example fixture generation
- Role-scoped metadata and active staff discovery

For JavaScript/browser client work, add integration tests that exercise the deployed application's cookie policies and CSRF behavior. Passing local tests does not certify production security or performance.
