-- Task: Count offers by role including zero counts
-- Columns: ["role","offers"]
-- Order: any
-- Sample: [["API",1],["ML",0],["QA",0]]
-- Extended: [["API",2],["ML",0],["QA",1]]

SELECT role, count(DISTINCT app) AS offers
FROM applications a
LEFT JOIN events ON app = a.id
  AND stage = 'offer'
GROUP BY role;
