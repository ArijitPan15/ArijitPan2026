-- Task: Remove the plus tag from every tagged handle
-- Columns: ["base"]
-- Order: any
-- Sample: [["dee@demo.test"]]
-- Extended: [["dee@demo.test"]]

SELECT substr(handle, 1, instr(handle, '+')-1)||substr(handle, instr(handle, '@')) AS base
FROM contacts
WHERE handle LIKE '%+%';
