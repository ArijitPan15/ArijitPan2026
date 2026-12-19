-- Use two CTEs to avoid multiplying order and event counts.
-- Expected: [["Ada",3,3],["Ben",2,1],["Chitra",2,1],["Dev",0,0],["Esha",0,0]]

WITH o AS (SELECT customer_id,COUNT(*) n FROM orders GROUP BY customer_id), e AS (SELECT customer_id,COUNT(*) n FROM events GROUP BY customer_id) SELECT c.name,COALESCE(o.n,0),COALESCE(e.n,0) FROM customers c LEFT JOIN o ON o.customer_id=c.id LEFT JOIN e ON e.customer_id=c.id ORDER BY c.id;
