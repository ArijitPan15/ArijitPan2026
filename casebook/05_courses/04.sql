-- Task: Identify unassessed students
-- Columns: ["name"]
-- Order: any
-- Sample: [["Ava"]]
-- Extended: [["Ava"]]

SELECT name
FROM students
WHERE id NOT IN (
    SELECT student
    FROM attempts
);
