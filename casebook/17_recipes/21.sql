-- Task: List dishes with a single ingredient accounting for more than half the weight
-- Columns: ["dish"]
-- Order: any
-- Sample: [["Bowl"],["Pilaf"],["Pudding"],["Soup"]]
-- Extended: [["Bowl"],["Pilaf"],["Pudding"],["Soup"],["Stew"]]

SELECT dish
FROM mix
GROUP BY dish
HAVING max(grams)*2 > sum(grams);
