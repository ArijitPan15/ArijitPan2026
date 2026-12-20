-- Task: Return the longest interval between scans for each multiply scanned parcel
-- Columns: ["parcel","longest"]
-- Order: any
-- Sample: [[1,12],[2,30],[3,20],[4,14]]
-- Extended: [[1,12],[2,30],[3,20],[4,14],[6,18],[7,13]]

WITH gaps AS (
    SELECT parcel, hour - lag(hour) OVER (PARTITION BY parcel ORDER BY hour) AS d
    FROM scans
)
SELECT parcel, max(d) AS longest
FROM gaps
GROUP BY parcel
HAVING count(d) > 0;
