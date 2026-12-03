{{ config(materialized='table') }}

SELECT
    MD5(p.product_id::text) AS product_key,
    p.product_id,
    p.product_name,
    p.sku,
    c.category_name,
    p.unit_price,
    p.cost_price

FROM {{ ref('stg_products') }} p

LEFT JOIN {{ ref('stg_categories') }} c
    ON p.category_id = c.category_id