-- Task: Identify adjacent seats held by the same customer with the left ID first
-- Columns: ["first","second"]
-- Order: any
-- Sample: [[4,5]]
-- Extended: [[4,5],[13,14],[16,17]]

SELECT a.id AS first, b.id AS second
FROM seats a
JOIN seats b ON a.aisle = b.aisle
  AND b.pos = a.pos + 1
  AND a.customer = b.customer;
