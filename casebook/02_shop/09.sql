-- Task: Find buyers with repeat paid orders
-- Columns: ["buyer","purchases"]
-- Order: any
-- Sample: [["Isha",2]]
-- Extended: [["Isha",2]]

SELECT buyer, count(*) AS purchases
FROM orders
WHERE state = 'paid'
GROUP BY buyer
HAVING count(*) > 1;
