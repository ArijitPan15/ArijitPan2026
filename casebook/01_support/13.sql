-- Task: List high priority tickets with a reply later than ten minutes
-- Columns: ["id","overdue"]
-- Order: any
-- Sample: [[3,8]]
-- Extended: [[3,8],[9,4]]

SELECT id, reply - opened - 10 AS overdue
FROM tickets
WHERE priority = 'high' AND reply - opened > 10;
