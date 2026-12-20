-- Task: Show the combined ingredient cost per dish to two decimals
-- Columns: ["dish","cost"]
-- Order: any
-- Sample: [["Bowl",44.1],["Pilaf",32.16],["Pudding",27.6],["Soup",23.12]]
-- Extended: [["Bowl",44.1],["Pilaf",38.76],["Pudding",27.6],["Soup",23.12],["Stew",43.04]]

SELECT dish, round(sum(grams * price) / 1000.0, 2) AS cost
FROM mix
JOIN pantry ON item = pantry.id
GROUP BY dish;
