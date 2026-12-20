-- Task: Find pairs of overlapping loans for the same reader, smaller ID first
-- Columns: ["first","second"]
-- Order: any
-- Sample: [[4,5]]
-- Extended: [[3,9],[4,5],[4,11],[5,11],[7,10]]

SELECT a.id AS first, b.id AS second
FROM loans a
JOIN loans b ON a.reader = b.reader
  AND a.id < b.id
  AND a.start < coalesce(b.returned, 51) AND b.start < coalesce(a.returned, 51);
