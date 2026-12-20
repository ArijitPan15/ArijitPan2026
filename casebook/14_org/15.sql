-- Task: Return each person's share of their team payroll as a percentage to one decimal
-- Columns: ["name","pct"]
-- Order: any
-- Sample: [["Kai",35.2],["Mia",22.5],["Ian",24.7],["Lila",17.6],["Maya",100.0],["Paz",48.4],["Ben",51.6],["Rae",100.0]]
-- Extended: [["Kai",28.3],["Mia",18.0],["Ian",19.8],["Lila",14.1],["Jon",19.8],["Maya",100.0],["Paz",48.4],["Ben",51.6],["Rae",32.1],["Sid",30.2],["Sia",37.7]]

SELECT name, round(100.0 * pay / sum(pay) OVER (PARTITION BY team), 1) AS pct
FROM staff;
