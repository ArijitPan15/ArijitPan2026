-- Select exactly one latest order per customer using a stable tie break.
-- Expected: [[1,7],[2,4],[3,6]]

WITH numbered AS (SELECT id,customer_id,ROW_NUMBER() OVER(PARTITION BY customer_id ORDER BY placed DESC,id DESC) AS rn FROM orders) SELECT customer_id,id FROM numbered WHERE rn=1 ORDER BY customer_id;
