-- Task: List paths below the books collection
-- Columns: ["path"]
-- Order: any
-- Sample: [["/books/4"]]
-- Extended: [["/books/4"]]

SELECT DISTINCT path
FROM requests
WHERE path LIKE '/books/%';
