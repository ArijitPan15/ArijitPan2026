-- Task: Find open issues bearing either help or urgent, without duplicates
-- Columns: ["issue"]
-- Order: any
-- Sample: [[3],[8]]
-- Extended: [[3],[8],[10]]

SELECT DISTINCT issue
FROM tags
JOIN issues ON issues.id = issue
WHERE closed IS NULL
  AND label IN ('urgent', 'help');
