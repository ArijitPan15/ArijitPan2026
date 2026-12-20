-- Task: Show the combined weight in grams of each batch
-- Columns: ["dish","weight"]
-- Order: any
-- Sample: [["Bowl",455],["Pilaf",378],["Pudding",420],["Soup",181]]
-- Extended: [["Bowl",455],["Pilaf",438],["Pudding",420],["Soup",181],["Stew",377]]

SELECT dish, sum(grams) AS weight
FROM mix
GROUP BY dish;
