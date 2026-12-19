-- Filter a small allowlist of status values.
-- Expected: [[3],[5]]

SELECT id FROM orders WHERE status IN ('pending', 'refunded') ORDER BY id;
