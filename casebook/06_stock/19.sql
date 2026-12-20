-- Task: Find the number of distinct items moved each day
-- Columns: ["day","varieties"]
-- Order: any
-- Sample: [[1,2],[2,3],[4,1],[5,2],[6,1]]
-- Extended: [[1,2],[2,3],[4,1],[5,2],[6,1],[7,1],[8,2]]

SELECT day, count(DISTINCT item) AS varieties
FROM moves
GROUP BY day;
