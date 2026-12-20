-- Task: Compute the nightly revenue on day 5
-- Columns: ["revenue"]
-- Order: any
-- Sample: [[3450]]
-- Extended: [[3450]]

SELECT sum(rate) AS revenue
FROM rooms
JOIN stays ON rooms.id = room
WHERE cancelled = 0
  AND arrival <= 5
  AND departure > 5;
