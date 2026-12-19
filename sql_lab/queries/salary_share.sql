-- Calculate the percent share of each employee's total salary.
-- Expected: [["Lead",38.5],["Developer",26.9],["Tester",23.1],["Intern",11.5]]

SELECT name,ROUND(100.0*salary/(SELECT SUM(salary) FROM employees),1) FROM employees ORDER BY id;
