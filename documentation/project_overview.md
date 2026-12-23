# ShopSphere – E-Commerce Data Integration Platform

## 1. Project Introduction

ShopSphere is an E-Commerce Data Integration Platform designed to combine data collected from multiple business sources into a centralized and structured system.

The platform works with website orders, mobile application orders, customer information, product details, payment transactions, and delivery information.

The project aims to improve data consistency, quality, accessibility, and business reporting through a structured data integration process.

## 2. Problem Statement

E-commerce businesses often maintain data across multiple systems. Website orders and mobile application orders may use different field names and data formats. Customer, product, payment, and delivery information may also be stored separately.

This creates challenges such as:
- Inconsistent data formats.
- Missing values and duplicate records.
- Difficulty combining information from different sources.
- Challenges in tracking orders and payments.
- Limited access to consolidated business insights.

ShopSphere addresses these challenges through a centralized data integration workflow.

## 3. Project Objectives

- Collect and analyse data from six source datasets.
- Identify missing values, duplicate records, and inconsistencies.
- Map corresponding fields across different data sources.
- Clean and transform the source data.
- Store integrated data in a centralized MySQL database.
- Perform SQL-based business analysis.
- Reconcile order and payment information.
- Present business insights through a management dashboard.

## 4. Source Datasets

The project uses the following six datasets:

| Dataset | Description |
|---|---|
| Website Orders | Orders received through the e-commerce website |
| Mobile Application Orders | Orders received through the mobile application |
| Customer Master | Customer details and contact information |
| Product Master | Product names, categories, brands, and prices |
| Payment Transactions | Payment details and transaction statuses |
| Delivery Information | Dispatch, delivery, and courier details |

## 5. Project Workflow

The project is divided into seven stages:

1. **Stage 01 – Source Data Discovery:** Load and profile the source datasets.
2. **Stage 02 – Data Mapping and Integration:** Identify corresponding fields and integrate data from different sources.
3. **Stage 03 – Data Cleaning and Transformation:** Handle missing values, duplicates, and inconsistent data.
4. **Stage 04 – Database Development:** Store the processed datasets in a centralized MySQL database.
5. **Stage 05 – Business Analysis:** Perform SQL queries to generate business insights.
6. **Stage 06 – Order Reconciliation:** Compare order, payment, and delivery records to identify mismatches.
7. **Stage 07 – Management Dashboard:** Present important business information through visual reports.

## 6. Technologies Used

- Python
- Pandas
- NumPy
- MySQL
- MySQL Workbench
- SQL
- Visual Studio Code
- Git and GitHub

## 7. Expected Outcomes

The project is expected to produce:

- A structured and integrated e-commerce dataset.
- Improved data quality and consistency.
- A centralized MySQL database.
- SQL-based business analysis reports.
- Order and payment reconciliation results.
- A management dashboard for business monitoring.

## 8. Conclusion

ShopSphere demonstrates how data from multiple e-commerce sources can be discovered, integrated, cleaned, stored, analysed, and presented through a structured data engineering workflow.

The platform aims to provide a reliable foundation for centralized data management and informed business decision-making.