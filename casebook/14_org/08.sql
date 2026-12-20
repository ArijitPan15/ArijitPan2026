-- Task: Identify pairs sharing a boss with smaller employee ID first
-- Columns: ["first","second"]
-- Order: any
-- Sample: [[2,3],[4,5],[6,8]]
-- Extended: [[2,3],[4,5],[6,8],[7,11],[9,10]]

SELECT a.id AS first, b.id AS second
FROM staff a
JOIN staff b ON a.boss = b.boss
  AND a.id < b.id;
