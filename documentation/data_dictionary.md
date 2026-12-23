# ShopSphere – Data Dictionary

## 1. Introduction

This document describes the structure, columns, and purpose of the six source datasets used in the ShopSphere E-Commerce Data Integration Platform.

It serves as a reference for data discovery, mapping, cleaning, integration, and database development.

## 2. Website Orders

**File:** `01_website_orders.csv`

| Column | Description |
|---|---|
| website_order_id | Unique identifier assigned to a website order |
| customer_id | Identifier of the customer who placed the order |
| product_id | Identifier of the ordered product |
| order_date | Date on which the order was placed |
| quantity | Number of product units ordered |
| unit_price | Price per unit of the product |
| order_status | Current status of the order |

## 3. Mobile Application Orders

**File:** `02_mobile_application_orders.csv`

| Column | Description |
|---|---|
| mobile_order_id | Identifier assigned to a mobile application order |
| customer_mobile | Mobile number associated with the customer |
| item_code | Identifier of the ordered product |
| purchase_date | Date on which the purchase was made |
| item_quantity | Number of units purchased |
| selling_price | Selling price per unit |
| status | Current status of the order |

## 4. Customer Master

**File:** `03_customer_master.csv`

| Column | Description |
|---|---|
| customer_id | Unique identifier of a customer |
| customer_name | Full name of the customer |
| email | Customer's email address |
| mobile_number | Customer's mobile number |
| city | Customer's city |
| registration_date | Date on which the customer registered |

## 5. Product Master

**File:** `04_product_master.csv`

| Column | Description |
|---|---|
| product_id | Unique identifier of a product |
| product_name | Name of the product |
| category | Product category |
| brand | Brand associated with the product |
| unit_price | Listed price per unit |
| stock_quantity | Available stock quantity |

## 6. Payment Transactions

**File:** `05_payment_transactions.csv`

| Column | Description |
|---|---|
| payment_id | Identifier of a payment transaction |
| order_reference | Reference to the associated order |
| payment_date | Date of the payment |
| payment_method | Method used to make the payment |
| payment_amount | Amount paid |
| payment_status | Current payment status |

## 7. Delivery Information

**File:** `06_delivery_information.csv`

| Column | Description |
|---|---|
| delivery_id | Unique identifier of a delivery record |
| order_reference | Reference to the associated order |
| courier_partner | Name of the courier service provider |
| dispatch_date | Date on which the order was dispatched |
| delivery_date | Date on which the order was delivered |
| delivery_status | Current delivery status |

## 8. Common Field Mapping

The following fields represent corresponding information in the website and mobile application order datasets.

| Website Orders | Mobile Application Orders |
|---|---|
| website_order_id | mobile_order_id |
| customer_id | customer_mobile |
| product_id | item_code |
| order_date | purchase_date |
| quantity | item_quantity |
| unit_price | selling_price |
| order_status | status |

**Note:** The customer fields use different identifiers: `customer_id` and `customer_mobile`. They should not be treated as directly equivalent values. Customer Master should be used to establish the appropriate customer mapping.

## 9. Key Relationships

Potential relationships between datasets include:

- Website Orders and Customer Master: `customer_id`
- Website Orders and Product Master: `product_id`
- Mobile Orders and Customer Master: `customer_mobile` mapped against `mobile_number`
- Mobile Orders and Product Master: `item_code` mapped against `product_id`
- Payment Transactions and Orders: `order_reference`
- Delivery Information and Orders: `order_reference`

The actual relationships and uniqueness constraints must be validated during integration and database development.

## 10. Conclusion

This data dictionary provides a reference for understanding the six source datasets and their attributes. It supports consistent field mapping, data transformation, and database design throughout the ShopSphere project.