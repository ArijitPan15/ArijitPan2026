-- Task: Report remaining stock for every pantry item after making Soup
-- Columns: ["ingredient","remaining"]
-- Order: any
-- Sample: [["Rice",900],["Beans",250],["Salt",74],["Milk",200],["Oil",25],["Corn",150]]
-- Extended: [["Rice",900],["Beans",250],["Salt",74],["Milk",200],["Oil",25],["Corn",150],["Peas",120]]

SELECT ingredient, stock - coalesce(grams, 0) AS remaining
FROM pantry
LEFT JOIN mix ON pantry.id = item
  AND dish = 'Soup';
