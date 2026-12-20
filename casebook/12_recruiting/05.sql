-- Task: List applications awaiting their first event
-- Columns: ["id"]
-- Order: any
-- Sample: [[3],[6]]
-- Extended: [[3],[6]]

SELECT id
FROM applications
WHERE id NOT IN (
    SELECT app
    FROM events
);
