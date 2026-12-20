-- Task: Return issues with exactly one tag
-- Columns: ["issue"]
-- Order: any
-- Sample: [[4],[5],[8]]
-- Extended: [[4],[5],[8],[9]]

SELECT issue
FROM tags
GROUP BY issue
HAVING count(*) = 1;
