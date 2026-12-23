# ShopSphere – System Architecture

## 1. Introduction

The ShopSphere E-Commerce Data Integration Platform follows a structured data processing architecture. It collects information from multiple e-commerce sources, processes and integrates the data, stores it in a centralized database, and presents business insights through a management dashboard.

## 2. Source Data Layer

The platform uses six source datasets:

1. Website Orders
2. Mobile Application Orders
3. Customer Master
4. Product Master
5. Payment Transactions
6. Delivery Information

These datasets are stored as CSV files in the `data/raw/` directory.

## 3. Data Processing Architecture

### Stage 01 – Source Data Discovery

- Loads all six source datasets using Python and Pandas.
- Analyses record counts, columns, and data types.
- Identifies missing values and duplicate records.
- Compares website and mobile order structures.
- Identifies potential business keys.

### Stage 02 – Data Mapping and Integration

- Maps corresponding fields across source datasets.
- Establishes common data structures.
- Integrates website and mobile application order information.

### Stage 03 – Data Cleaning and Transformation

- Handles missing values.
- Removes or manages duplicate records.
- Standardizes data formats.
- Prepares datasets for database loading.

### Stage 04 – Database Development

- Creates a centralized MySQL database.
- Defines tables and relationships.
- Loads the processed datasets into database tables.

### Stage 05 – Business Analysis

- Executes SQL queries.
- Analyses sales, orders, products, and customer information.
- Generates business reports.

### Stage 06 – Order Reconciliation

- Compares order and payment information.
- Examines delivery records.
- Identifies mismatches and inconsistent transactions.

### Stage 07 – Management Dashboard

- Presents important business metrics.
- Displays sales and order performance.
- Provides visual summaries for management decision-making.

## 4. Data Flow

The overall data flow is:

**Source CSV Files → Source Discovery → Data Mapping and Integration → Data Cleaning and Transformation → MySQL Database → Business Analysis → Order Reconciliation → Management Dashboard**

## 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and automation |
| Pandas | Dataset loading and analysis |
| NumPy | Numerical operations |
| MySQL | Centralized data storage |
| SQL | Business analysis and reconciliation |
| MySQL Workbench | Database management |
| Visual Studio Code | Development environment |
| Git and GitHub | Version control and collaboration |

## 6. Expected Architecture Outcome

The architecture provides a systematic approach to managing data from different e-commerce sources. It supports data integration, improved data quality, centralized storage, business analysis, and reporting.


## 7. Conclusion

The ShopSphere architecture establishes a complete workflow for transforming separate e-commerce datasets into a consolidated source of business information. Each stage contributes to the overall data integration process and supports the final management dashboard.

## Overall System Architecture

The following diagram illustrates the complete ShopSphere data integration workflow, from the six original source datasets to the final management dashboard.

```mermaid
flowchart TD
    A[Website Orders CSV]
    B[Mobile Application Orders CSV]
    C[Customer Master CSV]
    D[Product Master CSV]
    E[Payment Transactions CSV]
    F[Delivery Information CSV]

    A --> G[Stage 01: Source Data Discovery]
    B --> G
    C --> G
    D --> G
    E --> G
    F --> G

    G --> H[Stage 02: Data Mapping and Integration]
    H --> I[Stage 03: Data Cleaning and Transformation]
    I --> J[Final Integrated Datasets]
    J --> K[Stage 04: MySQL Database Development]
    K --> L[Stage 05: SQL Business Analysis]
    L --> M[Stage 06: Order Reconciliation]
    M --> N[Stage 07: Management Dashboard]

    style G fill:#dbeafe,stroke:#2563eb,color:#111827
    style J fill:#dcfce7,stroke:#16a34a,color:#111827
    style N fill:#dcfce7,stroke:#16a34a,color:#111827
```

### Architecture Explanation

1. **Source Data:** Six original CSV datasets provide the input.
2. **Stage 01:** Examines the datasets and identifies data quality issues.
3. **Stage 02:** Maps corresponding fields and integrates data from different sources.
4. **Stage 03:** Cleans and transforms the integrated datasets.
5. **Final Datasets:** Stores the consolidated and cleaned CSV outputs.
6. **Stage 04:** Loads the final datasets into MySQL.
7. **Stage 05:** Performs SQL-based business analysis.
8. **Stage 06:** Reconciles order, payment, and delivery information.
9. **Stage 07:** Displays business insights through a management dashboard.