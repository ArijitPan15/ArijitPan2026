-- Task: Find requests that transferred no response body
-- Columns: ["id","status"]
-- Order: any
-- Sample: [[3,304]]
-- Extended: [[3,304]]

SELECT id, status
FROM requests
WHERE bytes = 0;
