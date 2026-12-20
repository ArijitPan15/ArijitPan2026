-- Task: Show each direct report's pay difference from the manager as manager minus employee
-- Columns: ["name","gap"]
-- Order: any
-- Sample: [["Kai",15],["Paz",20],["Mia",29],["Ian",24],["Ben",-5],["Lila",11],["Rae",24]]
-- Extended: [["Kai",15],["Paz",20],["Mia",29],["Ian",24],["Ben",-5],["Lila",11],["Rae",24],["Sid",3],["Sia",-9],["Jon",-5]]

SELECT e.name, b.pay - e.pay AS gap
FROM staff e
JOIN staff b ON e.boss = b.id;
