-- Task: Show the fastest hire by days from application to acceptance with ties
-- Columns: ["person","days"]
-- Order: any
-- Sample: [["Jia",9]]
-- Extended: [["Ash",8]]

WITH hires AS (
    SELECT person, day - applied AS days
    FROM applications a
    JOIN events ON a.id = app
    WHERE stage = 'accept'
)
SELECT person, days
FROM hires
WHERE days = (
    SELECT min(days)
    FROM hires
);
