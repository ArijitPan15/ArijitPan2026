-- Task: Find students who tried but never passed any topic
-- Columns: ["student"]
-- Order: any
-- Sample: [[4]]
-- Extended: [[7]]

SELECT student
FROM attempts
GROUP BY student
HAVING max(points) < 60;
