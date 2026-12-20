-- Task: Find display names starting with an uppercase J using case-sensitive matching
-- Columns: ["id"]
-- Order: any
-- Sample: [[3]]
-- Extended: [[3],[8],[9]]

SELECT id
FROM contacts
WHERE trim(name) GLOB 'J*';
