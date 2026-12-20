-- Task: Find the heaviest ingredient in each recipe with ties
-- Columns: ["dish","item"]
-- Order: any
-- Sample: [["Bowl",1],["Soup",2],["Pudding",4],["Pilaf",1]]
-- Extended: [["Bowl",1],["Soup",2],["Pudding",4],["Pilaf",1],["Stew",2]]

SELECT dish, item
FROM mix m
WHERE grams = (
    SELECT max(grams)
    FROM mix
    WHERE dish = m.dish
);
