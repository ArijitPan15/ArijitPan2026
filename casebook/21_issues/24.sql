-- Task: Identify labels used on more than one component
-- Columns: ["label"]
-- Order: any
-- Sample: [["bug"]]
-- Extended: [["bug"],["docs"],["help"],["regression"],["urgent"]]

SELECT label
FROM tags
JOIN issues ON issue = issues.id
GROUP BY label
HAVING count(DISTINCT component) > 1;
