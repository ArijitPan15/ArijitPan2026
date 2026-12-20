-- Task: Find zones served by multiple carriers
-- Columns: ["zone"]
-- Order: any
-- Sample: [["E"],["W"]]
-- Extended: [["E"],["W"]]

SELECT zone
FROM parcels
GROUP BY zone
HAVING count(DISTINCT carrier) > 1;
