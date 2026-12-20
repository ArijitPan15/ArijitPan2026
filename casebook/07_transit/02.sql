-- Task: List trips boarding before 8 AM
-- Columns: ["id"]
-- Order: any
-- Sample: [[1],[2],[3],[4]]
-- Extended: [[1],[2],[3],[4]]

SELECT id
FROM trips
WHERE start < 480;
