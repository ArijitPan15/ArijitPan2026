-- Task: Find each buyer's first purchase day
-- Columns: ["member","first_buy"]
-- Order: any
-- Sample: [[1,1],[4,0],[6,4]]
-- Extended: [[1,1],[4,0],[5,7],[6,4],[9,1],[10,6]]

SELECT member, min(day) AS first_buy
FROM actions
WHERE event = 'buy'
GROUP BY member;
