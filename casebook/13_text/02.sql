-- Task: Identify names changed by trimming
-- Columns: ["id"]
-- Order: any
-- Sample: [[1],[2]]
-- Extended: [[1],[2],[7]]

SELECT id
FROM contacts
WHERE trim(name) <> name;
