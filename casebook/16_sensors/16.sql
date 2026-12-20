-- Task: Find drops of at least five degrees across consecutive hours
-- Columns: ["id","fall"]
-- Order: any
-- Sample: [[10,5]]
-- Extended: [[10,5]]

SELECT a.id, b.temp - a.temp AS fall
FROM readings a
JOIN readings b ON a.site = b.site
  AND a.hour = b.hour + 1
WHERE a.temp <= b.temp - 5;
