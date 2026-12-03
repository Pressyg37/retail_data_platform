
# Data Quality Report

## 1. Overview

This report documents data quality issues identified during the development of the Retail Sales Data Warehouse and the steps taken to address them.

## 2. Data Quality Issues and Treatments

| Data quality issue | Table/column | Treatment |
|---|---|---|
| Inconsistent text casing | orders.status | Applied TRIM() and LOWER() in the staging model |
| Inconsistent text formatting | customers.email | Applied TRIM() and LOWER() |
| Extra whitespace in text fields | customers, products, categories, addresses | Applied TRIM() in staging models |

## 3. Validation and Testing

Data quality was validated using dbt tests, including:

- not_null
- unique
- relationships
- accepted_values

The staging tests completed successfully, with 0 errors.

## 4. Payment Reference Validation

A payment reference seed was created using the observed payment methods and statuses.

- Payment methods: bank_transfer, card, pay_on_delivery, ussd, wallet.
- Payment statuses: failed, pending, refunded, successful.

The seed contains 20 valid combinations.

## 5. Conclusion

The staging layer standardizes selected text fields, while dbt tests validate uniqueness, completeness, relationships and accepted values. These checks improve the reliability of data entering the analytics layer.
