
# ShopSphere – System Architecture and Project Workflow

## 1. Introduction

The ShopSphere E-Commerce Data Integration Platform follows a structured data processing architecture to integrate information from multiple e-commerce sources.

The platform collects data from website orders, mobile application orders, customer records, product records, payment transactions, and delivery information. These datasets are discovered, mapped, cleaned, integrated, and stored in a centralized MySQL database for business analysis and reporting.

## 2. Overall System Architecture

The following diagram illustrates the complete ShopSphere data integration workflow, from the six original source datasets to the final management dashboard.

```mermaid
flowchart TD

    subgraph SOURCE["SOURCE DATA LAYER"]
        A["Website Orders CSV"]
        B["Mobile Application Orders CSV"]
        C["Customer Master CSV"]
        D["Product Master CSV"]
        E["Payment Transactions CSV"]
        F["Delivery Information CSV"]
    end

    A --> RAW["DATA RAW<br/>Original CSV Files"]
    B --> RAW
    C --> RAW
    D --> RAW
    E --> RAW
    F --> RAW

    RAW --> S1["STAGE 01<br/>Source Data Discovery<br/>Python and Pandas"]

    S1 --> S2["STAGE 02<br/>Data Mapping and Integration"]

    S2 --> S3["STAGE 03<br/>Data Cleaning and Transformation"]

    S3 --> PROC["DATA PROCESSED<br/>Intermediate Processing Outputs"]

    PROC --> FINAL["DATA FINAL<br/>Unified and Validated Datasets"]

    FINAL --> S4["STAGE 04<br/>MySQL Database Development"]

    S4 --> S5["STAGE 05<br/>Business Analysis using SQL"]

    S5 --> S6["STAGE 06<br/>Order Reconciliation"]

    S6 --> S7["STAGE 07<br/>Management Dashboard"]

    style SOURCE fill:#e0f2fe,stroke:#0284c7,color:#111827
    style RAW fill:#f1f5f9,stroke:#64748b,color:#111827
    style S1 fill:#dbeafe,stroke:#2563eb,color:#111827
    style S2 fill:#dbeafe,stroke:#2563eb,color:#111827
    style S3 fill:#dbeafe,stroke:#2563eb,color:#111827
    style PROC fill:#fef3c7,stroke:#d97706,color:#111827
    style FINAL fill:#dcfce7,stroke:#16a34a,color:#111827
    style S4 fill:#fef3c7,stroke:#d97706,color:#111827
    style S5 fill:#ede9fe,stroke:#7c3aed,color:#111827
    style S6 fill:#ede9fe,stroke:#7c3aed,color:#111827
    style S7 fill:#dcfce7,stroke:#16a34a,color:#111827
```

## 3. Source Data Layer

The platform uses six source datasets:

1. Website Orders
2. Mobile Application Orders
3. Customer Master
4. Product Master
5. Payment Transactions
6. Delivery Information

All original CSV files are stored in the `data/raw/` directory. These files are preserved as source inputs for the subsequent processing stages.

## 4. Data Processing Architecture

### Stage 01 – Source Data Discovery

This stage examines the structure and quality of all six source datasets.

Activities:
- Loads all six datasets using Python and Pandas.
- Identifies record counts, columns, and data types.
- Analyses missing values.
- Identifies duplicate records.
- Compares website and mobile application order structures.
- Identifies potential business keys and common fields.

**Output:** Source data profiling reports and dataset summary.

### Stage 02 – Data Mapping and Integration

This stage establishes corresponding fields and relationships across the source datasets.

Activities:
- Examines source dataset structures.
- Maps corresponding fields between website and mobile orders.
- Identifies common business attributes.
- Integrates relevant information from different sources.

**Output:** Mapped and integrated datasets.

### Stage 03 – Data Cleaning and Transformation

This stage improves data quality and prepares the integrated information for database storage.

Activities:
- Handles missing values.
- Identifies and manages duplicate records.
- Standardizes column names and data formats.
- Validates records and data consistency.
- Prepares datasets for final integration.

**Output:** Cleaned and transformed datasets.

## 5. Data Storage Architecture

The project uses three main data directories.

| Directory | Purpose |
|---|---|
| `data/raw/` | Stores the six original source CSV files. |
| `data/processed/` | Stores intermediate outputs generated during processing stages. |
| `data/final/` | Stores consolidated and validated datasets ready for database loading. |

The original source files are preserved in the raw directory, while processed and final datasets are generated during the integration and transformation stages.

## 6. Database Development

### Stage 04 – MySQL Database Development

The cleaned and finalized datasets are loaded into a centralized MySQL database.

Activities:
- Creates the project database.
- Defines database tables and relationships.
- Loads finalized datasets into the respective tables.
- Verifies the loaded records.

**Output:** Centralized e-commerce database.

## 7. Business Analysis and Reconciliation

### Stage 05 – Business Analysis

SQL queries are used to examine business performance and generate useful insights.

Activities:
- Analyses order and sales information.
- Examines product and category performance.
- Studies customer-related information.
- Generates business reports using SQL.

**Output:** Business analysis results and SQL reports.

### Stage 06 – Order Reconciliation

This stage examines the consistency of order, payment, and delivery information.

Activities:
- Compares order and payment records.
- Verifies payment information.
- Examines delivery records and statuses.
- Identifies mismatches and inconsistent transactions.

**Output:** Order reconciliation results and exception reports.

## 8. Management Dashboard

### Stage 07 – Management Dashboard

The final stage presents processed business information in a visual format.

Activities:
- Displays important business metrics.
- Presents sales and order performance.
- Shows relevant product and customer insights.
- Provides visual summaries for management decision-making.

**Output:** Management dashboard and visual reports.

## 9. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and automation |
| Pandas | Dataset loading, profiling, and manipulation |
| NumPy | Numerical operations where required |
| MySQL | Centralized data storage |
| SQL | Business analysis and reconciliation |
| MySQL Workbench | Database development and management |
| Visual Studio Code | Development environment |
| Git | Version control |
| GitHub | Source code management and collaboration |

## 10. Overall Data Flow

The complete project workflow can be summarized as:

**Six Source Datasets → Raw Data Storage → Source Data Discovery → Data Mapping and Integration → Data Cleaning and Transformation → Processed and Final Datasets → MySQL Database → Business Analysis → Order Reconciliation → Management Dashboard**

## 11. Expected Architecture Outcome

The ShopSphere architecture provides a systematic approach to integrating data from multiple e-commerce sources.

It supports:

- Structured source data discovery.
- Consistent data mapping and integration.
- Improved data quality.
- Centralized database storage.
- SQL-based business analysis.
- Order, payment, and delivery reconciliation.
- Management reporting and visualization.

## 12. Conclusion

The ShopSphere System Architecture establishes an end-to-end workflow for transforming separate e-commerce source datasets into consolidated business information.

Each of the seven stages contributes to the overall data integration process, from initial source data discovery to final management dashboard generation. The architecture provides a structured foundation for reliable data processing, centralized storage, and business decision-making.
