-- Task: List the distinct team names alphabetically
-- Columns: ["team"]
-- Order: required
-- Sample: [["API"],["Web"]]
-- Extended: [["API"],["Ops"],["Web"]]

SELECT DISTINCT team
FROM agents
ORDER BY team;
