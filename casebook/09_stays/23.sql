-- Task: Report confirmed spend per guest highest first, then alphabetically
-- Columns: ["guest","spend"]
-- Order: required
-- Sample: [["Mira",5900],["Alex",4800],["Leo",3800],["Adi",2700]]
-- Extended: [["Mira",5900],["Alex",4800],["Adi",4500],["Leo",3800],["Bea",1450]]

SELECT guest, sum(rate * (departure - arrival)) AS spend
FROM stays
JOIN rooms ON rooms.id = room
WHERE cancelled = 0
GROUP BY guest
ORDER BY spend DESC, guest;
