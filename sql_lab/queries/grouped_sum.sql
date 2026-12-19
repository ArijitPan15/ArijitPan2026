-- Calculate each customer's total paid order value.
-- Expected: [[1,260],[2,80],[3,200]]

SELECT customer_id, SUM(amount) FROM orders WHERE status = 'paid' GROUP BY customer_id ORDER BY customer_id;
