-- Task: List checkout days with the number of rooms needing cleaning
-- Columns: ["departure","rooms"]
-- Order: any
-- Sample: [[4,1],[6,1],[7,1],[9,1],[10,1]]
-- Extended: [[4,1],[5,1],[6,1],[7,1],[9,2],[10,1]]

SELECT departure, count(*) AS rooms
FROM stays
WHERE cancelled = 0
GROUP BY departure;
