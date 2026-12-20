-- Task: Report revenue per assigned member by variant to two decimals
-- Columns: ["variant","per_member"]
-- Order: any
-- Sample: [["A",12.5],["B",45.0]]
-- Extended: [["A",32.0],["B",58.0]]

SELECT variant, round(1.0 * sum(coalesce(amount, 0)) / count(DISTINCT m.id), 2) AS per_member
FROM members m
LEFT JOIN actions ON m.id = member
GROUP BY variant;
