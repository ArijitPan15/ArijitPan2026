-- Task: Count resolved tickets per agent including zeros
-- Columns: ["name","resolved"]
-- Order: any
-- Sample: [["Nia",1],["Ravi",1],["Uma",2],["Leo",0]]
-- Extended: [["Nia",1],["Ravi",1],["Uma",2],["Leo",0],["Kim",1],["Lia",0]]

SELECT a.name, count(t.finish) AS resolved
FROM agents a
LEFT JOIN tickets t ON t.owner = a.id
GROUP BY a.id;
