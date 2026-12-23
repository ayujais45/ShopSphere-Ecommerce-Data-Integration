# ShopSphere – Project Execution Guide

## 1. Introduction

This guide explains the basic setup and execution process for the ShopSphere E-Commerce Data Integration Platform.

## 2. Prerequisites

Install the following software before running the project:

- Python 3.x
- Visual Studio Code
- MySQL Server
- MySQL Workbench
- Git

## 3. Project Setup

### Step 1: Clone the Repository

Open PowerShell or the VS Code terminal and execute:

```bash
git clone <GitHub-Repository-URL>
```

Navigate into the project directory:

```bash
cd ShopSphere-Ecommerce-Data-Integration
```

### Step 2: Install Python Dependencies

Install the required Python libraries:

```bash
pip install -r requirements.txt
```

### Step 3: Verify Source Datasets

Ensure that all six original CSV files are available inside:

```text
data/raw/
```

The expected files are:

- 01_website_orders.csv
- 02_mobile_application_orders.csv
- 03_customer_master.csv
- 04_product_master.csv
- 05_payment_transactions.csv
- 06_delivery_information.csv

## 4. Stage 01 – Source Data Discovery

Stage 01 loads and profiles all six source datasets using Python and Pandas.

Run the following command from the project root:

```bash
python stage_01_source_discovery/scripts/stage_01_source_discovery.py
```

The script generates the following reports:

- dataset_summary.csv
- column_profile.csv
- missing_values_report.csv
- duplicate_records_report.csv
- order_structure_comparison.csv
- business_keys_report.csv
- source_data_profiling_report.txt

Reports are saved in:

```text
stage_01_source_discovery/reports/
```

The processed dataset summary is saved in:

```text
data/processed/stage_01/
```

## 5. Stages 02–07

The remaining stages are implemented separately as part of the team project.

Their execution instructions, dependencies, database configuration, and required inputs should be updated here after their implementation is completed.

| Stage | Activity |
|---|---|
| Stage 02 | Data Mapping and Integration |
| Stage 03 | Data Cleaning and Transformation |
| Stage 04 | MySQL Database Development |
| Stage 05 | SQL Business Analysis |
| Stage 06 | Order Reconciliation |
| Stage 07 | Management Dashboard |

Refer to the README and documentation inside each stage folder for its specific execution instructions.

## 6. Database Setup

MySQL Server and MySQL Workbench are used for centralized database development.

The database schema, table creation scripts, and data-loading instructions will be documented under:

```text
stage_04_database_development/
```

Use the database scripts and configuration provided by the team after Stage 04 is completed.

## 7. Output Locations

| Folder | Purpose |
|---|---|
| data/raw/ | Original source datasets |
| data/processed/ | Intermediate processing outputs |
| data/final/ | Final integrated and cleaned datasets |
| stage_01_source_discovery/reports/ | Source profiling reports |
| screenshots/ | Project execution screenshots |
| documentation/ | Common project documentation |

## 8. Important Notes

- Keep the original source datasets unchanged.
- Install the dependencies before running Python scripts.
- Execute commands from the main project directory unless otherwise specified.
- Follow the execution instructions provided for each stage.
- Do not store database passwords or API credentials in the repository.

## 9. Conclusion

This guide provides the initial setup and execution instructions for the ShopSphere project. It will be updated as the remaining project stages are implemented and integrated.