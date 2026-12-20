-- Task: Report payroll totals for each direct reporting group excluding the boss
-- Columns: ["boss","payroll"]
-- Order: any
-- Sample: [[1,155],[2,107],[3,131],[4,40]]
-- Extended: [[1,155],[2,107],[3,131],[4,96],[8,108]]

SELECT boss, sum(pay) AS payroll
FROM staff
WHERE boss IS NOT NULL
GROUP BY boss;
