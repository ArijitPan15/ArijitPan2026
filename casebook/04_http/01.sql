-- Task: Return IDs of server errors
-- Columns: ["id"]
-- Order: any
-- Sample: [[4],[7]]
-- Extended: [[4],[7],[11]]

SELECT id
FROM requests
WHERE status BETWEEN 500 AND 599;
