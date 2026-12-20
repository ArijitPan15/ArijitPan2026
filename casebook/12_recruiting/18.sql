-- Task: Return each role's first application ID, using smaller ID for ties
-- Columns: ["id","role"]
-- Order: any
-- Sample: [[1,"API"],[2,"ML"],[6,"QA"]]
-- Extended: [[1,"API"],[2,"ML"],[6,"QA"]]

SELECT id, role
FROM applications a
WHERE id = (
    SELECT id
    FROM applications
    WHERE role = a.role ORDER BY applied, id
    LIMIT 1
);
