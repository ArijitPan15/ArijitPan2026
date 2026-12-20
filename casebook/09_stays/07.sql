-- Task: Show the price of each confirmed stay
-- Columns: ["id","price"]
-- Order: any
-- Sample: [[1,2700],[3,2700],[4,4800],[5,3800],[6,3200]]
-- Extended: [[1,2700],[3,2700],[4,4800],[5,3800],[6,3200],[7,1800],[8,1450]]

SELECT s.id, (departure - arrival)*rate AS price
FROM stays s
JOIN rooms r ON room = r.id
WHERE cancelled = 0;
