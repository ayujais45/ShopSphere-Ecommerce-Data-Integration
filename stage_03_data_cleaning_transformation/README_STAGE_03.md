# Stage 03 – Data Cleaning and Transformation

## Project Overview
This stage focuses on identifying and handling data quality issues in the consolidated Website and Mobile order dataset using Python and Pandas.

## Tasks Completed

### 1. Remove Confirmed Duplicates Using Business Keys
Checked potential duplicate orders using important business fields such as order, customer, product, and date details.

**Total Duplicate Records Identified: 22**

### 2. Standardize Mobile Numbers and Dates
Converted customer mobile numbers and order dates into consistent formats to reduce formatting differences.

### 3. Standardize Numeric Price and Quantity
Converted price and quantity columns into numeric data types to support accurate calculations and validations.

### 4. Handle Missing Customer References and Invalid Product References
Identified records with missing customer references and invalid product references for data quality checking.

- Missing Customer References: 15
- Invalid Product References: 6

### 5. Validate Payment Amounts Against Order Amounts
Compared payment amounts with corresponding order amounts to identify matching and mismatched payment records.

- Mismatched Payment Amounts: 31

### 6. Identify Missing Payment and Delivery Information
Checked orders for missing payment and delivery details.

- Missing Payment Records: 10
- Missing Delivery Records: 41

### 7. Prepare Data Quality Summary
Prepared a final data quality summary showing total orders and the identified data quality issues.

## Technologies Used
- Python
- Pandas
- CSV Datasets
- VS Code

## Data Quality Summary

| Data Quality Check | Total Issues |
|---|---:|
| Total Orders | 376 |
| Duplicate Records | 22 |
| Missing Customer References | 15 |
| Invalid Product References | 6 |
| Mismatched Payment Amounts | 31 |
| Missing Payment Records | 10 |
| Missing Delivery Records | 41 |

## Final Output
A data quality summary containing identified duplicates, missing references, invalid products, payment mismatches, and missing payment or delivery information.

## Project Files
- `stage_03_integration.py`
- Consolidated orders dataset
- Data quality summary
- Screenshots of execution output
