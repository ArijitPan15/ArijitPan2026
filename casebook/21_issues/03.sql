-- Task: Return open bugs by ID
-- Columns: ["id"]
-- Order: any
-- Sample: [[2],[3]]
-- Extended: [[2],[3],[10]]

SELECT i.id
FROM issues i
JOIN tags ON issue = i.id
WHERE closed IS NULL
  AND label = 'bug';
