-- Compare each customer's order to their previous chronological order.
-- Expected: [[1,null],[2,100],[3,null],[4,120],[5,null],[6,40],[7,60]]

SELECT id,LAG(amount) OVER(PARTITION BY customer_id ORDER BY placed,id) FROM orders ORDER BY id;
