-- Task: Find each participant's best score per topic
-- Columns: ["student","topic","best"]
-- Order: any
-- Sample: [[1,"API",96],[1,"SQL",74],[2,"API",42],[2,"SQL",60],[3,"API",82],[3,"SQL",91],[4,"API",58]]
-- Extended: [[1,"API",96],[1,"SQL",74],[2,"API",65],[2,"SQL",60],[3,"API",82],[3,"SQL",91],[4,"API",61],[6,"API",100],[6,"SQL",100],[7,"SQL",50]]

SELECT student, topic, max(points) AS best
FROM attempts
GROUP BY student, topic;
