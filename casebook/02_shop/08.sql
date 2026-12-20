-- Task: Show the value of each draft including empty baskets
-- Columns: ["id","amount"]
-- Order: any
-- Sample: [[2,500],[6,0]]
-- Extended: [[2,500],[6,0],[9,30]]

SELECT o.id, coalesce(sum(price * qty), 0) AS amount
FROM orders o
LEFT JOIN lines ON o.id = basket
WHERE state = 'draft'
GROUP BY o.id;
