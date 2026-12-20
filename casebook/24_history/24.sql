-- Task: Expand X into a daily price list for days 1 to 10 in order
-- Columns: ["d","price"]
-- Order: required
-- Sample: [[1,50],[2,50],[3,50],[4,55],[5,55],[6,55],[7,45],[8,45],[9,45],[10,45]]
-- Extended: [[1,50],[2,50],[3,50],[4,55],[5,55],[6,55],[7,45],[8,45],[9,45],[10,60]]

WITH RECURSIVE days(d) AS (
    SELECT 1
    UNION ALL SELECT d + 1
    FROM days
    WHERE d < 10
)
SELECT d, (
    SELECT price
    FROM prices
    WHERE sku = 'X' AND since <= d ORDER BY since DESC
    LIMIT 1
) AS price
FROM days
ORDER BY d;
