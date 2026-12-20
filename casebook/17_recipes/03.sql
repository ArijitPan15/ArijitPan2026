-- Task: Find pantry items used in no recipes
-- Columns: ["ingredient"]
-- Order: any
-- Sample: [["Corn"]]
-- Extended: [["Corn"]]

SELECT ingredient
FROM pantry
WHERE id NOT IN (
    SELECT item
    FROM mix
);
