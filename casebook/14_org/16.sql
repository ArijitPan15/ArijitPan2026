-- Task: List names tied on pay with anyone else
-- Columns: ["name"]
-- Order: any
-- Sample: [["Kai"],["Mia"],["Ben"],["Rae"]]
-- Extended: [["Kai"],["Mia"],["Ian"],["Ben"],["Rae"],["Jon"]]

SELECT name
FROM staff
WHERE pay IN (
    SELECT pay
    FROM staff
    GROUP BY pay
    HAVING count(*) > 1
);
