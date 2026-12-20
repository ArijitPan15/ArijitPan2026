-- Task: Identify dishes containing rice but no salt
-- Columns: ["dish"]
-- Order: any
-- Sample: [["Pudding"]]
-- Extended: [["Pudding"]]

SELECT dish
FROM mix
WHERE item = 1
EXCEPT
SELECT dish
FROM mix
WHERE item = 3;
