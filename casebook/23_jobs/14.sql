-- Task: Compute each worker's failed percentage among ended jobs to one decimal
-- Columns: ["worker","pct"]
-- Order: any
-- Sample: [["W1",66.7],["W2",0.0]]
-- Extended: [["W1",66.7],["W2",0.0],["W3",50.0]]

SELECT worker, round(100.0 * avg(state = 'failed'), 1) AS pct
FROM jobs
WHERE ended IS NOT NULL
GROUP BY worker;
