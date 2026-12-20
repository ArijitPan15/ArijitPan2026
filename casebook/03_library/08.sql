-- Task: Calculate late fees per reader at two rupees per late day, including zeros
-- Columns: ["reader","fee"]
-- Order: any
-- Sample: [["Di",48],["Joy",0],["Max",0],["Ren",0]]
-- Extended: [["Di",48],["Joy",0],["Max",0],["Ren",38]]

SELECT reader, 2 * sum(max(0, coalesce(returned, 50)-due)) AS fee
FROM loans
GROUP BY reader;
