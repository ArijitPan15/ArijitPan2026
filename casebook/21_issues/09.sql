-- Task: Count open issues by component without counting multiple labels twice
-- Columns: ["component","backlog"]
-- Order: any
-- Sample: [["api",1],["db",1],["ui",2]]
-- Extended: [["api",2],["db",1],["ui",2]]

SELECT component, count(*) AS backlog
FROM issues
WHERE closed IS NULL
GROUP BY component;
