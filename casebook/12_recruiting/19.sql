-- Task: Rank sources by submitted volume with equal ranks for ties
-- Columns: ["source","position"]
-- Order: any
-- Sample: [["web",1],["campus",2],["referral",3]]
-- Extended: [["web",1],["campus",1],["referral",3]]

SELECT source, rank() OVER (ORDER BY count(*) DESC) AS position
FROM applications
GROUP BY source;
