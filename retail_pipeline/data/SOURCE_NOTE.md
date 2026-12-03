# RetailPulse Capstone Dataset — Source Note

This is a synthetic e-commerce dataset created for educational data-analysis practice.
It does not represent a real company, customer base, or market.

## Files

- `customers.csv` — one intended row per customer
- `products.csv` — one intended row per product
- `orders.csv` — one intended row per order
- `order_items.csv` — one intended row per product line within an order
- `payments.csv` — payment records; an order may have more than one payment row

## Intended relationships

- `orders.customer_id` -> `customers.customer_id`
- `order_items.order_id` -> `orders.order_id`
- `order_items.product_id` -> `products.product_id`
- `payments.order_id` -> `orders.order_id`

## Business context

- Currency: USD
- Main order period: 2023–2025
- `products.unit_price` is the catalogue/default selling price.
- `products.unit_cost` is the approximate cost to the business per unit.
- `order_items.unit_price` is the actual selling price per unit recorded for that line.
- Revenue and gross profit should be defined carefully with respect to order status.

## Important

The raw CSVs are intentionally imperfect. Treat them as source data: inspect, validate, clean, and document decisions before analysis. The exact locations and counts of planted quality issues are intentionally not provided.
