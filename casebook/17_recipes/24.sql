-- Task: Identify recipes with no milk and no beans
-- Columns: ["dish"]
-- Order: any
-- Sample: [["Pilaf"]]
-- Extended: [["Pilaf"]]

SELECT DISTINCT dish
FROM mix
WHERE dish NOT IN (
    SELECT dish
    FROM mix
    WHERE item IN (2, 4)
);
