-- Task: Find dishes that use beans and salt together
-- Columns: ["dish"]
-- Order: any
-- Sample: [["Bowl"],["Soup"]]
-- Extended: [["Bowl"],["Soup"],["Stew"]]

SELECT dish
FROM mix
WHERE item IN (2, 3)
GROUP BY dish
HAVING count(DISTINCT item) = 2;
