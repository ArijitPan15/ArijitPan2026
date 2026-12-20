-- Task: Return each ingredient's contribution to recipe weight as a percentage to one decimal
-- Columns: ["dish","item","pct"]
-- Order: any
-- Sample: [["Bowl",1,54.9],["Bowl",2,44.0],["Bowl",3,1.1],["Pilaf",1,92.6],["Pilaf",5,5.3],["Pilaf",3,2.1],["Pudding",1,28.6],["Pudding",4,71.4],["Soup",2,82.9],["Soup",3,3.3],["Soup",5,13.8]]
-- Extended: [["Bowl",1,54.9],["Bowl",2,44.0],["Bowl",3,1.1],["Pilaf",1,79.9],["Pilaf",5,4.6],["Pilaf",3,1.8],["Pilaf",7,13.7],["Pudding",1,28.6],["Pudding",4,71.4],["Soup",2,82.9],["Soup",3,3.3],["Soup",5,13.8],["Stew",7,39.8],["Stew",2,58.4],["Stew",3,1.9]]

SELECT dish, item, round(100.0 * grams / sum(grams) OVER (PARTITION BY dish), 1) AS pct
FROM mix;
