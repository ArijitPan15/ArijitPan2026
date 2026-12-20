-- Task: Count tickets without a first reply
-- Columns: ["waiting"]
-- Order: any
-- Sample: [[2]]
-- Extended: [[3]]

SELECT count(*) AS waiting
FROM tickets
WHERE reply IS NULL;
