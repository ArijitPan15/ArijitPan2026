-- Task: Report active listening days per listener excluding zero durations
-- Columns: ["listener","days"]
-- Order: any
-- Sample: [["A",2],["B",2],["D",3]]
-- Extended: [["A",3],["B",3],["D",4]]

SELECT listener, count(DISTINCT day) AS days
FROM plays
WHERE seconds > 0
GROUP BY listener;
