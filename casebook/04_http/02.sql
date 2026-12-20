-- Task: Show successes that created a resource
-- Columns: ["id","path"]
-- Order: any
-- Sample: [[2,"/books"]]
-- Extended: [[2,"/books"]]

SELECT id, path
FROM requests
WHERE status = 201;
