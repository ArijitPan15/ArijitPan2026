-- Task: Calculate average wet-hour temperature by site to one decimal excluding invalid readings
-- Columns: ["site","wet_mean"]
-- Order: any
-- Sample: [["Bay",18.0],["Hill",14.5]]
-- Extended: [["Bay",19.0],["Hill",14.5],["Lake",16.0]]

SELECT site, round(avg(temp), 1) AS wet_mean
FROM readings
WHERE rain > 0
GROUP BY site;
