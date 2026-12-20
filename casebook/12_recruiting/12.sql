-- Task: Compute the fraction of applications interviewed per source as a percentage to one decimal
-- Columns: ["source","pct"]
-- Order: any
-- Sample: [["campus",50.0],["referral",100.0],["web",33.3]]
-- Extended: [["campus",33.3],["referral",100.0],["web",33.3]]

SELECT source, round(100.0 * count(DISTINCT app) / count(DISTINCT a.id), 1) AS pct
FROM applications a
LEFT JOIN events ON app = a.id
  AND stage = 'interview'
GROUP BY source;
