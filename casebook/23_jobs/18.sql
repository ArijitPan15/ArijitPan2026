-- Task: Find the longest idle interval between successive attempts per worker
-- Columns: ["worker","idle"]
-- Order: any
-- Sample: [["W1",3],["W2",6]]
-- Extended: [["W1",3],["W2",6],["W3",2]]

WITH gaps AS (
    SELECT worker, started - lag(ended) OVER (PARTITION BY worker ORDER BY started) AS d
    FROM jobs
    WHERE worker IS NOT NULL
)
SELECT worker, max(d) AS idle
FROM gaps
GROUP BY worker
HAVING count(d) > 0;
