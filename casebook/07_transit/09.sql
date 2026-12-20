-- Task: Find cards using more than one route
-- Columns: ["card"]
-- Order: any
-- Sample: [["A"],["B"],["C"]]
-- Extended: [["A"],["B"],["C"]]

SELECT card
FROM trips
GROUP BY card
HAVING count(DISTINCT route) > 1;
