-- Count paid and other orders in one aggregate.
-- Expected: [[5,2]]

SELECT SUM(CASE WHEN status='paid' THEN 1 ELSE 0 END), SUM(CASE WHEN status<>'paid' THEN 1 ELSE 0 END) FROM orders;
