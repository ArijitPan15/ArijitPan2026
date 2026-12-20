-- Task: Return each participant's latest score for each topic
-- Columns: ["student","topic","points"]
-- Order: any
-- Sample: [[3,"API",82],[2,"SQL",60],[1,"SQL",74],[1,"API",96],[2,"API",42],[4,"API",58],[3,"SQL",78]]
-- Extended: [[3,"API",82],[2,"SQL",60],[1,"SQL",74],[1,"API",96],[3,"SQL",78],[6,"SQL",100],[6,"API",100],[2,"API",65],[4,"API",61],[7,"SQL",50]]

SELECT student, topic, points
FROM attempts
WHERE id IN (
    SELECT max(id)
    FROM attempts
    GROUP BY student, topic
);
