-- Task: List dishes feasible with current stock
-- Columns: ["dish"]
-- Order: any
-- Sample: [["Bowl"],["Pilaf"],["Soup"]]
-- Extended: [["Bowl"],["Pilaf"],["Soup"]]

SELECT dish
FROM mix
JOIN pantry ON item = pantry.id
GROUP BY dish
HAVING min(stock - grams) >= 0;
