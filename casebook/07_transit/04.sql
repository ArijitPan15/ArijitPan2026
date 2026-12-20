-- Task: Find rides lasting over 25 minutes
-- Columns: ["id","duration"]
-- Order: any
-- Sample: [[2,30],[4,60],[7,30]]
-- Extended: [[2,30],[4,60],[7,30],[9,30],[11,30]]

SELECT id, stop - start AS duration
FROM trips
WHERE stop - start > 25;
