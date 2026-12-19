-- Resolve employee manager names from the same table.
-- Expected: [["Lead",null],["Developer","Lead"],["Tester","Lead"],["Intern","Developer"]]

SELECT e.name,m.name FROM employees e LEFT JOIN employees m ON m.id=e.manager_id ORDER BY e.id;
