-- Task: Show people earning the second highest distinct pay overall
-- Columns: ["name"]
-- Order: any
-- Sample: [["Kai"],["Ben"]]
-- Extended: [["Kai"],["Ben"]]

SELECT name
FROM staff
WHERE pay = (
    SELECT max(pay)
    FROM staff
    WHERE pay < (
        SELECT max(pay)
        FROM staff
    )
);
