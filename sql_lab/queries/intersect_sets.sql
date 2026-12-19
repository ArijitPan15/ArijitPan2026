-- Find customers with both paid and pending orders.
-- Expected: [[2]]

SELECT customer_id FROM orders WHERE status='paid' INTERSECT SELECT customer_id FROM orders WHERE status='pending' ORDER BY customer_id;
