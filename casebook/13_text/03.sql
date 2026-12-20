-- Task: Find handles missing from the directory
-- Columns: ["id"]
-- Order: any
-- Sample: [[4]]
-- Extended: [[4],[9]]

SELECT id
FROM contacts
WHERE handle IS NULL;
