-- Task: Find dishes with all ingredients also present in Bowl, including Bowl itself
-- Columns: ["dish"]
-- Order: any
-- Sample: [["Bowl"]]
-- Extended: [["Bowl"]]

SELECT dish
FROM mix
GROUP BY dish
HAVING sum(item NOT IN (
    SELECT item
    FROM mix
    WHERE dish = 'Bowl'
)) = 0;
