-- Task: Find labels shared by issues 1 and 3
-- Columns: ["label"]
-- Order: any
-- Sample: [["bug"],["urgent"]]
-- Extended: [["bug"],["urgent"]]

SELECT label
FROM tags
WHERE issue IN (1, 3)
GROUP BY label
HAVING count(DISTINCT issue) = 2;
