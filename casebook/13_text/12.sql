-- Task: Return single-word display names after trimming
-- Columns: ["short_name"]
-- Order: any
-- Sample: [["Max"]]
-- Extended: [["Max"],["Jin"]]

SELECT trim(name) AS short_name
FROM contacts
WHERE instr(trim(name), ' ') = 0;
