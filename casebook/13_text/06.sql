-- Task: Show duplicate normalized names using trimmed lower case
-- Columns: ["label","copies"]
-- Order: any
-- Sample: [["ria das",2]]
-- Extended: [["jay li",2],["ria das",2]]

SELECT lower(trim(name)) AS label, count(*) AS copies
FROM contacts
GROUP BY label
HAVING count(*) > 1;
