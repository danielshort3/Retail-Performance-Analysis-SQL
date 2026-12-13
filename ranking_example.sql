-- Run with SQLite. Invented records, independent of the historical database.
-- A count answers a different question from a sum of documented amounts.
WITH events(store, incident, confirmed_cents) AS (
  VALUES ('North', 1, 3000), ('North', 2, 1200), ('North', 3, NULL),
         ('South', 4, 25000), ('South', 5, 1900)
), totals AS (
  SELECT store, COUNT(DISTINCT incident) AS incidents,
         COUNT(confirmed_cents) AS documented,
         SUM(confirmed_cents) AS cents
  FROM events GROUP BY store
)
SELECT store, incidents, documented, cents / 100.0 AS confirmed_value,
       DENSE_RANK() OVER (ORDER BY incidents DESC) AS priority_by_count,
       DENSE_RANK() OVER (ORDER BY cents DESC) AS priority_by_value
FROM totals ORDER BY store;
