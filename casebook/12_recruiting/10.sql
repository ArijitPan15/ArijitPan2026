-- Task: Report each application's current stage using applied if no events
-- Columns: ["id","current_stage"]
-- Order: any
-- Sample: [[1,"accept"],[2,"reject"],[3,"applied"],[4,"reject"],[5,"interview"],[6,"applied"]]
-- Extended: [[1,"accept"],[2,"reject"],[3,"applied"],[4,"reject"],[5,"offer"],[6,"applied"],[7,"accept"],[8,"reject"]]

SELECT a.id, coalesce((
    SELECT stage
    FROM events e
    WHERE app = a.id ORDER BY e.id DESC
    LIMIT 1
), 'applied') AS current_stage
FROM applications a;
