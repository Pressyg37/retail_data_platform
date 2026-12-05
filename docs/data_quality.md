# Data Quality Report

## 1. Overview

This report documents data quality issues identified during the development of the Retail Sales Data Warehouse and the steps taken to address them.

## 2. Data Quality Issues and Treatments

| Data quality issue | Table/column | Treatment |
|---|---|---|
| Inconsistent text casing | orders.status | Applied `TRIM()` and `LOWER()` in the staging model |
| Inconsistent text formatting | customers.email | Applied `TRIM()` and `LOWER()` |
| Extra whitespace in text fields | customers, products, categories, addresses | Applied `TRIM()` in staging models |
| Missing payment timestamps | payments.paid_at | Used `COALESCE(paid_at, created_at)` to provide a fallback payment event date |
| Payment records linked to orders | payments.order_id | Validated that all 1,583 payment records matched existing orders |
| Multiple payment transactions for an order | payments.order_id | Retained individual payment records rather than assuming one payment per order |

## 3. Validation and Testing

Data quality was validated using dbt tests, including:

- `not_null`
- `unique`
- `relationships`
- `accepted_values`

The initial full dbt test suite completed successfully:

- Tests passed: 33
- Errors: 0
- Warnings: 0

Following the addition of `dbt_fact_payments`, payment-specific tests were executed:

- Tests passed: 9
- Errors: 0
- Warnings: 0

The payment fact table was also checked for completeness and uniqueness:

- Total payment records: 1,583
- Unique payment IDs: 1,583
- Missing customer keys: 0
- Missing payment date keys: 0

**Note:** The full dbt test suite must be executed again to establish the updated overall test result.

## 4. Payment Reference Validation

A payment reference seed was created using the observed payment methods and statuses.

- Payment methods: `bank_transfer`, `card`, `pay_on_delivery`, `ussd`, `wallet`.
- Payment statuses: `failed`, `pending`, `refunded`, `successful`.
- Total valid combinations: 20.

The seed was successfully loaded with 20 records.

## 5. Conclusion

The staging layer standardizes selected text fields, while dbt tests validate uniqueness, completeness, relationships and accepted values. Additional payment validations confirm that payment records are uniquely identified and linked to valid customer and date keys.

These checks improve the reliability and consistency of data entering the analytics layer.