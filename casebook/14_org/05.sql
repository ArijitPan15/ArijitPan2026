-- Task: Return unique team pairs for cross-team reporting, subordinate team first
-- Columns: ["subordinate","manager"]
-- Order: any
-- Sample: [["API","Core"],["Data","Core"],["Ops","Data"]]
-- Extended: [["API","Core"],["Data","Core"],["Ops","Data"]]

SELECT DISTINCT e.team AS subordinate, b.team AS manager
FROM staff e
JOIN staff b ON e.boss = b.id
WHERE e.team <> b.team;
