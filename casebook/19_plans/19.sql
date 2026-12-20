-- Task: Return month 8 revenue by first-ever subscription month
-- Columns: ["first_month","revenue"]
-- Order: any
-- Sample: [[1,370],[2,230]]
-- Extended: [[1,370],[2,230],[5,270],[8,120]]

SELECT first_month, sum(fee) AS revenue
FROM subs
JOIN (
    SELECT account AS member, min(start) AS first_month
    FROM subs
    GROUP BY account
) ON member = account
WHERE finish IS NULL
GROUP BY first_month;
