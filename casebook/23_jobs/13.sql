-- Task: Find the worker with most successful attempts, including ties
-- Columns: ["worker"]
-- Order: any
-- Sample: [["W2"]]
-- Extended: [["W2"]]

WITH totals AS (
    SELECT worker, count(*) AS n
    FROM jobs
    WHERE state = 'done'
    GROUP BY worker
)
SELECT worker
FROM totals
WHERE n = (
    SELECT max(n)
    FROM totals
);
