-- Task: Find pairs of sites sharing a valid temperature at any time, in lexical pair order
-- Columns: ["first","second"]
-- Order: any
-- Sample: [["Bay","Hill"]]
-- Extended: [["Bay","Hill"],["Bay","Lake"],["Hill","Lake"]]

SELECT DISTINCT a.site AS first, b.site AS second
FROM readings a
JOIN readings b ON a.temp = b.temp
  AND a.site < b.site;
