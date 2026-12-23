# Stage 02 – Data Mapping and Integration

## Project Overview
This stage focuses on mapping and integrating Website and Mobile Application order datasets into a unified dataset using Python and Pandas.

## Tasks Completed

### 1. Dataset Loading and Record Counts
Loaded the Website Orders, Mobile Orders, Customers, Products, Payments, and Deliveries datasets and verified their record counts.

### 2. Map Website and Mobile Order IDs
Mapped website and mobile order IDs into a common order identifier to maintain consistency across both platforms.

### 3. Map Product IDs and Item Codes
Mapped website product IDs and mobile item codes to a common product reference.

### 4. Match Mobile Customers
Matched mobile customer records with customer information using available details such as mobile numbers.

### 5. Standardize Order Dates and Prices
Converted order dates and price values into a consistent format.

### 6. Combine Website and Mobile Orders
Integrated website and mobile orders into a single consolidated dataset.

### 7. Add Source System Column
Added a `source_system` column to identify whether an order originated from the Website or Mobile application.

## Technologies Used
- Python
- Pandas
- CSV Datasets
- VS Code

## Final Output
A consolidated dataset containing unified order identifiers, customer references, product references, standardized dates and prices, and source system information.

**Total Unified Orders: 376**

## Project Files
- `stage_02_integration.py`
- Input CSV datasets
- Consolidated orders dataset
