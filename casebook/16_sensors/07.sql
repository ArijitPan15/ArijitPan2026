-- Task: Compute observed temperature swing by site
-- Columns: ["site","swing"]
-- Order: any
-- Sample: [["Bay",11],["Hill",7]]
-- Extended: [["Bay",11],["Hill",17],["Lake",1]]

SELECT site, max(temp)-min(temp) AS swing
FROM readings
GROUP BY site;
