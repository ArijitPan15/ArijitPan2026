-- Find a customer's largest order including ties.
-- Expected: [[1],[3],[6],[7]]

SELECT o.id FROM orders o WHERE o.amount=(SELECT MAX(x.amount) FROM orders x WHERE x.customer_id=o.customer_id) ORDER BY o.id;
