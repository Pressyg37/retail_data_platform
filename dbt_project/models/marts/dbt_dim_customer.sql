{{ config(materialized='table') }}

SELECT
    MD5(c.customer_id::text) AS customer_key,
    c.customer_id,
    c.first_name,
    c.last_name,
    c.email,
    a.city,
    a.country

FROM {{ ref('stg_customers') }} c

LEFT JOIN LATERAL (
    SELECT
        city,
        country
    FROM {{ ref('stg_addresses') }}
    WHERE customer_id = c.customer_id
      AND is_default = TRUE
    ORDER BY address_id
    LIMIT 1
) a ON TRUE
