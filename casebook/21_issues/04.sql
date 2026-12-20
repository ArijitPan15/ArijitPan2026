-- Task: Find issues tagged with both bug and urgent
-- Columns: ["issue"]
-- Order: any
-- Sample: [[1],[3]]
-- Extended: [[1],[3]]

SELECT issue
FROM tags
WHERE label = 'bug'
INTERSECT
SELECT issue
FROM tags
WHERE label = 'urgent';
