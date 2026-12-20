-- Task: Report simultaneous Bay minus Hill differences when both readings are valid
-- Columns: ["hour","difference"]
-- Order: any
-- Sample: [[0,3],[4,18]]
-- Extended: [[0,3],[4,18],[6,23]]

SELECT a.hour, a.temp - b.temp AS difference
FROM readings a
JOIN readings b ON a.hour = b.hour
WHERE a.site = 'Bay' AND b.site = 'Hill' AND a.temp IS NOT NULL AND b.temp IS NOT NULL;
