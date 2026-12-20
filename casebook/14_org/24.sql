-- Task: Identify managers whose immediate reports together earn more than the manager
-- Columns: ["name"]
-- Order: any
-- Sample: [["Maya"],["Kai"],["Paz"]]
-- Extended: [["Maya"],["Kai"],["Paz"],["Mia"],["Rae"]]

SELECT b.name
FROM staff b
JOIN staff e ON b.id = e.boss
GROUP BY b.id, b.pay
HAVING sum(e.pay) > b.pay;
