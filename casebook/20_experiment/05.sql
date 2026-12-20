-- Task: Find members with a cart event but no purchase
-- Columns: ["member"]
-- Order: any
-- Sample: [[5],[7]]
-- Extended: [[7]]

SELECT member
FROM actions
WHERE event = 'cart'
EXCEPT
SELECT member
FROM actions
WHERE event = 'buy';
