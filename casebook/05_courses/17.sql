-- Task: Find the highest score in each cohort including ties and topic
-- Columns: ["cohort","name","topic","points"]
-- Order: any
-- Sample: [["A","Lara","API",96],["B","Nila","SQL",91]]
-- Extended: [["A","Lara","API",96],["B","Kian","SQL",100],["B","Kian","API",100],["C","Eve","SQL",50]]

WITH r AS (
    SELECT cohort, name, topic, points, rank() OVER (PARTITION BY cohort ORDER BY points DESC) AS pos
    FROM students
    JOIN attempts ON students.id = student
)
SELECT cohort, name, topic, points
FROM r
WHERE pos = 1;
