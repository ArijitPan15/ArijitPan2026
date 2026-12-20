-- Task: Generate a count of occupied rooms for each night from 1 to 10 in order
-- Columns: ["d","occupied"]
-- Order: required
-- Sample: [[1,1],[2,1],[3,2],[4,2],[5,3],[6,2],[7,1],[8,2],[9,1],[10,0]]
-- Extended: [[1,1],[2,1],[3,2],[4,3],[5,3],[6,3],[7,2],[8,3],[9,1],[10,0]]

WITH RECURSIVE n(d) AS (
    SELECT 1
    UNION ALL SELECT d + 1
    FROM n
    WHERE d < 10
)
SELECT d, count(room) AS occupied
FROM n
LEFT JOIN stays ON arrival <= d
  AND departure > d
  AND cancelled = 0
GROUP BY d
ORDER BY d;
