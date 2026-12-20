-- Task: List expired price rows and the number of days each was active
-- Columns: ["id","days"]
-- Order: any
-- Sample: [[1,3],[3,3],[2,4],[5,2],[4,4]]
-- Extended: [[1,3],[3,3],[6,3],[2,4],[5,2],[7,4],[4,4]]

WITH periods AS (
    SELECT id, lead(since) OVER (PARTITION BY sku ORDER BY since)-since AS days
    FROM prices
)
SELECT id, days
FROM periods
WHERE days IS NOT NULL;
