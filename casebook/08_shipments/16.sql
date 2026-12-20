-- Task: Find the next scan time for every scan, with null for the last
-- Columns: ["id","next_hour"]
-- Order: any
-- Sample: [[1,8],[2,20],[3,null],[4,7],[5,10],[6,40],[7,null],[8,29],[9,null],[10,30],[11,null]]
-- Extended: [[1,8],[2,20],[3,null],[4,7],[5,10],[6,40],[7,null],[8,29],[9,45],[14,null],[10,30],[11,null],[12,48],[13,null],[15,57],[16,null]]

SELECT id, lead(hour) OVER (PARTITION BY parcel ORDER BY hour) AS next_hour
FROM scans;
