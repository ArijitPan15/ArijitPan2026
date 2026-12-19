-- Find customers whose paid order value passes 150.
-- Expected: [[1,260],[3,200]]

SELECT customer_id, SUM(amount) FROM orders WHERE status='paid' GROUP BY customer_id HAVING SUM(amount)>150 ORDER BY customer_id;
