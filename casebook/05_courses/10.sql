-- Task: List the score of each student's first attempt at each topic
-- Columns: ["student","topic","points"]
-- Order: any
-- Sample: [[1,"SQL",48],[3,"API",82],[2,"SQL",60],[4,"API",55],[3,"SQL",91],[1,"API",96],[2,"API",42]]
-- Extended: [[1,"SQL",48],[3,"API",82],[2,"SQL",60],[4,"API",55],[3,"SQL",91],[1,"API",96],[2,"API",42],[6,"SQL",100],[6,"API",100],[7,"SQL",50]]

SELECT student, topic, points
FROM attempts
WHERE id IN (
    SELECT min(id)
    FROM attempts
    GROUP BY student, topic
);
