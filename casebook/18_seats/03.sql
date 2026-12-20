-- Task: Show seats booked by Uma from cheapest to most expensive
-- Columns: ["aisle","pos"]
-- Order: required
-- Sample: [["A",1],["B",6]]
-- Extended: [["A",1],["B",6]]

SELECT aisle, pos
FROM seats
WHERE customer = 'Uma'
ORDER BY price, id;
