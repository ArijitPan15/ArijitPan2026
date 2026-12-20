-- Task: Find combinations used together in more than one dish, lower ingredient ID first
-- Columns: ["first","second"]
-- Order: any
-- Sample: [[1,3],[2,3],[3,5]]
-- Extended: [[1,3],[2,3],[3,5],[3,7]]

SELECT a.item AS first, b.item AS second
FROM mix a
JOIN mix b ON a.dish = b.dish
  AND a.item < b.item
GROUP BY a.item, b.item
HAVING count(*) > 1;
