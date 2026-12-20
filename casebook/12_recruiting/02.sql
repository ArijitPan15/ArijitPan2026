-- Task: Find people applying to multiple roles
-- Columns: ["person"]
-- Order: any
-- Sample: [["Jia"]]
-- Extended: [["Jia"]]

SELECT person
FROM applications
GROUP BY person
HAVING count(DISTINCT role) > 1;
