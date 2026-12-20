-- Task: Find the most expensive unit in each basket, keeping ties
-- Columns: ["basket","sku"]
-- Order: any
-- Sample: [[1,"tea"],[2,"pot"],[3,"tea"],[4,"mug"],[5,"mug"]]
-- Extended: [[1,"tea"],[2,"pot"],[3,"tea"],[4,"mug"],[5,"mug"],[7,"pot"],[8,"bag"],[9,"cup"]]

SELECT basket, sku
FROM lines l
WHERE price = (
    SELECT max(price)
    FROM lines
    WHERE basket = l.basket
);
