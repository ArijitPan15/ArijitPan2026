-- Summarize paid orders in a CTE before joining customers.
-- Expected: [["Ada",260],["Chitra",200],["Ben",80]]

WITH paid AS (SELECT customer_id,SUM(amount) AS total FROM orders WHERE status='paid' GROUP BY customer_id) SELECT c.name,paid.total FROM paid JOIN customers c ON c.id=paid.customer_id ORDER BY paid.total DESC;
