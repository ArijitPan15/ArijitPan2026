-- Task: List members making repeat purchases
-- Columns: ["member"]
-- Order: any
-- Sample: [[4]]
-- Extended: [[4]]

SELECT member
FROM actions
WHERE event = 'buy'
GROUP BY member
HAVING count(*) > 1;
