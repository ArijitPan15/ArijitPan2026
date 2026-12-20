-- Task: List dishes needing at least three distinct ingredients
-- Columns: ["dish"]
-- Order: any
-- Sample: [["Bowl"],["Pilaf"],["Soup"]]
-- Extended: [["Bowl"],["Pilaf"],["Soup"],["Stew"]]

SELECT dish
FROM mix
GROUP BY dish
HAVING count(DISTINCT item) >= 3;
