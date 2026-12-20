-- Task: Find first pass attempt IDs per student and topic
-- Columns: ["student","topic","first_pass"]
-- Order: any
-- Sample: [[1,"API",7],[1,"SQL",4],[2,"SQL",3],[3,"API",2],[3,"SQL",6]]
-- Extended: [[1,"API",7],[1,"SQL",4],[2,"API",13],[2,"SQL",3],[3,"API",2],[3,"SQL",6],[4,"API",14],[6,"API",12],[6,"SQL",11]]

SELECT student, topic, min(id) AS first_pass
FROM attempts
WHERE points >= 60
GROUP BY student, topic;
