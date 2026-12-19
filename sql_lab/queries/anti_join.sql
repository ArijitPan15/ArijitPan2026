-- Find customers with no orders using a left anti-join.
-- Expected: [["Dev"],["Esha"]]

SELECT c.name FROM customers c LEFT JOIN orders o ON o.customer_id=c.id WHERE o.id IS NULL ORDER BY c.id;
