-- Task: Count unique purchasers by variant without double counting orders
-- Columns: ["variant","buyers"]
-- Order: any
-- Sample: [["A",1],["B",2]]
-- Extended: [["A",2],["B",4]]

SELECT variant, count(DISTINCT member) AS buyers
FROM members
LEFT JOIN actions ON member = members.id
  AND event = 'buy'
GROUP BY variant;
