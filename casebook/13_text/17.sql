-- Task: Show all names ending in Li regardless of case
-- Columns: ["id"]
-- Order: any
-- Sample: [[3]]
-- Extended: [[3],[9]]

SELECT id
FROM contacts
WHERE lower(trim(name)) LIKE '%li';
