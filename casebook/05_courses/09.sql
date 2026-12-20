-- Task: List students who passed every available topic
-- Columns: ["name"]
-- Order: any
-- Sample: [["Lara"],["Nila"]]
-- Extended: [["Lara"],["Jay"],["Nila"],["Kian"]]

SELECT name
FROM students
JOIN attempts ON students.id = student
WHERE points >= 60
GROUP BY students.id
HAVING count(DISTINCT topic) = (
    SELECT count(DISTINCT topic)
    FROM attempts
);
