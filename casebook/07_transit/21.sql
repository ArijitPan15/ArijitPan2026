-- Task: Find card and route pairs with repeated use
-- Columns: ["card","route"]
-- Order: any
-- Sample: [["A","Red"],["B","Red"]]
-- Extended: [["A","Blue"],["A","Red"],["B","Red"],["C","Red"]]

SELECT card, route
FROM trips
GROUP BY card, route
HAVING count(*) > 1;
