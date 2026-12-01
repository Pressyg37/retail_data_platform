
# Data Warehouse Design

## Fact Table: fact_order_items

### Grain
One row represents one individual product item
within a customer order.

### Measures
- Quantity
- Unit price
- Discount percentage
- Gross amount
- Discount amount
- Net sales amount

### Dimensions
- dim_customer
- dim_product
- dim_date
- dim_address
