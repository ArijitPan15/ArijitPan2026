-- Task: Show agents handling both priority levels
-- Columns: ["name"]
-- Order: any
-- Sample: [["Nia"],["Ravi"]]
-- Extended: [["Nia"],["Ravi"]]

SELECT name
FROM agents
JOIN tickets ON agents.id = owner
GROUP BY agents.id
HAVING count(DISTINCT priority) = 2;
