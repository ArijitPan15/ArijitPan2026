-- Task: Count distinct applicants by source
-- Columns: ["source","people"]
-- Order: any
-- Sample: [["campus",1],["referral",1],["web",3]]
-- Extended: [["campus",2],["referral",2],["web",3]]

SELECT source, count(DISTINCT person) AS people
FROM applications
GROUP BY source;
