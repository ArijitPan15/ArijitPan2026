-- Task: Report the most recent borrower per used book
-- Columns: ["book","reader"]
-- Order: any
-- Sample: [[3,"Di"],[1,"Di"],[4,"Max"],[2,"Joy"]]
-- Extended: [[3,"Di"],[1,"Di"],[2,"Joy"],[6,"Max"],[7,"Ren"],[4,"Joy"],[5,"Di"]]

SELECT book, reader
FROM loans l
WHERE start = (
    SELECT max(start)
    FROM loans
    WHERE book = l.book
);
