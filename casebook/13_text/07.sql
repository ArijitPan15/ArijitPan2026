-- Task: Find duplicate handles ignoring case and nulls
-- Columns: ["normalized"]
-- Order: any
-- Sample: [["rdas@example.org"]]
-- Extended: [["rdas@example.org"]]

SELECT lower(handle) AS normalized
FROM contacts
WHERE handle IS NOT NULL
GROUP BY normalized
HAVING count(*) > 1;
