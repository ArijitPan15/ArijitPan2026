-- Task: Count students per cohort
-- Columns: ["cohort","size"]
-- Order: any
-- Sample: [["A",2],["B",2],["C",1]]
-- Extended: [["A",2],["B",3],["C",2]]

SELECT cohort, count(*) AS size
FROM students
GROUP BY cohort;
