-- Task: Count purchasers converting within the first three days numbered 0 to 2 by variant
-- Columns: ["variant","early"]
-- Order: any
-- Sample: [["A",1],["B",1]]
-- Extended: [["A",1],["B",2]]

SELECT variant, count(DISTINCT member) AS early
FROM members
JOIN actions ON member = members.id
WHERE event = 'buy' AND day < 3
GROUP BY variant;
