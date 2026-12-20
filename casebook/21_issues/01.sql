-- Task: List all labels alphabetically
-- Columns: ["label"]
-- Order: required
-- Sample: [["bug"],["docs"],["help"],["regression"],["urgent"],["ux"]]
-- Extended: [["bug"],["docs"],["help"],["regression"],["urgent"],["ux"]]

SELECT DISTINCT label
FROM tags
ORDER BY label;
