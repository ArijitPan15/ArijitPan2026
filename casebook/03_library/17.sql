-- Task: Rank all books by checkout count including unused copies, with dense ties
-- Columns: ["title","position"]
-- Order: any
-- Sample: [["Tides",1],["Maps",2],["Forest",3],["Rocks",3],["Atlas",4]]
-- Extended: [["Tides",1],["Maps",2],["Rocks",2],["Forest",3],["Atlas",3],["Islands",3],["Clouds",3]]

SELECT title, dense_rank() OVER (ORDER BY count(l.id) DESC) AS position
FROM books b
LEFT JOIN loans l ON b.id = book
GROUP BY b.id;
