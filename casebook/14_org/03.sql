-- Task: Count direct reports per manager with at least one report
-- Columns: ["boss","reports"]
-- Order: any
-- Sample: [[1,2],[2,2],[3,2],[4,1]]
-- Extended: [[1,2],[2,2],[3,2],[4,2],[8,2]]

SELECT boss, count(*) AS reports
FROM staff
WHERE boss IS NOT NULL
GROUP BY boss;
