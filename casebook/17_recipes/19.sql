-- Task: List ingredients unique to one dish
-- Columns: ["ingredient"]
-- Order: any
-- Sample: [["Milk"]]
-- Extended: [["Milk"]]

SELECT ingredient
FROM pantry
JOIN mix ON item = pantry.id
GROUP BY pantry.id
HAVING count(DISTINCT dish) = 1;
