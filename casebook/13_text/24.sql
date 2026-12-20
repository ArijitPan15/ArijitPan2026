-- Task: Find case-insensitive names containing Jay anywhere
-- Columns: ["id"]
-- Order: any
-- Sample: [[3],[6]]
-- Extended: [[3],[6],[9]]

SELECT id
FROM contacts
WHERE instr(lower(name), 'jay') > 0;
