-- Task: List managers who also report to someone
-- Columns: ["name"]
-- Order: any
-- Sample: [["Kai"],["Paz"],["Mia"]]
-- Extended: [["Kai"],["Paz"],["Mia"],["Rae"]]

SELECT name
FROM staff
WHERE boss IS NOT NULL AND id IN (
    SELECT boss
    FROM staff
);
