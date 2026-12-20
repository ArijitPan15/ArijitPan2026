-- Task: Show the best SQL and API scores side by side per participant
-- Columns: ["student","sql_best","api_best"]
-- Order: any
-- Sample: [[1,74,96],[2,60,42],[3,91,82],[4,null,58]]
-- Extended: [[1,74,96],[2,60,65],[3,91,82],[4,null,61],[6,100,100],[7,50,null]]

SELECT student, max(CASE WHEN topic = 'SQL' THEN points END) AS sql_best, max(CASE WHEN topic = 'API' THEN points END) AS api_best
FROM attempts
GROUP BY student;
