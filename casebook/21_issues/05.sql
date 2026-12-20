-- Task: Show issues tagged bug but not regression
-- Columns: ["issue"]
-- Order: any
-- Sample: [[1],[2]]
-- Extended: [[1],[2],[10]]

SELECT issue
FROM tags
WHERE label = 'bug'
EXCEPT
SELECT issue
FROM tags
WHERE label = 'regression';
