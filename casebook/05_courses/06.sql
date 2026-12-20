-- Task: Show students who retook a topic and their attempt counts
-- Columns: ["student","topic","tries"]
-- Order: any
-- Sample: [[1,"SQL",2],[3,"SQL",2],[4,"API",2]]
-- Extended: [[1,"SQL",2],[2,"API",2],[3,"SQL",2],[4,"API",3]]

SELECT student, topic, count(*) AS tries
FROM attempts
GROUP BY student, topic
HAVING count(*) > 1;
