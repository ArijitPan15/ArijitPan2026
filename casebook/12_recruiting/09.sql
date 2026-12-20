-- Task: Calculate average days to first event per active role to one decimal
-- Columns: ["role","days"]
-- Order: any
-- Sample: [["API",2.0],["ML",2.0]]
-- Extended: [["API",2.0],["ML",5.0],["QA",1.0]]

SELECT role, round(avg(first_day - applied), 1) AS days
FROM applications
JOIN (
    SELECT app, min(day) AS first_day
    FROM events
    GROUP BY app
) ON app = applications.id
GROUP BY role;
