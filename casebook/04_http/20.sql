-- Task: Compute the nearest-rank 95th percentile of response time
-- Columns: ["p95"]
-- Order: any
-- Sample: [[700]]
-- Extended: [[700]]

WITH ranked AS (
    SELECT ms, cume_dist() OVER (ORDER BY ms) AS p
    FROM requests
)
SELECT min(ms) AS p95
FROM ranked
WHERE p >= 0.95;
