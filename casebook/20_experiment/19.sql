-- Task: List members following a view, cart, buy sequence in increasing event ID order
-- Columns: ["member"]
-- Order: any
-- Sample: [[1],[4]]
-- Extended: [[1],[4],[5]]

SELECT DISTINCT v.member
FROM actions v
JOIN actions c ON c.member = v.member
  AND c.id > v.id
JOIN actions b ON b.member = c.member
  AND b.id > c.id
WHERE v.event = 'view' AND c.event = 'cart' AND b.event = 'buy';
