-- Select orders in the half-open January date range.
-- Expected: [[1],[2],[3]]

SELECT id FROM orders WHERE placed >= '2026-01-01' AND placed < '2026-02-01' ORDER BY id;
