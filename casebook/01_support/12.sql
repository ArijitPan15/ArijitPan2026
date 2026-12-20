-- Task: Measure average first response minutes per team to one decimal
-- Columns: ["team","minutes"]
-- Order: any
-- Sample: [["API",8.8],["Web",13.5]]
-- Extended: [["API",8.8],["Ops",14.0],["Web",12.3]]

SELECT team, round(avg(reply - opened), 1) AS minutes
FROM tickets
JOIN agents ON agents.id = owner
GROUP BY team;
