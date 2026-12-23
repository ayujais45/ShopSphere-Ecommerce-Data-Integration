# Stage 01 – Source Data Discovery and Profiling

## 1. Introduction

Stage 01 focuses on discovering and understanding the source datasets provided for the ShopSphere E-Commerce Data Integration Platform. Six datasets from different business sources were examined using Python and Pandas.

## 2. Objectives

- Load all six source datasets.
- Identify record counts, columns, and data types.
- Analyse missing values.
- Identify duplicate records.
- Compare website and mobile application order structures.
- Identify potential business keys and common fields.

## 3. Tools and Technologies

- Python
- Pandas
- Visual Studio Code
- CSV datasets

## 4. Dataset Summary

| Dataset | Records | Columns |
|---|---:|---:|
| Website Orders | 206 | 7 |
| Mobile Application Orders | 170 | 7 |
| Customer Master | 105 | 6 |
| Product Master | 30 | 6 |
| Payment Transactions | 365 | 6 |
| Delivery Information | 324 | 6 |
| **Total** | **1,200** | **38** |

All six datasets were loaded successfully.

## 5. Missing Value Analysis

| Dataset | Column | Missing Values |
|---|---|---:|
| Website Orders | customer_id | 4 |
| Mobile Application Orders | customer_mobile | 2 |
| Mobile Application Orders | selling_price | 2 |
| Delivery Information | dispatch_date | 21 |
| Delivery Information | delivery_date | 65 |

A total of 94 missing values were identified across the reported columns.

## 6. Duplicate Record Analysis

| Dataset | Duplicate Rows |
|---|---:|
| Website Orders | 6 |
| Mobile Application Orders | 5 |
| Customer Master | 0 |
| Product Master | 0 |
| Payment Transactions | 4 |
| Delivery Information | 0 |
| **Total** | **15** |

Duplicate records were identified in the website orders, mobile application orders, and payment transactions datasets.

## 7. Website and Mobile Order Structure Comparison

The following corresponding fields were identified:

| Website Orders | Mobile Application Orders |
|---|---|
| website_order_id | mobile_order_id |
| customer_id | customer_mobile |
| product_id | item_code |
| order_date | purchase_date |
| quantity | item_quantity |
| unit_price | selling_price |
| order_status | status |

These field mappings can be used during the integration stage to establish a common order structure.

## 8. Business Key Identification

Potential business keys and common reference fields were identified across the datasets.

- Website Orders: website_order_id, customer_id, product_id
- Mobile Application Orders: mobile_order_id, customer_mobile, item_code
- Customer Master: customer_id, mobile_number, email
- Product Master: product_id
- Payment Transactions: payment_id, order_reference
- Delivery Information: delivery_id, order_reference

The uniqueness of identifier fields and the repeated occurrence of reference fields should be validated before integration. Repeated foreign-key values may be expected.

## 9. Key Observations

- All six source datasets were successfully loaded.
- Website Orders and Mobile Application Orders have different field names but contain corresponding business information.
- Missing values were found in customer references, selling prices, and delivery dates.
- Duplicate rows were found in three datasets.
- Customer Master and Product Master contain no duplicate full rows.
- Common business fields were identified for future data integration.

## 10. Conclusion

Stage 01 successfully completed source data discovery and profiling for the ShopSphere project. The record counts, column information, missing values, duplicate records, and corresponding order fields were identified.

The profiling results provide a foundation for Stage 02 data mapping and integration and Stage 03 data cleaning and transformation.