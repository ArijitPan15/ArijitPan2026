-- Task: Find team members earning more than their team's average
-- Columns: ["name"]
-- Order: any
-- Sample: [["Kai"],["Ben"]]
-- Extended: [["Kai"],["Ben"],["Sia"]]

SELECT name
FROM staff s
WHERE pay > (
    SELECT avg(pay)
    FROM staff
    WHERE team = s.team
);
