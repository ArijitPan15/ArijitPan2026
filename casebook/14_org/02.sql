-- Task: List employee names with their manager's name, including the root
-- Columns: ["name","manager"]
-- Order: any
-- Sample: [["Maya",null],["Kai","Maya"],["Paz","Maya"],["Mia","Kai"],["Ian","Kai"],["Ben","Paz"],["Lila","Mia"],["Rae","Paz"]]
-- Extended: [["Maya",null],["Kai","Maya"],["Paz","Maya"],["Mia","Kai"],["Ian","Kai"],["Ben","Paz"],["Lila","Mia"],["Rae","Paz"],["Sid","Rae"],["Sia","Rae"],["Jon","Mia"]]

SELECT e.name, b.name AS manager
FROM staff e
LEFT JOIN staff b ON b.id = e.boss;
