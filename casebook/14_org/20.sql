-- Task: Show the management chain above Lila from nearest to farthest
-- Columns: ["id"]
-- Order: required
-- Sample: [[4],[2],[1]]
-- Extended: [[4],[2],[1]]

WITH RECURSIVE chain(id, boss, n) AS (
    SELECT id, boss, 0
    FROM staff
    WHERE name = 'Lila'
    UNION ALL SELECT s.id, s.boss, n + 1
    FROM staff s
    JOIN chain c ON s.id = c.boss
)
SELECT id
FROM chain
WHERE n > 0
ORDER BY n;
