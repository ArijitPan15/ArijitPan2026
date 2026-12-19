-- Count distinct event dates for each active customer.
-- Expected: [[1,2],[2,1],[3,1]]

SELECT customer_id,COUNT(DISTINCT occurred) FROM events GROUP BY customer_id ORDER BY customer_id;
