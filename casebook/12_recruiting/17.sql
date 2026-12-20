-- Task: Find candidates with applications still open at day 20, counting unaccepted offers as open
-- Columns: ["person"]
-- Order: any
-- Sample: [["Jia"],["Jay"],["Bea"]]
-- Extended: [["Jia"],["Jay"],["Bea"]]

SELECT DISTINCT person
FROM applications
WHERE id NOT IN (
    SELECT app
    FROM events
    WHERE stage IN ('accept', 'reject')
);
