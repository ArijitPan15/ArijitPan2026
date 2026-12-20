-- Task: List the break in nights between each room's consecutive confirmed stays
-- Columns: ["room","gap"]
-- Order: any
-- Sample: [[1,0],[3,2]]
-- Extended: [[1,0],[3,2]]

WITH spans AS (
    SELECT room, arrival - lag(departure) OVER (PARTITION BY room ORDER BY arrival) AS gap
    FROM stays
    WHERE cancelled = 0
)
SELECT room, gap
FROM spans
WHERE gap IS NOT NULL;
