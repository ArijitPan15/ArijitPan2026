-- Task: Count unique viewers per variant
-- Columns: ["variant","viewers"]
-- Order: any
-- Sample: [["A",3],["B",3]]
-- Extended: [["A",4],["B",4]]

SELECT variant, count(DISTINCT member) AS viewers
FROM members
JOIN actions ON members.id = member
WHERE event = 'view'
GROUP BY variant;
