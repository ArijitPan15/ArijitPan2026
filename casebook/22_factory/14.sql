-- Task: Compute faults per thousand produced units overall to one decimal
-- Columns: ["per_thousand"]
-- Order: any
-- Sample: [[25.4]]
-- Extended: [[27.4]]

SELECT round(1000.0 * count(*) / (
    SELECT sum(units)
    FROM batches
), 1) AS per_thousand
FROM faults;
