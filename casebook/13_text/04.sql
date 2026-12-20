-- Task: Show trimmed names for Pune regardless of case
-- Columns: ["person"]
-- Order: any
-- Sample: [["Ria Das"],["RIA das"],["Ajay Mal"]]
-- Extended: [["Ria Das"],["RIA das"],["Ajay Mal"],["Jin"]]

SELECT trim(name) AS person
FROM contacts
WHERE city = 'pune' COLLATE NOCASE;
