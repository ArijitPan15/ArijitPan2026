-- Task: Compute the shopping deficits to make one of every dish together
-- Columns: ["ingredient","shortage"]
-- Order: any
-- Sample: [["Milk",100]]
-- Extended: [["Beans",170],["Milk",100],["Peas",90]]

SELECT ingredient, sum(grams)-stock AS shortage
FROM pantry
JOIN mix ON pantry.id = item
GROUP BY pantry.id, stock
HAVING sum(grams) > stock;
