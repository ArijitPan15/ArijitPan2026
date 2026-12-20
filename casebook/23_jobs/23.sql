-- Task: Return job pairs that overlap on different workers through second 45 with smaller ID first
-- Columns: ["first","second"]
-- Order: any
-- Sample: [[1,2],[2,3],[2,4],[4,5],[6,8]]
-- Extended: [[1,2],[2,3],[2,4],[4,5],[6,8],[6,10],[6,11],[8,10],[8,11]]

SELECT a.id AS first, b.id AS second
FROM jobs a
JOIN jobs b ON a.id < b.id
  AND a.worker <> b.worker
WHERE a.started < coalesce(b.ended, 45) AND b.started < coalesce(a.ended, 45);
