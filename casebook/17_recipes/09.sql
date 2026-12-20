-- Task: Find individual shortages when preparing one batch of each dish separately
-- Columns: ["dish","ingredient","missing"]
-- Order: any
-- Sample: [["Pudding","Milk",100]]
-- Extended: [["Pudding","Milk",100],["Stew","Peas",30]]

SELECT dish, ingredient, grams - stock AS missing
FROM mix
JOIN pantry ON pantry.id = item
WHERE grams > stock;
