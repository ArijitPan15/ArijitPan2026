-- Find customers with at least one pending order.
-- Expected: [["Ben"]]

SELECT c.name FROM customers c WHERE EXISTS (SELECT 1 FROM orders o WHERE o.customer_id=c.id AND o.status='pending') ORDER BY c.id;
