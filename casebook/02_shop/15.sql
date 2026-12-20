-- Task: Find buyers who ordered but never paid
-- Columns: ["buyer"]
-- Order: any
-- Sample: [["Ari"],["Jun"]]
-- Extended: [["Ama"],["Ari"]]

SELECT buyer
FROM orders
EXCEPT
SELECT buyer
FROM orders
WHERE state = 'paid';
