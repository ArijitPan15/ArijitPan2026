-- Task: Find employees with no direct reports
-- Columns: ["name"]
-- Order: any
-- Sample: [["Ian"],["Ben"],["Lila"],["Rae"]]
-- Extended: [["Ian"],["Ben"],["Lila"],["Sid"],["Sia"],["Jon"]]

SELECT name
FROM staff s
WHERE NOT EXISTS (
    SELECT 1
    FROM staff
    WHERE boss = s.id
);
