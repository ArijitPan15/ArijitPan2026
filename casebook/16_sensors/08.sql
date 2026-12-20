-- Task: Return the coldest valid temperature during rain
-- Columns: ["coldest"]
-- Order: any
-- Sample: [[14]]
-- Extended: [[14]]

SELECT min(temp) AS coldest
FROM readings
WHERE rain > 0;
