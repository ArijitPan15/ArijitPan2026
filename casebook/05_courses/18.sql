-- Task: Count distinct topics attempted per student including zeros
-- Columns: ["name","topics"]
-- Order: any
-- Sample: [["Lara",2],["Jay",2],["Nila",2],["Omar",1],["Ava",0]]
-- Extended: [["Lara",2],["Jay",2],["Nila",2],["Omar",1],["Ava",0],["Kian",2],["Eve",1]]

SELECT name, count(DISTINCT topic) AS topics
FROM students
LEFT JOIN attempts ON students.id = student
GROUP BY students.id;
