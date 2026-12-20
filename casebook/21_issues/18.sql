-- Task: Return labels applied only to closed issues
-- Columns: ["label"]
-- Order: any
-- Sample: [["docs"]]
-- Extended: [["docs"]]

SELECT label
FROM tags
JOIN issues ON issue = issues.id
GROUP BY label
HAVING count(*) = count(closed);
