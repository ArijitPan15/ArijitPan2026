-- Task: Count failures preceding the first pass per successful student and topic
-- Columns: ["student","topic","failures"]
-- Order: any
-- Sample: [[1,"API",0],[1,"SQL",1],[2,"SQL",0],[3,"API",0],[3,"SQL",0]]
-- Extended: [[1,"API",0],[1,"SQL",1],[2,"API",1],[2,"SQL",0],[3,"API",0],[3,"SQL",0],[4,"API",2],[6,"API",0],[6,"SQL",0]]

SELECT student, topic, sum(points < 60) AS failures
FROM attempts a
WHERE id <= (
    SELECT min(id)
    FROM attempts
    WHERE student = a.student AND topic = a.topic AND points >= 60
)
GROUP BY student, topic;
