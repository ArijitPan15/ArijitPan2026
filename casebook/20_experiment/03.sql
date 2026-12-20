-- Task: List members with no recorded events
-- Columns: ["id"]
-- Order: any
-- Sample: [[3],[8]]
-- Extended: [[3],[8]]

SELECT id
FROM members
WHERE id NOT IN (
    SELECT member
    FROM actions
);
