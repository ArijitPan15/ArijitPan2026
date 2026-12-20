-- Task: List components that have never had an urgent label
-- Columns: ["component"]
-- Order: any
-- Sample: [["db"],["ui"]]
-- Extended: [["docs"],["ui"]]

SELECT component
FROM issues
EXCEPT
SELECT component
FROM issues
JOIN tags ON issue = issues.id
WHERE label = 'urgent';
