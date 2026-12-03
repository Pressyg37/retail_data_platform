{{ config(materialized='view') }}

SELECT
    c.category_name,
    SUM(oi.quantity) AS units_sold,
    SUM(oi.quantity * oi.unit_price) AS gross_sales_amount,
    SUM(
        oi.quantity * oi.unit_price
        * COALESCE(oi.discount_pct, 0) / 100.0
    ) AS discount_amount,
    SUM(
        oi.quantity * oi.unit_price
        * (1 - COALESCE(oi.discount_pct, 0) / 100.0)
    ) AS net_sales_amount

FROM {{ ref('stg_order_items') }} oi

JOIN {{ ref('stg_orders') }} o
    ON oi.order_id = o.order_id

JOIN {{ ref('stg_products') }} p
    ON oi.product_id = p.product_id

JOIN {{ ref('stg_categories') }} c
    ON p.category_id = c.category_id

GROUP BY
    c.category_name
