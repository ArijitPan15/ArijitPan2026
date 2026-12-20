-- Task: Find agents who have never received a ticket
-- Columns: ["name"]
-- Order: any
-- Sample: [["Leo"]]
-- Extended: [["Lia"]]

SELECT name
FROM agents a
WHERE NOT EXISTS (
    SELECT 1
    FROM tickets
    WHERE owner = a.id
);
