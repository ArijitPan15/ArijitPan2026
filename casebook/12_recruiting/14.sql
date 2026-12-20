-- Task: Report accepted applicants with their roles
-- Columns: ["person","role"]
-- Order: any
-- Sample: [["Jia","API"]]
-- Extended: [["Jia","API"],["Ash","QA"]]

SELECT person, role
FROM applications a
JOIN events ON app = a.id
WHERE stage = 'accept';
