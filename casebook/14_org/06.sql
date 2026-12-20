-- Task: Find people earning more than their own manager
-- Columns: ["name"]
-- Order: any
-- Sample: [["Ben"]]
-- Extended: [["Ben"],["Sia"],["Jon"]]

SELECT e.name
FROM staff e
JOIN staff b ON e.boss = b.id
WHERE e.pay > b.pay;
