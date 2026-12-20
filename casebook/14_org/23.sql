-- Task: Find the maximum number of reporting edges between the root and any employee
-- Columns: ["depth"]
-- Order: any
-- Sample: [[3]]
-- Extended: [[3]]

WITH RECURSIVE levels(id, d) AS (
    SELECT id, 0
    FROM staff
    WHERE boss IS NULL
    UNION ALL SELECT s.id, l.d + 1
    FROM staff s
    JOIN levels l ON s.boss = l.id
)
SELECT max(d) AS depth
FROM levels;
