-- Count customer orders while retaining customers with no orders.
-- Expected: [["Ada",3],["Ben",2],["Chitra",2],["Dev",0],["Esha",0]]

SELECT c.name,COUNT(o.id) FROM customers c LEFT JOIN orders o ON o.customer_id=c.id GROUP BY c.id,c.name ORDER BY c.id;
