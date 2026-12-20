-- Task: Sum shipped weight by destination zone in kilograms
-- Columns: ["zone","kg"]
-- Order: any
-- Sample: [["E",1.62],["W",1.3]]
-- Extended: [["E",1.62],["S",1.6],["W",2.03]]

SELECT zone, sum(grams) / 1000.0 AS kg
FROM parcels
GROUP BY zone;
