-- Task: Report monthly active accounts for months 1 to 8 in order
-- Columns: ["m","active"]
-- Order: required
-- Sample: [[1,2],[2,3],[3,2],[4,2],[5,3],[6,5],[7,3],[8,3]]
-- Extended: [[1,2],[2,3],[3,3],[4,3],[5,4],[6,6],[7,3],[8,5]]

WITH RECURSIVE months(m) AS (
    SELECT 1
    UNION ALL SELECT m + 1
    FROM months
    WHERE m < 8
)
SELECT m, count(DISTINCT account) AS active
FROM months
LEFT JOIN subs ON start <= m AND coalesce(finish, 9) > m
GROUP BY m
ORDER BY m;
