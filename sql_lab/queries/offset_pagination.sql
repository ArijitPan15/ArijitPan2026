-- Fetch the second three-row page with a stable order.
-- Expected: [[4],[5],[6]]

SELECT id FROM orders ORDER BY id LIMIT 3 OFFSET 3;
