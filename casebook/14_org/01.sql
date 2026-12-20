-- Task: Show the top-level employee
-- Columns: ["name"]
-- Order: any
-- Sample: [["Maya"]]
-- Extended: [["Maya"]]

SELECT name
FROM staff
WHERE boss IS NULL;
