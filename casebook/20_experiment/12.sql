-- Task: Compute average order value by variant to two decimals
-- Columns: ["variant","per_order"]
-- Order: any
-- Sample: [["A",50.0],["B",60.0]]
-- Extended: [["A",80.0],["B",58.0]]

SELECT variant, round(avg(amount), 2) AS per_order
FROM actions
JOIN members ON members.id = member
WHERE event = 'buy'
GROUP BY variant;
