-- Task: Build seat codes like A01 for all free seats
-- Columns: ["code"]
-- Order: any
-- Sample: [["A02"],["A03"],["A06"],["B01"],["B02"],["B03"],["B05"]]
-- Extended: [["A02"],["A03"],["A06"],["B01"],["B02"],["B03"],["B05"],["C06"]]

SELECT printf('%s%02d', aisle, pos) AS code
FROM seats
WHERE customer IS NULL;
