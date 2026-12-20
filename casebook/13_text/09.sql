-- Task: Count contacts per lowercase email domain, omitting missing handles
-- Columns: ["domain","people"]
-- Order: any
-- Sample: [["demo.test",2],["example.org",2],["sample.org",1]]
-- Extended: [["demo.test",3],["example.org",3],["sample.org",1]]

SELECT lower(substr(handle, instr(handle, '@') + 1)) AS domain, count(*) AS people
FROM contacts
WHERE handle IS NOT NULL
GROUP BY domain;
