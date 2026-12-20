-- Task: Find handles containing a plus tag
-- Columns: ["id"]
-- Order: any
-- Sample: [[5]]
-- Extended: [[5]]

SELECT id
FROM contacts
WHERE instr(handle, '+') > 0;
