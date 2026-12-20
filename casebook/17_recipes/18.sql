-- Task: Count common ingredients between each pair of dishes with overlap, alphabetically earlier dish first
-- Columns: ["first","second","shared"]
-- Order: any
-- Sample: [["Bowl","Pilaf",2],["Bowl","Pudding",1],["Bowl","Soup",2],["Pilaf","Pudding",1],["Pilaf","Soup",2]]
-- Extended: [["Bowl","Pilaf",2],["Bowl","Pudding",1],["Bowl","Soup",2],["Bowl","Stew",2],["Pilaf","Pudding",1],["Pilaf","Soup",2],["Pilaf","Stew",2],["Soup","Stew",2]]

SELECT a.dish AS first, b.dish AS second, count(*) AS shared
FROM mix a
JOIN mix b ON a.item = b.item
  AND a.dish < b.dish
GROUP BY a.dish, b.dish;
