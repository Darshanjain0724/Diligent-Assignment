-- E-commerce Report Query
-- Joins users, orders, order_items, products, and payments tables
-- Produces: user_name, product_name, quantity, total_amount, payment_status

SELECT 
    u.name AS user_name,
    p.product_name,
    oi.quantity,
    (oi.quantity * p.price) AS total_amount,
    pay.status AS payment_status
FROM 
    users u
    INNER JOIN orders o ON u.user_id = o.user_id
    INNER JOIN order_items oi ON o.order_id = oi.order_id
    INNER JOIN products p ON oi.product_id = p.product_id
    INNER JOIN payments pay ON o.order_id = pay.order_id
ORDER BY 
    u.name, o.order_id, p.product_name;

