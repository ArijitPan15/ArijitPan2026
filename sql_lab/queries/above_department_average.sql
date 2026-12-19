-- Compare each employee's salary to those sharing the same manager.
-- Expected: [["Developer"]]

SELECT e.name FROM employees e WHERE e.salary > (SELECT AVG(x.salary) FROM employees x WHERE x.manager_id IS e.manager_id) ORDER BY e.id;
