-- Task: Return each free seat's distance from the centre point 3.5
-- Columns: ["id","distance"]
-- Order: any
-- Sample: [[2,1.5],[3,0.5],[6,2.5],[7,2.5],[8,1.5],[9,0.5],[11,1.5]]
-- Extended: [[2,1.5],[3,0.5],[6,2.5],[7,2.5],[8,1.5],[9,0.5],[11,1.5],[18,2.5]]

SELECT id, abs(pos - 3.5) AS distance
FROM seats
WHERE customer IS NULL;
