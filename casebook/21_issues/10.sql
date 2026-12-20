-- Task: Find components with at least one open and one closed bug
-- Columns: ["component"]
-- Order: any
-- Sample: [["api"]]
-- Extended: [["api"]]

SELECT component
FROM issues
JOIN tags ON issue = issues.id
WHERE label = 'bug'
GROUP BY component
HAVING count(closed) > 0 AND count(closed) < count(*);
