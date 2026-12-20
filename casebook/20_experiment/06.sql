-- Task: Find buyers with no cart event recorded
-- Columns: ["member"]
-- Order: any
-- Sample: [[6]]
-- Extended: [[6],[9],[10]]

SELECT member
FROM actions
WHERE event = 'buy'
EXCEPT
SELECT member
FROM actions
WHERE event = 'cart';
