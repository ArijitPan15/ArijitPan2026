-- Task: Show the last sold position and first sold position per occupied row
-- Columns: ["aisle","last_pos","first_pos"]
-- Order: any
-- Sample: [["A",5,1],["B",6,4]]
-- Extended: [["A",5,1],["B",6,4],["C",5,1]]

SELECT aisle, max(pos) AS last_pos, min(pos) AS first_pos
FROM seats
WHERE customer IS NOT NULL
GROUP BY aisle;
