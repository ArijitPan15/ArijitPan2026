-- Task: Find the maximum whole batches per dish
-- Columns: ["dish","batches"]
-- Order: any
-- Sample: [["Bowl",2],["Pilaf",2],["Pudding",0],["Soup",2]]
-- Extended: [["Bowl",2],["Pilaf",2],["Pudding",0],["Soup",2],["Stew",0]]

SELECT dish, min(stock / grams) AS batches
FROM mix
JOIN pantry ON item = pantry.id
GROUP BY dish;
