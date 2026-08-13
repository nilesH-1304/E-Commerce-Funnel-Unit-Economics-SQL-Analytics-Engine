-- Query 3: Unit Economics & Commercial KPIs
SELECT
    COUNT(DISTINCT user_id) AS total_visitors,
    COUNT(DISTINCT CASE WHEN event_type = 'purchase' THEN user_id END) AS total_buyers,
    ROUND(SUM(CASE WHEN event_type = 'purchase' THEN amount ELSE 0 END), 2) AS gross_revenue,
    ROUND(
        SUM(CASE WHEN event_type = 'purchase' THEN amount ELSE 0 END) /
        NULLIF(COUNT(CASE WHEN event_type = 'purchase' THEN 1 END), 0), 2
    ) AS average_order_value_aov,
    ROUND(
        SUM(CASE WHEN event_type = 'purchase' THEN amount ELSE 0 END) /
        NULLIF(COUNT(DISTINCT user_id), 0), 2
    ) AS revenue_per_visitor_rpv
FROM raw_user_events;