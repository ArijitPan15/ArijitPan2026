-- Task: Identify all limiting ingredients per recipe based on whole batches
-- Columns: ["dish","ingredient"]
-- Order: any
-- Sample: [["Bowl","Beans"],["Soup","Beans"],["Soup","Oil"],["Pudding","Milk"],["Pilaf","Rice"],["Pilaf","Oil"]]
-- Extended: [["Bowl","Beans"],["Soup","Beans"],["Soup","Oil"],["Pudding","Milk"],["Pilaf","Rice"],["Pilaf","Oil"],["Stew","Peas"],["Pilaf","Peas"]]

WITH capacity AS (
    SELECT dish, ingredient, stock / grams AS batches
    FROM mix
    JOIN pantry ON item = pantry.id
)
SELECT dish, ingredient
FROM capacity c
WHERE batches = (
    SELECT min(batches)
    FROM capacity
    WHERE dish = c.dish
);
