
import pandas as pd
import os

# ============================================================
# SHOPSPHERE - E-COMMERCE DATA INTEGRATION
# STAGE 01 - SOURCE DATA DISCOVERY
# ============================================================

print("=" * 70)
print("SHOPSPHERE E-COMMERCE DATA INTEGRATION")
print("STAGE 01 - SOURCE DATA DISCOVERY")
print("=" * 70)

# 1. DEFINE PROJECT PATHS

BASE_DIR = os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
))

RAW_DIR = os.path.join(BASE_DIR, "data", "raw")

REPORT_DIR = os.path.join(
    BASE_DIR,
    "stage_01_source_discovery",
    "reports"
)

os.makedirs(REPORT_DIR, exist_ok=True)

# 2. DEFINE SOURCE DATASETS

datasets = {
    "Website Orders": "01_website_orders.csv",
    "Mobile Application Orders": "02_mobile_application_orders.csv",
    "Customer Master": "03_customer_master.csv",
    "Product Master": "04_product_master.csv",
    "Payment Transactions": "05_payment_transactions.csv",
    "Delivery Information": "06_delivery_information.csv"
}

loaded_data = {}

dataset_summary = []
column_profile = []
missing_report = []
duplicate_report = []
business_key_report = []

# 3. LOAD DATASETS

print("\nSTEP 1: LOADING SOURCE DATASETS")
print("-" * 70)

for dataset_name, filename in datasets.items():

    file_path = os.path.join(RAW_DIR, filename)

    if not os.path.exists(file_path):
        print(f"[MISSING] {filename}")
        continue

    try:
        df = pd.read_csv(file_path)

        # Remove accidental spaces around column names
        df.columns = df.columns.str.strip()

        loaded_data[dataset_name] = df

        print(f"\n[LOADED] {dataset_name}")
        print("Filename:", filename)
        print("Total records:", len(df))
        print("Total columns:", len(df.columns))

        # 4. DATASET SUMMARY

        dataset_summary.append({
            "Dataset": dataset_name,
            "Filename": filename,
            "Total Records": len(df),
            "Total Columns": len(df.columns)
        })

        # 5. COLUMN AND DATA TYPE PROFILING

        for column in df.columns:

            column_profile.append({
                "Dataset": dataset_name,
                "Column": column,
                "Data Type": str(df[column].dtype),
                "Non Null Count": int(df[column].count())
            })

        # 6. MISSING VALUE ANALYSIS

        for column in df.columns:

            missing_count = int(df[column].isna().sum())

            missing_report.append({
                "Dataset": dataset_name,
                "Column": column,
                "Missing Values": missing_count,
                "Missing Percentage": round(
                    (missing_count / len(df) * 100), 2
                ) if len(df) else 0
            })

        # 7. DUPLICATE RECORD ANALYSIS

        duplicate_count = int(df.duplicated().sum())

        duplicate_report.append({
            "Dataset": dataset_name,
            "Total Records": len(df),
            "Duplicate Records": duplicate_count,
            "Unique Rows": len(df) - duplicate_count
        })

    except Exception as error:
        print(f"[ERROR] Could not load {filename}: {error}")


# 8. WEBSITE AND MOBILE ORDER STRUCTURE COMPARISON

print("\n" + "=" * 70)
print("STEP 2: WEBSITE VS MOBILE ORDER COMPARISON")
print("=" * 70)

comparison = []

website_mobile_mapping = {
    "website_order_id": "mobile_order_id",
    "customer_id": "customer_mobile",
    "product_id": "item_code",
    "order_date": "purchase_date",
    "quantity": "item_quantity",
    "unit_price": "selling_price",
    "order_status": "status"
}

website = loaded_data.get("Website Orders")
mobile = loaded_data.get("Mobile Application Orders")

if website is not None and mobile is not None:

    website_columns = {
        column.lower(): column for column in website.columns
    }

    mobile_columns = {
        column.lower(): column for column in mobile.columns
    }

    for website_column, mobile_column in website_mobile_mapping.items():

        website_found = website_column in website_columns
        mobile_found = mobile_column in mobile_columns

        comparison.append({
            "Website Column": website_column,
            "Mobile Column": mobile_column,
            "Website Available": website_found,
            "Mobile Available": mobile_found,
            "Mapping Status": (
                "Available in both"
                if website_found and mobile_found
                else "Check source columns"
            )
        })

        print(
            f"{website_column}  <-->  {mobile_column}"
        )

else:
    print("Website or mobile dataset is unavailable.")


# 9. COMMON BUSINESS KEY IDENTIFICATION

print("\n" + "=" * 70)
print("STEP 3: BUSINESS KEY IDENTIFICATION")
print("=" * 70)

expected_keys = {
    "Website Orders": [
        "website_order_id", "customer_id", "product_id"
    ],
    "Mobile Application Orders": [
        "mobile_order_id", "customer_mobile", "item_code"
    ],
    "Customer Master": [
        "customer_id", "mobile_number", "email"
    ],
    "Product Master": [
        "product_id"
    ],
    "Payment Transactions": [
        "payment_id", "order_reference"
    ],
    "Delivery Information": [
        "delivery_id", "order_reference"
    ]
}

for dataset_name, keys in expected_keys.items():

    df = loaded_data.get(dataset_name)

    if df is None:
        continue

    available_columns = {
        column.lower(): column for column in df.columns
    }

    for key in keys:

        if key in available_columns:

            actual_column = available_columns[key]

            unique_count = int(
                df[actual_column].nunique(dropna=True)
            )

            non_null_count = int(
                df[actual_column].notna().sum()
            )

            is_unique = (
                unique_count == non_null_count
                and non_null_count > 0
            )

            status = (
                "Available - Unique"
                if is_unique
                else "Available - Repeated or Missing"
            )

        else:
            unique_count = 0
            status = "Not Found"

        business_key_report.append({
            "Dataset": dataset_name,
            "Business Key": key,
            "Unique Values": unique_count,
            "Status": status
        })

        print(f"{dataset_name}: {key} - {status}")


# 10. SAVE ALL REPORTS

print("\n" + "=" * 70)
print("STEP 4: GENERATING SOURCE PROFILING REPORTS")
print("=" * 70)

reports = {
    "dataset_summary.csv": dataset_summary,
    "column_profile.csv": column_profile,
    "missing_values_report.csv": missing_report,
    "duplicate_records_report.csv": duplicate_report,
    "order_structure_comparison.csv": comparison,
    "business_keys_report.csv": business_key_report
}

for filename, records in reports.items():

    output_path = os.path.join(REPORT_DIR, filename)

    pd.DataFrame(records).to_csv(
        output_path,
        index=False
    )

    print("[SAVED]", filename)


# 11. GENERATE TEXT SUMMARY

summary_path = os.path.join(
    REPORT_DIR,
    "source_data_profiling_report.txt"
)

with open(summary_path, "w", encoding="utf-8") as report:

    report.write("SHOPSPHERE - SOURCE DATA PROFILING REPORT\n")
    report.write("=" * 60 + "\n\n")

    report.write("DATASET SUMMARY\n")

    for item in dataset_summary:

        report.write(
            f"{item['Dataset']}: "
            f"{item['Total Records']} records, "
            f"{item['Total Columns']} columns\n"
        )

    report.write("\nMISSING VALUE ANALYSIS\n")

    for item in missing_report:

        if item["Missing Values"] > 0:

            report.write(
                f"{item['Dataset']} - {item['Column']}: "
                f"{item['Missing Values']} missing values\n"
            )

    report.write("\nDUPLICATE RECORD ANALYSIS\n")

    for item in duplicate_report:

        report.write(
            f"{item['Dataset']}: "
            f"{item['Duplicate Records']} duplicate rows\n"
        )

    report.write("\nEND OF REPORT\n")

print("[SAVED] source_data_profiling_report.txt")


# 12. FINAL EXECUTION SUMMARY

print("\n" + "=" * 70)
print("FINAL SOURCE DISCOVERY SUMMARY")
print("=" * 70)

for name, df in loaded_data.items():

    print(
        f"{name}: {len(df)} records | "
        f"{len(df.columns)} columns"
    )

print("\nDatasets successfully loaded:",
      len(loaded_data), "out of", len(datasets))

print("\nAll profiling reports generated.")
print("Report location:", REPORT_DIR)

print("\nSTAGE 01 EXECUTION COMPLETED")
print("=" * 70)

# Save Stage 01 processed summary

PROCESSED_DIR = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "stage_01"
)

os.makedirs(PROCESSED_DIR, exist_ok=True)

pd.DataFrame(dataset_summary).to_csv(
    os.path.join(
        PROCESSED_DIR,
        "source_dataset_summary.csv"
    ),
    index=False
)

print("Stage 01 processed summary saved successfully!")