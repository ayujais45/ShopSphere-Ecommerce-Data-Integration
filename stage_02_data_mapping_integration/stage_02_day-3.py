import pandas as pd
import os

# Dataset folder path
data_path = "data"

# Load all datasets
website_orders = pd.read_csv(
    os.path.join(data_path, "01_website_orders.csv")
)

mobile_orders = pd.read_csv(
    os.path.join(data_path, "02_mobile_application_orders.csv")
)

customers = pd.read_csv(
    os.path.join(data_path, "03_customer_master.csv")
)

products = pd.read_csv(
    os.path.join(data_path, "04_product_master.csv")
)

payments = pd.read_csv(
    os.path.join(data_path, "05_payment_transactions.csv")
)

deliveries = pd.read_csv(
    os.path.join(data_path, "06_delivery_information.csv")
)

# Display record counts
print("Website Orders:", website_orders.shape)
print("Mobile Orders:", mobile_orders.shape)
print("Customers:", customers.shape)
print("Products:", products.shape)
print("Payments:", payments.shape)
print("Deliveries:", deliveries.shape)


# Display website order columns
print("\nWebsite Orders Columns:")
print(website_orders.columns.tolist())

# Display mobile order columns
print("\nMobile Orders Columns:")
print(mobile_orders.columns.tolist())

# Display first 5 records
print("\nWebsite Orders Sample:")
print(website_orders.head())

print("\nMobile Orders Sample:")
print(mobile_orders.head())


# --------------------------------
# STAGE 02 - DATA MAPPING
# --------------------------------

# 1. Create common order identifier
website_orders["order_id"] = website_orders["website_order_id"]
mobile_orders["order_id"] = mobile_orders["mobile_order_id"]

# 2. Map product identifiers
website_orders["product_ref"] = website_orders["product_id"]
mobile_orders["product_ref"] = mobile_orders["item_code"]

# 3. Standardize column names

website_orders = website_orders.rename(columns={
    "order_status": "status"
})

mobile_orders = mobile_orders.rename(columns={
    "purchase_date": "order_date",
    "item_quantity": "quantity",
    "selling_price": "unit_price"
})

# 4. Add source system
website_orders["source_system"] = "Website"
mobile_orders["source_system"] = "Mobile"

# 5. Standardize dates
website_orders["order_date"] = pd.to_datetime(
    website_orders["order_date"], errors="coerce"
)

mobile_orders["order_date"] = pd.to_datetime(
    mobile_orders["order_date"], errors="coerce"
)

# 6. Standardize prices
website_orders["unit_price"] = pd.to_numeric(
    website_orders["unit_price"], errors="coerce"
)

mobile_orders["unit_price"] = pd.to_numeric(
    mobile_orders["unit_price"], errors="coerce"
)

# 7. Standardize quantity
website_orders["quantity"] = pd.to_numeric(
    website_orders["quantity"], errors="coerce"
)

mobile_orders["quantity"] = pd.to_numeric(
    mobile_orders["quantity"], errors="coerce"
)


# --------------------------------
# TASK 9 - DISPLAY STANDARDIZED DATES AND PRICES
# --------------------------------

print("\nStandardized Website Orders - Dates, Prices and Quantity:")
print(website_orders[
    ["order_id", "order_date", "quantity", "unit_price"]
].head())

print("\nStandardized Mobile Orders - Dates, Prices and Quantity:")
print(mobile_orders[
    ["order_id", "order_date", "quantity", "unit_price"]
].head())


# 8. Select common columns
website_final = website_orders[
    ["order_id", "customer_id", "product_ref",
     "order_date", "quantity", "unit_price",
     "status", "source_system"]
]

mobile_final = mobile_orders[
    ["order_id", "customer_mobile", "product_ref",
     "order_date", "quantity", "unit_price",
     "status", "source_system"]
]

# 9. Combine website and mobile orders
unified_orders = pd.concat(
    [website_final, mobile_final],
    ignore_index=True
)

# 10. Display unified dataset
print("\nUnified Orders Dataset:")
print(unified_orders.head())

print("\nTotal Unified Orders:", len(unified_orders))

print("\nSource System Count:")
print(unified_orders["source_system"].value_counts())

# --------------------------------
# CUSTOMER MATCHING
# --------------------------------

def standardize_mobile(number):
    if pd.isna(number):
        return None

    number = "".join(filter(str.isdigit, str(number)))

    # Remove India's country code
    if number.startswith("91") and len(number) == 12:
        number = number[2:]

    # Remove leading zero if present
    if number.startswith("0") and len(number) == 11:
        number = number[1:]

    return number if len(number) == 10 else None


# Standardize customer master mobile numbers
customers["standard_mobile"] = customers["mobile_number"].apply(
    standardize_mobile
)

# Standardize mobile order phone numbers
mobile_orders["standard_mobile"] = mobile_orders["customer_mobile"].apply(
    standardize_mobile
)

# Identify ambiguous mobile numbers in Customer Master
duplicate_mobile_numbers = customers[
    customers["standard_mobile"].notna()
    & customers.duplicated("standard_mobile", keep=False)
]

print("\nAmbiguous customer mobile numbers:")
print(duplicate_mobile_numbers[
    ["customer_id", "mobile_number", "standard_mobile"]
])

# Only use mobile numbers that map to one unique customer_id
valid_customer_lookup = customers[
    customers["standard_mobile"].notna()
].groupby("standard_mobile")["customer_id"].nunique()

unique_mobile_numbers = valid_customer_lookup[
    valid_customer_lookup == 1
].index

customer_lookup = (
    customers[customers["standard_mobile"].isin(unique_mobile_numbers)]
    .drop_duplicates("standard_mobile")
    .set_index("standard_mobile")["customer_id"]
)

# Map mobile orders to customer_id
mobile_orders["customer_id"] = mobile_orders["standard_mobile"].map(
    customer_lookup
)

# Update mobile data used in unified dataset
mobile_final["customer_id"] = mobile_orders["customer_id"]

# Remove customer_mobile from unified dataset
mobile_final = mobile_final.drop(columns=["customer_mobile"])

# Rebuild unified orders dataset
unified_orders = pd.concat(
    [website_final.drop(columns=["customer_mobile"], errors="ignore"),
     mobile_final],
    ignore_index=True
)

# Ensure common columns
unified_orders = unified_orders[
    ["order_id", "customer_id", "product_ref",
     "order_date", "quantity", "unit_price",
     "status", "source_system"]
]

print("\nCustomer Matching Summary")
print("Total mobile orders:", len(mobile_orders))
print("Matched mobile customers:", mobile_orders["customer_id"].notna().sum())
print("Unmatched mobile customers:", mobile_orders["customer_id"].isna().sum())

# --------------------------------
# SAVE STAGE 02 OUTPUT
# --------------------------------

# Create output folder
os.makedirs("output", exist_ok=True)

# Save unified dataset
unified_orders.to_csv(
    "output/unified_orders.csv",
    index=False
)

print("\nUnified Orders Dataset saved successfully!")

print("Total records:", len(unified_orders))
print("Total columns:", len(unified_orders.columns))

print("\nFinal Columns:")
print(unified_orders.columns.tolist())

print("\nSource System Summary:")
print(unified_orders["source_system"].value_counts())

print("\nCustomer Reference Missing:")
print(unified_orders["customer_id"].isna().sum())

print("\nProduct Reference Missing:")
print(unified_orders["product_ref"].isna().sum())


# --------------------------------
# PRODUCT REFERENCE VALIDATION
# --------------------------------

# Get valid product IDs from Product Master
valid_product_ids = products["product_id"].astype(str).str.strip()

# Check website product references
website_product_refs = website_orders["product_ref"].astype(str).str.strip()

# Check mobile product references
mobile_product_refs = mobile_orders["product_ref"].astype(str).str.strip()

# Find invalid references
invalid_website_products = website_orders[
    ~website_product_refs.isin(valid_product_ids)
]

invalid_mobile_products = mobile_orders[
    ~mobile_product_refs.isin(valid_product_ids)
]

print("\nProduct Mapping Validation")

print("Website invalid product references:",
      len(invalid_website_products))

print("Mobile invalid product references:",
      len(invalid_mobile_products))

print("\nInvalid Website Products:")
print(invalid_website_products[["order_id", "product_ref"]])

print("\nInvalid Mobile Products:")
print(invalid_mobile_products[["order_id", "product_ref"]])