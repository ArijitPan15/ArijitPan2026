-- Task: Find issues without labels
-- Columns: ["id"]
-- Order: any
-- Sample: [[6]]
-- Extended: [[6]]

SELECT id
FROM issues
WHERE id NOT IN (
    SELECT issue
    FROM tags
);
