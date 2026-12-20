-- Task: List applications submitted in the first three days
-- Columns: ["id"]
-- Order: any
-- Sample: [[1],[2],[3],[4]]
-- Extended: [[1],[2],[3],[4]]

SELECT id
FROM applications
WHERE applied <= 3;
