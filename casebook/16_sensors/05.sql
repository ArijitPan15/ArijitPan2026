-- Task: Show rainfall totals per reporting hour
-- Columns: ["hour","rainfall"]
-- Order: any
-- Sample: [[0,1],[1,5],[2,4],[3,0],[4,0],[5,3]]
-- Extended: [[0,1],[1,5],[2,4],[3,0],[4,0],[5,5],[6,4]]

SELECT hour, sum(rain) AS rainfall
FROM readings
GROUP BY hour;
