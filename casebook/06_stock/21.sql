-- Task: Find items restocked after a dispatch
-- Columns: ["item"]
-- Order: any
-- Sample: [[1],[2]]
-- Extended: [[1],[2]]

SELECT DISTINCT a.item
FROM moves a
JOIN moves b ON a.item = b.item
  AND a.id < b.id
WHERE a.units < 0
  AND b.units > 0;
