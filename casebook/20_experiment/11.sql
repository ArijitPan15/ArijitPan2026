-- Task: Show mean buyer spend per variant to two decimals
-- Columns: ["variant","per_buyer"]
-- Order: any
-- Sample: [["A",50.0],["B",90.0]]
-- Extended: [["A",80.0],["B",72.5]]

SELECT variant, round(avg(spend), 2) AS per_buyer
FROM members
JOIN (
    SELECT member, sum(amount) AS spend
    FROM actions
    WHERE event = 'buy'
    GROUP BY member
) ON member = members.id
GROUP BY variant;
