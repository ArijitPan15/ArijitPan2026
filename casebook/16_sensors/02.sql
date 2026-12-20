-- Task: Count received rows and valid temperature readings by station
-- Columns: ["site","received","valid"]
-- Order: any
-- Sample: [["Bay",5,4],["Hill",5,4]]
-- Extended: [["Bay",6,5],["Hill",6,5],["Lake",2,2]]

SELECT site, count(*) AS received, count(temp) AS valid
FROM readings
GROUP BY site;
