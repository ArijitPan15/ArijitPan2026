-- Combine paid orders with customer names.
-- Expected: [[1,"Ada"],[2,"Ada"],[4,"Ben"],[6,"Chitra"],[7,"Ada"]]

SELECT o.id,c.name FROM orders AS o INNER JOIN customers AS c ON c.id=o.customer_id WHERE o.status='paid' ORDER BY o.id;
