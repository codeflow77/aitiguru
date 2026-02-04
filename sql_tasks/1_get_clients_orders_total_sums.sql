SELECT
    c.name AS client_name,
    SUM(og.amount * g.price_per_unit) AS total_sum
FROM clients c
JOIN orders o ON o.client_id = c.id
JOIN orders_goods og ON og.order_id = o.id
JOIN goods g ON g.id = og.goods_id
GROUP BY c.id, c.name;

