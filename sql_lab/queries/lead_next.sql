-- Find the value of the next order by the same customer.
-- Expected: [[1,60],[2,100],[3,80],[4,null],[5,200],[6,null],[7,null]]

SELECT id,LEAD(amount) OVER(PARTITION BY customer_id ORDER BY placed,id) FROM orders ORDER BY id;
