-- Task: Show grams needed to double the Bowl recipe
-- Columns: ["ingredient","needed"]
-- Order: any
-- Sample: [["Rice",500],["Beans",400],["Salt",10]]
-- Extended: [["Rice",500],["Beans",400],["Salt",10]]

SELECT ingredient, 2 * grams AS needed
FROM mix
JOIN pantry ON item = pantry.id
WHERE dish = 'Bowl';
