CREATE OR REPLACE VIEW top_5_sold_goods_last_month AS
SELECT
    g.name AS goods_name,
    root_cat.name AS root_category,
    SUM(og.amount) AS total_sold_amount
FROM orders o
JOIN orders_goods og ON og.order_id = o.id
JOIN goods g ON g.id = og.goods_id
JOIN categories c ON c.id = g.category_id
JOIN categories root_cat
    ON root_cat.id = c.id
    OR root_cat.id = c.parent_category_id
WHERE
    o.status = 'completed'
    AND o.created_at >= date_trunc('month', CURRENT_DATE - INTERVAL '1 month')
    AND o.created_at < date_trunc('month', CURRENT_DATE)
    AND root_cat.parent_category_id IS NULL
GROUP BY g.name, root_cat.name
ORDER BY total_sold_amount DESC
LIMIT 5;

