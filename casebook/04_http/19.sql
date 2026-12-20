-- Task: Find the median latency, averaging the two middle values for even counts
-- Columns: ["median"]
-- Order: any
-- Sample: [[90.0]]
-- Extended: [[100.0]]

WITH ranked AS (
    SELECT ms, row_number() OVER (ORDER BY ms) AS rn, count(*) OVER () AS n
    FROM requests
)
SELECT avg(ms) AS median
FROM ranked
WHERE rn BETWEEN (n + 1) / 2 AND (n + 2) / 2;
