-- Task: Find site and hour pairs with the highest rainfall per site
-- Columns: ["site","hour"]
-- Order: any
-- Sample: [["Bay",1],["Hill",2]]
-- Extended: [["Hill",2],["Bay",6],["Lake",5]]

SELECT site, hour
FROM readings r
WHERE rain = (
    SELECT max(rain)
    FROM readings
    WHERE site = r.site
);
