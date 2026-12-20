-- Task: Report conversion percentage of all assigned members by variant to two decimals
-- Columns: ["variant","converted"]
-- Order: any
-- Sample: [["A",25.0],["B",50.0]]
-- Extended: [["A",40.0],["B",80.0]]

SELECT variant, round(100.0 * count(DISTINCT member) / count(DISTINCT m.id), 2) AS converted
FROM members m
LEFT JOIN actions ON member = m.id
  AND event = 'buy'
GROUP BY variant;
