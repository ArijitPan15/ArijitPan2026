-- Task: Find repeat guests with multiple confirmed bookings
-- Columns: ["guest"]
-- Order: any
-- Sample: [["Mira"]]
-- Extended: [["Adi"],["Mira"]]

SELECT guest
FROM stays
WHERE cancelled = 0
GROUP BY guest
HAVING count(*) > 1;
