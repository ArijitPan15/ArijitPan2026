-- Task: List ingredients required for Soup alphabetically
-- Columns: ["ingredient"]
-- Order: required
-- Sample: [["Beans"],["Oil"],["Salt"]]
-- Extended: [["Beans"],["Oil"],["Salt"]]

SELECT ingredient
FROM pantry
JOIN mix ON pantry.id = item
WHERE dish = 'Soup'
ORDER BY ingredient;
