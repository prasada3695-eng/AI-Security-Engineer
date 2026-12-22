-- Run against the expense tracker database.
WITH monthly AS (
    SELECT substr(day, 1, 7) AS month, category, SUM(paise) AS total
    FROM expenses GROUP BY month, category
)
SELECT month, category, total / 100.0 AS amount,
       ROUND(100.0 * total / SUM(total) OVER (PARTITION BY month), 2) AS percentage,
       DENSE_RANK() OVER (PARTITION BY month ORDER BY total DESC) AS category_rank
FROM monthly ORDER BY month, category_rank;
