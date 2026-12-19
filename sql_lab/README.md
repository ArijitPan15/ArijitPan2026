# SQL practice lab

AI-assisted SQLite exercises for backend interview preparation. The sample records are fictional. Fifty independent queries cover filtering, grouping, joins, subqueries, CTEs, set operations, and window functions.

## Verify all queries

From the repository root, run:

```bash
python sql_lab/check_queries.py
```

The checker creates a new in-memory database for each lesson and compares its ordered results with the expected JSON values in the file. See `schema.sql` for the shared tables.
