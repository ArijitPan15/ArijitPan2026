-- Task: Compute the age of each open ticket at minute 90, oldest first
-- Columns: ["id","age"]
-- Order: required
-- Sample: [[3,78],[4,75],[5,70],[8,49]]
-- Extended: [[3,78],[4,75],[5,70],[8,49],[10,34],[11,28]]

SELECT id, 90 - opened AS age
FROM tickets
WHERE finish IS NULL
ORDER BY age DESC;
