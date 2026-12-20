-- Task: List all direct and indirect reports of Kai excluding Kai
-- Columns: ["id"]
-- Order: any
-- Sample: [[4],[5],[7]]
-- Extended: [[4],[5],[7],[11]]

WITH RECURSIVE reports(id) AS (
    SELECT id
    FROM staff
    WHERE boss = 2
    UNION ALL SELECT s.id
    FROM staff s
    JOIN reports r ON s.boss = r.id
)
SELECT id
FROM reports;
