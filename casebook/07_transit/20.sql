-- Task: Show the cheapest direct fare from each origin to each destination
-- Columns: ["origin","dest","cheapest"]
-- Order: any
-- Sample: [["Lake","Park",30],["Mill","Lake",25],["Mill","Park",20],["Park","Lake",40],["Park","Mill",20]]
-- Extended: [["Lake","Park",30],["Mill","Lake",25],["Mill","Park",20],["Park","Lake",40],["Park","Mill",20]]

SELECT origin, dest, min(fare) AS cheapest
FROM trips
GROUP BY origin, dest;
