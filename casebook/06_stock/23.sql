-- Task: Generate all days from first through last posting, with zero-filled net movements
-- Columns: ["d","net"]
-- Order: required
-- Sample: [[1,56],[2,-12],[3,0],[4,-25],[5,2],[6,15]]
-- Extended: [[1,56],[2,-12],[3,0],[4,-25],[5,2],[6,15],[7,12],[8,-25]]

WITH RECURSIVE days(d) AS (
    SELECT min(day)
    FROM moves
    UNION ALL SELECT d + 1
    FROM days
    WHERE d < (
        SELECT max(day)
        FROM moves
    )
)
SELECT d, coalesce(sum(units), 0) AS net
FROM days
LEFT JOIN moves ON day = d
GROUP BY d
ORDER BY d;
