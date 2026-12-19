-- Count customers with at least one paid order.
-- Expected: [[3]]

SELECT COUNT(DISTINCT customer_id) FROM orders WHERE status='paid';
