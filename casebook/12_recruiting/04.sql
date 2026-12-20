-- Task: Count applications per role and source combination
-- Columns: ["role","source","volume"]
-- Order: any
-- Sample: [["API","campus",1],["API","referral",1],["API","web",1],["ML","campus",1],["ML","web",1],["QA","web",1]]
-- Extended: [["API","campus",1],["API","referral",1],["API","web",1],["ML","campus",2],["ML","web",1],["QA","referral",1],["QA","web",1]]

SELECT role, source, count(*) AS volume
FROM applications
GROUP BY role, source;
