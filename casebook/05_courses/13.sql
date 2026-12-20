-- Task: Calculate average SQL score per participating cohort to one decimal
-- Columns: ["cohort","mean"]
-- Order: any
-- Sample: [["A",60.7],["B",84.5]]
-- Extended: [["A",60.7],["B",89.7],["C",50.0]]

SELECT cohort, round(avg(points), 1) AS mean
FROM students
JOIN attempts ON students.id = student
WHERE topic = 'SQL'
GROUP BY cohort;
