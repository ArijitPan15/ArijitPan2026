-- Task: List paths that saw a 5xx and a 2xx response
-- Columns: ["path"]
-- Order: any
-- Sample: [["/books"],["/users"]]
-- Extended: [["/books"],["/users"]]

SELECT path
FROM requests
WHERE status >= 500
INTERSECT
SELECT path
FROM requests
WHERE status / 100 = 2;
