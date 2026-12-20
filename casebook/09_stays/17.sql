-- Task: Find confirmed booking pairs in different rooms overlapping at least one night, lower ID first
-- Columns: ["first","second"]
-- Order: any
-- Sample: [[1,4],[3,4],[3,5],[4,5],[5,6]]
-- Extended: [[1,4],[3,4],[3,5],[3,7],[3,8],[4,5],[4,8],[5,6],[5,7],[6,7]]

SELECT a.id AS first, b.id AS second
FROM stays a
JOIN stays b ON a.room <> b.room
  AND a.id < b.id
WHERE a.cancelled + b.cancelled = 0
  AND max(a.arrival, b.arrival) < min(a.departure, b.departure);
