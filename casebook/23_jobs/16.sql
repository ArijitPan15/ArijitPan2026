-- Task: Calculate time spent running by worker up to second 45
-- Columns: ["worker","busy"]
-- Order: any
-- Sample: [["W1",36],["W2",32]]
-- Extended: [["W1",36],["W2",32],["W3",7]]

SELECT worker, sum(coalesce(ended, 45)-started) AS busy
FROM jobs
WHERE worker IS NOT NULL
GROUP BY worker;
