-- Task: Count participating students per cohort including inactive cohorts
-- Columns: ["cohort","active"]
-- Order: any
-- Sample: [["A",2],["B",2],["C",0]]
-- Extended: [["A",2],["B",3],["C",1]]

SELECT cohort, count(DISTINCT student) AS active
FROM students
LEFT JOIN attempts ON students.id = student
GROUP BY cohort;
