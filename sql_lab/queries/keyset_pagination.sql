-- Fetch the next three rows after an ID cursor.
-- Expected: [[4],[5],[6]]

SELECT id FROM orders WHERE id > 3 ORDER BY id LIMIT 3;
