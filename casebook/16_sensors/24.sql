-- Task: Find the last valid temperature per site
-- Columns: ["site","temp"]
-- Order: any
-- Sample: [["Hill",8],["Bay",21]]
-- Extended: [["Hill",-2],["Bay",21],["Lake",16]]

SELECT site, temp
FROM readings r
WHERE hour = (
    SELECT max(hour)
    FROM readings
    WHERE site = r.site AND temp IS NOT NULL
);
