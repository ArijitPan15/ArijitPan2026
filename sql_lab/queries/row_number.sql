-- Number each customer's orders from newest to oldest.
-- Expected: [[1,3],[2,2],[3,2],[4,1],[5,2],[6,1],[7,1]]

SELECT id,ROW_NUMBER() OVER(PARTITION BY customer_id ORDER BY placed DESC,id DESC) FROM orders ORDER BY id;
