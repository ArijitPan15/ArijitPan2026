-- Task: Find attempts within five points below passing
-- Columns: ["id","shortfall"]
-- Order: any
-- Sample: [[5,5],[9,2]]
-- Extended: [[5,5],[9,2]]

SELECT id, 60 - points AS shortfall
FROM attempts
WHERE points BETWEEN 55
  AND 59;
