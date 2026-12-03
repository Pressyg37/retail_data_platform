{{ config(materialized='table') }}

SELECT
    TO_CHAR(date_value, 'YYYYMMDD')::INTEGER AS date_key,
    date_value::DATE AS full_date,
    EXTRACT(YEAR FROM date_value)::INTEGER AS year,
    EXTRACT(MONTH FROM date_value)::INTEGER AS month,
    EXTRACT(DAY FROM date_value)::INTEGER AS day

FROM GENERATE_SERIES(
    DATE '2026-01-01',
    DATE '2027-12-31',
    INTERVAL '1 day'
) AS date_value