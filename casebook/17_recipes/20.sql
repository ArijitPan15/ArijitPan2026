-- Task: Calculate cost per 100 g for each recipe to two decimals
-- Columns: ["dish","unit_cost"]
-- Order: any
-- Sample: [["Bowl",9.69],["Pilaf",8.51],["Pudding",6.57],["Soup",12.77]]
-- Extended: [["Bowl",9.69],["Pilaf",8.85],["Pudding",6.57],["Soup",12.77],["Stew",11.42]]

SELECT dish, round(sum(grams * price) / (10.0 * sum(grams)), 2) AS unit_cost
FROM mix
JOIN pantry ON pantry.id = item
GROUP BY dish;
