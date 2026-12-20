-- Task: List reverse fixture pairs by match IDs with earlier match first
-- Columns: ["first","second"]
-- Order: any
-- Sample: [[3,7],[4,8]]
-- Extended: [[1,10],[2,9],[3,7],[4,8],[5,11]]

SELECT a.id AS first, b.id AS second
FROM games a
JOIN games b ON a.home = b.away
  AND a.away = b.home
  AND a.id < b.id;
