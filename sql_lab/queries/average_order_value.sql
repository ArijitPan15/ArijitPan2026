-- Calculate mean paid order value.
-- Expected: [[108]]

SELECT AVG(amount) FROM orders WHERE status='paid';
