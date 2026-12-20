-- Task: Find the highest-spending buyer per variant, retaining ties
-- Columns: ["variant","member"]
-- Order: any
-- Sample: [["A",1],["B",4]]
-- Extended: [["A",10],["B",4]]

WITH totals AS (
    SELECT variant, member, rank() OVER (PARTITION BY variant ORDER BY sum(amount) DESC) AS place
    FROM actions
    JOIN members ON member = members.id
    WHERE event = 'buy'
    GROUP BY variant, member
)
SELECT variant, member
FROM totals
WHERE place = 1;
