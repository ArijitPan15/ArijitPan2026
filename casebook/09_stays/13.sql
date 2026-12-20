-- Task: Compute booked nights per room including zeros
-- Columns: ["id","nights"]
-- Order: any
-- Sample: [[1,6],[2,4],[3,5],[4,0]]
-- Extended: [[1,6],[2,4],[3,5],[4,3],[5,1]]

SELECT r.id, coalesce(sum(departure - arrival), 0) AS nights
FROM rooms r
LEFT JOIN stays ON room = r.id
  AND cancelled = 0
GROUP BY r.id;
