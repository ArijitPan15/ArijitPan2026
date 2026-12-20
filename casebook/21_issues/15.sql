-- Task: Find the earliest closed issue tagged urgent, breaking ties by ID
-- Columns: ["id"]
-- Order: required
-- Sample: [[1]]
-- Extended: [[1]]

SELECT issues.id
FROM issues
JOIN tags ON issue = issues.id
WHERE label = 'urgent' AND closed IS NOT NULL
ORDER BY closed, issues.id
LIMIT 1;
