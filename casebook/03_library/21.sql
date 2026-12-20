-- Task: Show late and on-time return counts per reader including zeros
-- Columns: ["reader","late","timely"]
-- Order: any
-- Sample: [["Di",1,0],["Joy",0,0],["Max",0,1],["Ren",0,2]]
-- Extended: [["Di",1,0],["Joy",0,0],["Max",0,2],["Ren",0,2]]

SELECT reader, sum(CASE WHEN returned > due THEN 1 ELSE 0 END) AS late, sum(CASE WHEN returned <= due THEN 1 ELSE 0 END) AS timely
FROM loans
GROUP BY reader;
