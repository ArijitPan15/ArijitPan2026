-- Task: List hours where every reporting station recorded rain
-- Columns: ["hour"]
-- Order: any
-- Sample: [[1],[2],[5]]
-- Extended: [[1],[2],[5]]

SELECT hour
FROM readings
GROUP BY hour
HAVING min(rain) > 0;
