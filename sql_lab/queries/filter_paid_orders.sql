-- Find paid orders worth at least 100.
-- Expected: [[1],[6],[7]]

SELECT id FROM orders WHERE status = 'paid' AND amount >= 100 ORDER BY id;
