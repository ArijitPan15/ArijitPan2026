-- Find the earliest recorded event date per customer.
-- Expected: [[1,"2026-01-01"],[2,"2026-01-02"],[3,"2026-01-03"]]

SELECT customer_id,MIN(occurred) FROM events GROUP BY customer_id ORDER BY customer_id;
