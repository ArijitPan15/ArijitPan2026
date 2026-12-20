-- Task: Show applicants rejected after an interview
-- Columns: ["person"]
-- Order: any
-- Sample: [["Ren"]]
-- Extended: [["Ren"]]

SELECT person
FROM applications a
JOIN events e ON app = a.id
WHERE stage = 'reject' AND EXISTS (
    SELECT 1
    FROM events x
    WHERE x.app = a.id AND x.stage = 'interview' AND x.day < e.day
);
