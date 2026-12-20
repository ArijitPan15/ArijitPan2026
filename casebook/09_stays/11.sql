-- Task: Identify same-day room turnovers by booking pair
-- Columns: ["leaving","arriving"]
-- Order: any
-- Sample: [[1,3]]
-- Extended: [[1,3]]

SELECT a.id AS leaving, b.id AS arriving
FROM stays a
JOIN stays b ON a.room = b.room
  AND a.departure = b.arrival
WHERE a.cancelled = 0
  AND b.cancelled = 0;
