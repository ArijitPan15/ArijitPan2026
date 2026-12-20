-- Task: Find all free seats closest to the centre within their own row
-- Columns: ["id"]
-- Order: any
-- Sample: [[3],[9]]
-- Extended: [[3],[9],[18]]

WITH ranked AS (
    SELECT id, rank() OVER (PARTITION BY aisle ORDER BY abs(pos - 3.5)) AS rn
    FROM seats
    WHERE customer IS NULL
)
SELECT id
FROM ranked
WHERE rn = 1;
