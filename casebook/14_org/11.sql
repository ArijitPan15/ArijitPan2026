-- Task: Find employees exactly two levels below Maya
-- Columns: ["name"]
-- Order: any
-- Sample: [["Mia"],["Ian"],["Ben"],["Rae"]]
-- Extended: [["Mia"],["Ian"],["Ben"],["Rae"]]

SELECT e.name
FROM staff e
JOIN staff b ON e.boss = b.id
WHERE b.boss = 1;
