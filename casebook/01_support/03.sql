-- Task: Find tickets answered in five minutes or less
-- Columns: ["id"]
-- Order: any
-- Sample: [[6]]
-- Extended: [[6]]

SELECT id
FROM tickets
WHERE reply - opened <= 5;
