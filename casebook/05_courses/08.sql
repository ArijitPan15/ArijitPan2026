-- Task: Return unique students who passed SQL but have no API pass
-- Columns: ["student"]
-- Order: any
-- Sample: [[2]]
-- Extended: []

SELECT student
FROM attempts
WHERE topic = 'SQL'
  AND points >= 60
EXCEPT
SELECT student
FROM attempts
WHERE topic = 'API' AND points >= 60;
